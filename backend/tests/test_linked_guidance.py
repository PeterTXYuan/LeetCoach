"""Policy 9 regressions use fake providers; never contact Groq."""
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
from types import SimpleNamespace
from unittest.mock import Mock, patch

from sqlalchemy.orm import Session

from db_test_support import DatabaseTestCase
from test_starter_v2 import TWO_SUM
from app.llm.base import StarterOutputDiagnostic
from app.llm.groq_provider import GroqLLMProvider
from app.llm.starter_diagnostics import starter_observer
from app.llm.linked_guidance import validate_linked_bundle
from evaluation.offline_checks import check_linked_correctness
from app.services.problem_repository import find_problem_context


ANSWER = {
    "code": '''from typing import List
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
        raise ValueError("No valid pair")''',
    "explanation": "Store earlier indices and find the needed partner.",
    "timeComplexity": "O(n)", "spaceComplexity": "O(n)",
}


class LinkedGuidanceTests(DatabaseTestCase):
    def context(self):
        with Session(self.engine) as session:
            return find_problem_context(session, "two-sum", "hash-map", "python")

    def payload(self):
        return {**deepcopy(TWO_SUM), "solution": deepcopy(ANSWER)}

    def test_python_replay_requires_the_contract_used_for_generation(self):
        from app.llm.groq_provider import guidance_messages

        current = self.context()
        prior = deepcopy(current)
        template = prior["problem"]["submissionTemplate"]
        template["code"] = template["code"].replace("list[int]", "List[int]")
        for ctx in (prior, current):
            prompt, message = guidance_messages(ctx, "python")
            self.assertEqual(json.loads(message["content"])["submissionTemplate"],
                             ctx["problem"]["submissionTemplate"]["code"])
            self.assertIn("recursion limit", prompt["content"])

        for encoded in (False, True):
            with self.subTest(encoded=encoded):
                data = self.payload()
                for key in ("level1", "level2", "level3", "solution"):
                    target, field = (data["solution"], "code") if key == "solution" else (data, key)
                    code = target[field].replace("list[int]", "List[int]")
                    target[field] = json.dumps(code)[1:-1] if encoded else code
                validate_linked_bundle(data, prior, "python")
                with self.assertRaises(StarterOutputDiagnostic) as error:
                    validate_linked_bundle(data, current, "python")
                self.assertEqual(error.exception.reason, "CHANGED_SIGNATURE")

    def test_private_syntax_diagnostics_do_not_leak_into_http_or_logs(self):
        for key in ("level1", "level2", "level3", "solution"):
            with self.subTest(key=key):
                output = self.payload()
                target = output["solution"] if key == "solution" else output
                target["code" if key == "solution" else key] = (
                    "class Solution:\n    def f(self):\n        private_marker = (\n")
                sdk = Mock()
                sdk.chat.completions.create.return_value = SimpleNamespace(choices=[SimpleNamespace(
                    message=SimpleNamespace(content=json.dumps(output)), finish_reason="stop")],
                    usage=SimpleNamespace(prompt_tokens=731, completion_tokens=1560, total_tokens=2291))
                provider = GroqLLMProvider("secret-test-key", "model", client=sdk)
                events = []
                token = starter_observer.set(events.append)
                try:
                    with (patch("app.main.get_llm_provider", return_value=provider),
                          self.assertLogs("app.main", level="WARNING") as logs):
                        response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                                    json={"language": "python"})
                finally:
                    starter_observer.reset(token)
                sdk.chat.completions.create.assert_called_once()
                self.assertEqual(response.status_code, 502)
                self.assertEqual(response.json(), {"detail": {
                    "reason": "INVALID_SYNTAX", "stage": "validation", "certainty": "confirmed"}})
                self.assertEqual(next(e for e in events if e["kind"] == "linked_usage")["totalTokens"], 2291)
                failure = next(e for e in events if e["kind"] == "failure")
                self.assertEqual((failure["output"], failure["sourceLine"]), (key, 3))
                log = " ".join(logs.output)
                self.assertIn("language=python output=" + key, log)
                self.assertIn("syntaxCategory=delimiter sourceLine=3", log)
                for secret in ("private_marker", "secret-test-key", "class Solution", "two-sum",
                               "hash-map", "never closed", "Store earlier indices"):
                    self.assertNotIn(secret, log + response.text + str(events))

    def test_malformed_json_and_invalid_characters_fail_closed(self):
        sdk = Mock()
        provider = GroqLLMProvider("unused", "model", client=sdk)
        for content in ('{"level1":"first","level1":"second"}', '{"solution":{"code":"a","code":"b"}}',
                        '{"level1":"missing close', 'not json'):
            sdk.chat.completions.create.return_value = SimpleNamespace(choices=[SimpleNamespace(
                message=SimpleNamespace(content=content), finish_reason="stop")])
            with self.assertRaises(StarterOutputDiagnostic) as error:
                provider.generate_guidance_bundle(self.context(), "python")
            self.assertEqual(error.exception.reason, "INVALID_JSON")
        for character in ("\ud800", "\0"):
            data = self.payload()
            data["level3"] += "\n# " + character
            with self.assertRaises(StarterOutputDiagnostic) as error:
                validate_linked_bundle(data, self.context(), "python")
            self.assertEqual((error.exception.scope, error.exception.category), ("level3", "invalid_character"))
            data = self.payload()
            data["solution"]["explanation"] += character
            with self.assertRaises(StarterOutputDiagnostic) as error:
                validate_linked_bundle(data, self.context(), "python")
            self.assertEqual(error.exception.reason, "INVALID_FULL_SOLUTION")

    def test_double_encoding_recovery_never_repairs_mixed_or_malformed_code(self):
        context = self.context()
        good = self.payload()
        good["level2"] += '\n        # Preserve Unicode → and literal escapes: "\\n"'
        def encoded(output):
            data = deepcopy(output)
            for target, key in [(data, k) for k in TWO_SUM] + [(data["solution"], "code")]:
                target[key] = json.dumps(target[key], ensure_ascii=False)[1:-1]
            return data
        self.assertEqual(validate_linked_bundle(encoded(good), context, "python"),
                         validate_linked_bundle(good, context, "python"))
        mixed = encoded(good)
        mixed["level3"] = good["level3"]
        for bad in (mixed, encoded(encoded(good))):
            with self.assertRaises(StarterOutputDiagnostic):
                validate_linked_bundle(bad, context, "python")
        for code, reason in ((ANSWER["code"] + "\nif (", "INVALID_SYNTAX"),
                             (ANSWER["code"].replace("twoSum", "wrong"), "CHANGED_SIGNATURE"),
                             (TWO_SUM["level1"], "UNFINISHED_SOLUTION")):
            bad = self.payload()
            bad["solution"]["code"] = code
            with self.assertRaises(StarterOutputDiagnostic) as error:
                validate_linked_bundle(encoded(bad), context, "python")
            self.assertEqual((error.exception.reason, error.exception.scope), (reason, "solution"))

    def test_hosted_reservation_reaches_the_single_sdk_call(self):
        from app.main import billable, generate_bundle
        from app.llm.provider_factory import get_llm_provider
        from app.cost_control import Ledger, initialize
        from app.runtime import read_beta_settings
        from dotenv import dotenv_values
        from tempfile import TemporaryDirectory

        context = self.context()
        config = dict(dotenv_values(Path(__file__).parents[1] / "deploy/render.env.example"))
        config.update(LEETCOACH_ENV="beta", LEETCOACH_HOSTING="render", LEETCOACH_EXTENSION_ID="a"*32,
                      LEETCOACH_RELEASE_DB=str(Path(__file__).resolve()), LEETCOACH_RELEASE_SHA256="e"*64,
                      LEETCOACH_LLM_PROVIDER="groq", GROQ_API_KEY="offline",
                      LEETCOACH_AI_POSTGRES_URL="postgresql://example.invalid/test", LEETCOACH_AI_LEDGER_SHA256="f"*64)
        beta = read_beta_settings(config)
        sdk = Mock()
        sdk.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(finish_reason="stop", message=SimpleNamespace(content=json.dumps(self.payload())))],
            usage=SimpleNamespace(prompt_tokens=700, completion_tokens=3000, total_tokens=3700))
        with (TemporaryDirectory() as tmp, patch.dict(os.environ, config), patch("app.main.BETA", beta),
              patch("app.main.get_llm_provider", get_llm_provider),
              patch("app.llm.provider_factory.BETA", beta), patch("groq.Groq", return_value=sdk) as factory):
            # Exercise the same admission SQL offline. PostgreSQL locking is covered separately.
            from dataclasses import replace
            limits = replace(beta.limits, db=Path(tmp) / "meter.db")
            initialize(limits.db)
            ledger = Ledger(limits, lambda: 123456)
            first = ledger.reserve("shared-ingress", "test", "one", "hint")
            ledger.settle(first, dict(promptTokens=680, completionTokens=736, totalTokens=1416), False)
            request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(ledger=ledger)),
                                      state=SimpleNamespace(network="shared-ingress", install="test"))
            bundle = billable(request, context, "python", lambda limit: generate_bundle(
                "two-sum", "hash-map", context, "python", limit))
            self.assertEqual(bundle["policyVersion"], 9)
            self.assertEqual(bundle["solution"]["code"], ANSWER["code"])
            factory.assert_called_once()
            self.assertEqual(factory.call_args.kwargs["max_retries"], 0)
            sdk.chat.completions.create.assert_called_once()
            call = sdk.chat.completions.create.call_args.kwargs
            self.assertEqual(call["max_completion_tokens"], 4984)
            self.assertEqual(call["model"], "openai/gpt-oss-120b")
            self.assertIn(context["problem"]["description"], call["messages"][1]["content"])

    def test_one_provider_call_four_validated_outputs_and_policy9(self):
        output = self.payload()
        calls = []
        class Provider:
            is_ai_generated = True
            def generate_guidance_bundle(self, context, language):
                calls.append((context["approach"]["id"], language))
                return {"output": output, "usage": {"promptTokens": 100,
                    "completionTokens": 200, "totalTokens": 300, "latencyMs": 8,
                    "outputChars": 400, "finishReason": "stop"}}
        with patch("app.main.get_llm_provider", return_value=Provider()), patch(
            "app.main.check_linked_correctness", return_value={"status": "PASS", "summary": "4/4 fixtures passed"}
        ):
            response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                        json={"language": "python"})
        self.assertEqual(response.status_code, 200, response.text)
        data = response.json()
        self.assertEqual(calls, [("hash-map", "python")])
        self.assertEqual(data["policyVersion"], 9)
        self.assertEqual(data["kind"], "linked")
        self.assertTrue(data["generationId"])
        self.assertEqual(data["solution"]["code"], ANSWER["code"])
        self.assertEqual(data["verification"]["status"], "PASS")
        self.assertEqual(data["usage"]["totalTokens"], 300)

    def test_broken_submission_signature_still_keeps_all_four_out_of_response(self):
        output = self.payload()
        output["solution"]["code"] = output["solution"]["code"].replace("def twoSum(", "def wrongName(")
        class Provider:
            is_ai_generated = True
            def generate_guidance_bundle(self, context, language):
                return {"output": output, "usage": {}}
        with patch("app.main.get_llm_provider", return_value=Provider()):
            response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                        json={"language": "python"})
        self.assertEqual(response.status_code, 502)
        self.assertNotIn("level1", response.json())

    def test_failing_isolated_fixtures_withhold_bundle_and_not_run_is_explicit(self):
        class Provider:
            is_ai_generated = True
            def generate_guidance_bundle(self, context, language):
                return {"output": self_output, "usage": {}}
        self_output = self.payload()
        with patch("app.main.get_llm_provider", return_value=Provider()), patch(
            "app.main.check_linked_correctness", return_value={"status": "FAIL", "summary": "2/4 fixtures passed"}
        ):
            failed = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                      json={"language": "python"})
            self.assertEqual(failed.status_code, 502, failed.text)
            self.assertEqual(failed.json()["detail"]["reason"], "CORRECTNESS_FIXTURE_FAILED")
            self.assertEqual(set(failed.json()), {"detail"})
            self.assertNotIn("seen", failed.text)
        with patch("app.main.get_llm_provider", return_value=Provider()), patch(
            "app.main.check_linked_correctness", return_value={"status": "NOT_RUN", "summary": "No sandbox"}
        ):
            response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                        json={"language": "python"})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["verification"]["status"], "NOT_RUN")

    def test_soft_warnings_distinguish_ambiguous_quality_from_explicit_answer_stubs(self):
        context = self.context()
        output = self.payload()
        output["level2"] = output["level2"].replace("seen = {}", "other = {}")
        self.assertIn("INCOMPATIBLE_LEVEL_DESIGN",
                      [warning["code"] for warning in validate_linked_bundle(output, context, "python")["warnings"]])
        output = self.payload()
        output["solution"]["code"] = output["solution"]["code"].replace(
            "return [seen[complement], index]", 'raise NotImplementedError("later")')
        with self.assertRaises(StarterOutputDiagnostic) as error:
            validate_linked_bundle(output, context, "python")
        self.assertEqual(error.exception.reason, "UNFINISHED_SOLUTION")
        output = self.payload()
        output["solution"]["code"] += "\n# TODO: compare alternative approaches"
        self.assertIn("INCOMPLETE_FULL_SOLUTION",
                      [warning["code"] for warning in validate_linked_bundle(output, context, "python")["warnings"]])
        output = self.payload()
        output["solution"]["code"] = output["solution"]["code"].replace(
            'raise ValueError("No valid pair")', "return []")
        self.assertIn("POSSIBLE_EMPTY_ANSWER",
                      [warning["code"] for warning in validate_linked_bundle(output, context, "python")["warnings"]])
        output = self.payload()
        output["level2"] = output["level1"].replace("decide what information", "explain what information")
        self.assertIn("INVALID_LEVEL_PROGRESSION",
                      [warning["code"] for warning in validate_linked_bundle(output, context, "python")["warnings"]])

    def test_api_never_starts_compilers_or_fixture_processes(self):
        from app.llm.linked_guidance import _submission_code
        provider = Mock(is_ai_generated=True)
        provider.generate_guidance_bundle.return_value = {"output": self.payload(), "usage": None}
        with patch("subprocess.Popen", side_effect=AssertionError("API subprocess")), \
                patch("app.main.get_llm_provider", return_value=provider), Session(self.engine) as session:
            for language in ("java", "javascript", "cpp"):
                context = find_problem_context(session, "two-sum", "hash-map", language)
                template = context["problem"]["submissionTemplate"]["code"]
                warnings = []
                _submission_code(template, template, language, "level1", warnings, max_length=20000)
                self.assertEqual([w["code"] for w in warnings], ["SYNTAX_NOT_CHECKED"])
                with self.assertRaises(StarterOutputDiagnostic):
                    _submission_code(template + " }", template, language, "level1", [], max_length=20000)
            response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                        json={"language": "python"})
            self.assertEqual(response.status_code, 200, response.text)
            self.assertEqual(response.json()["verification"]["status"], "NOT_RUN")

    def test_offline_compiler_timeout_cleans_up_and_does_not_inherit_secrets(self):
        from evaluation.offline_checks import check_syntax
        with patch.dict(os.environ, {"GROQ_API_KEY": "secret", "NODE_OPTIONS": "secret"}), \
                patch("shutil.which", return_value="node"), patch(
                    "subprocess.run", side_effect=subprocess.TimeoutExpired("node", 8)) as run:
            result = check_syntax("function f() {}", "javascript")
        self.assertNotEqual(result["status"], "PASS")
        options = run.call_args.kwargs
        self.assertNotIn("GROQ_API_KEY", options["env"])
        self.assertNotIn("NODE_OPTIONS", options["env"])
        self.assertEqual(options["stdout"], subprocess.DEVNULL)
        self.assertEqual(options["timeout"], 8)
        self.assertFalse(Path(options["cwd"]).exists())

    def test_unfinished_answer_bodies_are_rejected_in_all_languages(self):
        from app.llm.linked_guidance import _submission_code
        for language, template, stub in [
            ("python", "class Solution:\n    def f(self): pass", "..."),
            ("javascript", "var f = function() { pass };", "throw new Error('TODO');"),
            ("java", "class Solution { public int f() { pass } }", "throw new UnsupportedOperationException();"),
            ("cpp", "class Solution { public: int f() { pass } };", 'throw runtime_error("not implemented");')
        ]:
            with self.subTest(language=language):
                template = template.replace("pass", "return 1;")
                code = template.replace("return 1;", stub)
                _submission_code(code, template, language, "level3", [], max_length=20000)
                with self.assertRaises(StarterOutputDiagnostic) as error:
                    _submission_code(code, template, language, "solution", [], max_length=20000)
                self.assertEqual(error.exception.reason, "UNFINISHED_SOLUTION")

    def test_four_language_prompts_and_escaped_sources(self):
        from app.llm.groq_provider import guidance_messages
        for language, header, body, end, placeholder in [
            ("python", "class Solution:\n    def f(self):", "        return 1", "", "raise NotImplementedError()"),
            ("java", "class Solution {\n public int f(){", " return 1;", " }\n}", "throw new UnsupportedOperationException();"),
            ("cpp", "class Solution {\n public: int f(){", " return 1;", " }\n};", "throw std::logic_error"),
            ("javascript", "var f = function() {\n // comment", " return 1;", "};", "throw new Error"),
        ]:
            with self.subTest(language=language):
                template = "\n".join([header, body, end]).strip()
                ctx = self.context()
                ctx["problem"]["submissionTemplate"] = {"code": template, "language": language}
                prompt, payload = guidance_messages(ctx, language)
                self.assertIn(placeholder, prompt["content"])
                self.assertEqual(json.loads(payload["content"])["submissionTemplate"], template)
                def escaped(code):
                    return json.dumps(code)[1:-1]
                data = {k: escaped(template) for k in TWO_SUM}
                data["solution"] = dict(ANSWER, code=escaped(template))
                result = validate_linked_bundle(data, ctx, language)
                self.assertEqual(result["solution"]["code"], template)
                self.assertTrue(result["warnings"])  # Decoding cannot suppress normal quality checks.
                data["level2"] = escaped(template.replace(body, "        private_marker = ;"))
                with self.assertRaises(StarterOutputDiagnostic) as error:
                    validate_linked_bundle(data, ctx, language)
                self.assertEqual((error.exception.reason, error.exception.scope, error.exception.line),
                                 ("INVALID_SYNTAX", "level2", 3))

    def test_cpp_directive_comments_and_javascript_factory(self):
        from app.llm.linked_guidance import _submission_code
        cpp = "class Solution { public: int f() { return 1; } };"
        for suffix in (" // a vector", " /* storage */"):
            source = "#include <vector>" + suffix + "\n" + cpp
            self.assertEqual(_submission_code(source, cpp, "cpp", "solution", [], max_length=500), source)
        for directive in ('#include "local.h"', '#define TOKEN 1', '#include <vector> /* ok */ TOKEN /* x */',
                          '#include <vector> // continued\\'):
            with self.assertRaises(StarterOutputDiagnostic):
                _submission_code(directive + "\n" + cpp, cpp, "cpp", "solution", [], max_length=500)
        js = "var solution = function(isBadVersion) { return function(n) { return n; }; };"
        valid = js.replace("}; };", "} /* explanation */; };")
        self.assertEqual(_submission_code(valid, js, "javascript", "solution", [], max_length=500), valid)
        with self.assertRaises(StarterOutputDiagnostic):
            _submission_code(valid.replace("function(n)", "function()"), js, "javascript",
                             "solution", [], max_length=500)

    def test_empty_constructor_is_valid_but_empty_required_mutator_is_not(self):
        from app.llm.linked_guidance import _submission_code
        for language, code in [
            ("java", "class Store { public Store() {} public void put(int n) {} }"),
            ("cpp", "class Store { public: Store() {} void put(int n) {} };"),
            ("javascript", "var Store = function() {}; Store.prototype.put = function(n) {};"),
        ]:
            with self.subTest(language=language):
                with self.assertRaises(StarterOutputDiagnostic) as error:
                    _submission_code(code, code, language, "solution", [], max_length=20000)
                self.assertEqual(error.exception.reason, "UNFINISHED_SOLUTION")
                completed = code.replace("n) {}", "n) { this.value = n; }" if language == "javascript"
                                         else "n) { last = n; }")
                _submission_code(completed, code, language, "solution", [], max_length=20000)

    def test_provider_failures_are_bounded_sanitized_and_do_not_affect_static_routes(self):
        for status, reason, delay in [(429, "PROVIDER_RATE_LIMITED", "17"),
                                      (504, "PROVIDER_TIMEOUT", None),
                                      (503, "UNKNOWN_FAILURE", "30")]:
            error = TimeoutError("secret") if status == 504 else Exception("secret")
            error.status_code = status
            error.response = SimpleNamespace(headers={"retry-after": "17" if status == 429 else "secret"})
            client = Mock()
            create = client.chat.completions.create
            create.side_effect = error
            provider = GroqLLMProvider("unused", "model", client)
            with patch("app.main.get_llm_provider", return_value=provider):
                for response in (
                    self.client.get("/api/problems/two-sum/hints"),
                    self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                     json={"language": "python"}),
                ):
                    self.assertEqual(response.status_code, status)
                    self.assertEqual(response.json()["detail"]["reason"], reason)
                    self.assertEqual(response.headers.get("Retry-After"), delay)
                    self.assertNotIn("secret", response.text)
                self.assertEqual(self.client.get("/api/problems/two-sum").status_code, 200)
                self.assertEqual(self.client.get("/api/problems/two-sum/related").status_code, 200)
                self.assertEqual(create.call_count, 2)

    def test_kickstart_checks_actual_work_without_requiring_a_todo_label(self):
        context = self.context()
        output = self.payload()
        header = "class Solution:\n    def twoSum(self, nums: list[int], target: int) -> list[int]:\n"
        output["level1"] = (header + '        """Find two indices such that nums[i] + nums[j] == target."""\n'
                            "        raise NotImplementedError()")
        result = validate_linked_bundle(output, context, "python")
        self.assertEqual([(w["scope"], w["code"]) for w in result["warnings"]
                          if w["scope"] in ("level1", "level2")], [("level1", "NO_USEFUL_SETUP")])
        for body, expected in [
            ("seen = {}\n        raise NotImplementedError()", []),
            ("pass", ["SILENT_UNFINISHED_METHOD"]),
            ("return [0, 1]", ["MISSING_UNFINISHED_PLACEHOLDER"]),
        ]:
            with self.subTest(body=body):
                output["level1"] = header + "        " + body
                result = validate_linked_bundle(output, context, "python")
                self.assertEqual([w["code"] for w in result["warnings"] if w["scope"] == "level1"], expected)

    def test_minimal_level_and_long_correct_complexity_text_are_accepted(self):
        output = self.payload()
        output["level1"] = ("from typing import List\nclass Solution:\n"
            "    def twoSum(self, nums: list[int], target: int) -> list[int]:\n"
            "        # TODO: implement the hash-map approach\n"
            "        raise NotImplementedError('not implemented')")
        output["solution"]["timeComplexity"] = (
            "O(n) time: each input value is visited once, with expected constant-time "
            "hash-map reads and writes for every value in the input array."
        )
        result = validate_linked_bundle(output, self.context(), "python")
        self.assertEqual(result["solution"]["timeComplexity"], output["solution"]["timeComplexity"])
        self.assertIn("NO_USEFUL_SETUP", [warning["code"] for warning in result["warnings"]])

    def test_malformed_source_and_invalid_syntax_remain_hard_failures(self):
        context = self.context()
        output = self.payload()
        output["level2"] = output["level2"].replace("def twoSum(", "def renamed(")
        with self.assertRaises(StarterOutputDiagnostic) as error:
            validate_linked_bundle(output, context, "python")
        self.assertEqual(error.exception.reason, "CHANGED_SIGNATURE")
        output = self.payload()
        output["level2"] += "\nif ("
        with self.assertRaises(StarterOutputDiagnostic) as error:
            validate_linked_bundle(output, context, "python")
        self.assertEqual(error.exception.reason, "INVALID_SYNTAX")

    def test_unavailable_syntax_checker_adds_warning_instead_of_rejecting(self):
        with patch("app.llm.linked_guidance.check_syntax", return_value={
            "status": "NOT_RUN", "summary": "External compiler disabled"
        }):
            result = validate_linked_bundle(self.payload(), self.context(), "python")
        self.assertIn("SYNTAX_NOT_CHECKED", [warning["code"] for warning in result["warnings"]])

    def test_provider_records_usage_and_rejects_token_truncation(self):
        calls = []
        def create(**kwargs):
            calls.append(kwargs)
            return SimpleNamespace(choices=[SimpleNamespace(
                message=SimpleNamespace(content=json.dumps(self.payload())), finish_reason="length")],
                usage=SimpleNamespace(prompt_tokens=60, completion_tokens=10000, total_tokens=10060))
        provider = GroqLLMProvider("unused", "openai/gpt-oss-120b", client=SimpleNamespace(
            chat=SimpleNamespace(completions=SimpleNamespace(create=create))))
        with self.assertRaises(StarterOutputDiagnostic) as error:
            provider.generate_guidance_bundle(self.context(), "python")
        self.assertEqual(error.exception.reason, "TOKEN_LIMIT_TRUNCATION")
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["max_completion_tokens"], 10000)
        self.assertEqual(calls[0]["timeout"], 30.0)
        self.assertIn("In L2/L3, add short comments", calls[0]["messages"][0]["content"])

    def test_missing_finish_and_invalid_verification_cannot_become_success(self):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(choices=[
            SimpleNamespace(message=SimpleNamespace(content=json.dumps(self.payload())), finish_reason=None)])
        with self.assertRaises(StarterOutputDiagnostic) as error:
            GroqLLMProvider("test", "model", client=client).generate_guidance_bundle(self.context(), "python")
        self.assertEqual(error.exception.reason, "INCOMPLETE_RESPONSE")
        provider = Mock(is_ai_generated=True)
        provider.generate_guidance_bundle.return_value = {"output": self.payload(), "usage": None}
        with patch("app.main.get_llm_provider", return_value=provider), patch(
            "app.main.check_linked_correctness", return_value={"status": "UNKNOWN", "summary": "private"}
        ):
            response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                        json={"language": "python"})
        self.assertEqual(response.status_code, 502)
        self.assertEqual(response.json()["detail"]["reason"], "INVALID_VERIFICATION")
        self.assertNotIn("private", response.text)

    def test_completed_provider_records_metrics_without_raw_code(self):
        observed = []
        content = json.dumps(self.payload())
        def create(**kwargs):
            return SimpleNamespace(choices=[SimpleNamespace(
                message=SimpleNamespace(content=content), finish_reason="stop")],
                usage=SimpleNamespace(prompt_tokens=61, completion_tokens=723, total_tokens=784))
        provider = GroqLLMProvider("unused", "openai/gpt-oss-120b", client=SimpleNamespace(
            chat=SimpleNamespace(completions=SimpleNamespace(create=create))))
        token = starter_observer.set(observed.append)
        try:
            response = provider.generate_guidance_bundle(self.context(), "python")
        finally:
            starter_observer.reset(token)
        self.assertEqual(response["output"], self.payload())
        self.assertEqual(response["usage"]["totalTokens"], 784)
        self.assertEqual(response["usage"]["outputChars"], len(content))
        self.assertEqual(response["usage"]["finishReason"], "stop")
        self.assertTrue(any(event["kind"] == "linked_usage" for event in observed))
        self.assertFalse(any(event["kind"] == "raw_response" for event in observed))

    def test_mock_is_starter_only_with_optional_independent_answer(self):
        response = self.client.post("/api/problems/two-sum/approaches/hash-map/guidance",
                                    json={"language": "python"})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["kind"], "starterOnlyMock")
        self.assertEqual(response.json()["policyVersion"], 9)
        self.assertEqual(response.json()["verification"]["status"], "NOT_RUN")

    def test_real_isolated_fixture_when_sandbox_available(self):
        good = check_linked_correctness("two-sum", "python", ANSWER["code"])
        self.assertIn(good["status"], {"PASS", "NOT_RUN"})
        if good["status"] == "PASS":
            wrong = ANSWER["code"].replace("return [seen[complement], index]", "return [0, 0]")
            self.assertEqual(check_linked_correctness("two-sum", "python", wrong)["status"], "FAIL")

    def test_binary_search_stages_retain_bounds_and_complete_the_search(self):
        with Session(self.engine) as session:
            context = find_problem_context(session, "binary-search", "binary-search", "python")
        head = "class Solution:\n    def search(self, nums: list[int], target: int) -> int:\n"
        setup = "        left, right = 0, len(nums) - 1\n"
        levels = {
            "level1": head + setup + "        # TODO: search within the current bounds.\n        raise NotImplementedError('search')",
            "level2": head + setup + "        while left <= right:\n            mid = (left + right) // 2\n            # TODO: compare the middle value.\n            raise NotImplementedError('comparison')\n        raise NotImplementedError('result')",
            "level3": head + setup + "        while left <= right:\n            mid = (left + right) // 2\n            if nums[mid] == target:\n                return mid\n            # TODO: move the correct boundary.\n            raise NotImplementedError('boundary')\n        return -1",
            "solution": {**ANSWER, "code": head + setup +
                "        while left <= right:\n            mid = (left + right) // 2\n"
                "            if nums[mid] == target:\n                return mid\n"
                "            if nums[mid] < target:\n                left = mid + 1\n"
                "            else:\n                right = mid - 1\n        return -1"},
        }
        self.assertEqual(validate_linked_bundle(levels, context, "python")["solution"]["code"],
                         levels["solution"]["code"])
        unsafe = deepcopy(levels)
        unsafe["level2"] = unsafe["level2"].replace(
            "raise NotImplementedError('comparison')", "pass")
        self.assertIn("UNSAFE_UNFINISHED_LOOP", [warning["code"] for warning in
            validate_linked_bundle(unsafe, context, "python")["warnings"]])

    def test_reverse_linked_list_stages_retain_pointer_state(self):
        with Session(self.engine) as session:
            context = find_problem_context(session, "reverse-linked-list", "iterative-pointers", "python")
        head = "class Solution:\n    def reverseList(self, head: ListNode | None) -> ListNode | None:\n"
        setup = "        previous = None\n        current = head\n"
        levels = {
            "level1": head + setup + "        # TODO: reverse each link.\n        raise NotImplementedError('links')",
            "level2": head + setup + "        while current is not None:\n            following = current.next\n            # TODO: redirect the current link.\n            raise NotImplementedError('redirect')\n        raise NotImplementedError('result')",
            "level3": head + setup + "        while current is not None:\n            following = current.next\n            current.next = previous\n            # TODO: advance both pointers.\n            raise NotImplementedError('advance')\n        return previous",
            "solution": {**ANSWER, "code": head + setup +
                "        while current is not None:\n            following = current.next\n"
                "            current.next = previous\n            previous = current\n"
                "            current = following\n        return previous"},
        }
        self.assertEqual(validate_linked_bundle(levels, context, "python")["solution"]["code"],
                         levels["solution"]["code"])

    def test_three_sum_java_stages_complete_the_same_two_pointer_flow(self):
        with Session(self.engine) as session:
            context = find_problem_context(session, "3sum", "sort-and-two-pointers", "java")
        head = "import java.util.*;\nclass Solution {\n    public List<List<Integer>> threeSum(int[] nums) {\n"
        setup = "        Arrays.sort(nums);\n        List<List<Integer>> result = new ArrayList<>();\n"
        loop = ("        int n = nums.length;\n        for (int i = 0; i < n - 2; i++) {\n"
                "            if (i > 0 && nums[i] == nums[i - 1]) continue;\n"
                "            int left = i + 1;\n            int right = n - 1;\n"
                "            while (left < right) {\n                int sum = nums[i] + nums[left] + nums[right];\n")
        levels = {
            "level1": head + setup + "        // TODO: inspect groups of three.\n        throw new UnsupportedOperationException(\"triplets\");\n    }\n}",
            "level2": head + setup + loop +
                "                // TODO: use the sum to decide how to move.\n"
                "                throw new UnsupportedOperationException(\"pointer logic\");\n"
                "            }\n        }\n        return result;\n    }\n}",
            "level3": head + setup + loop +
                "                if (sum == 0) {\n"
                "                    // TODO: collect a unique triplet and move both pointers.\n"
                "                    throw new UnsupportedOperationException(\"triplet handling\");\n"
                "                } else if (sum < 0) {\n                    left++;\n"
                "                } else {\n                    right--;\n                }\n"
                "            }\n        }\n        return result;\n    }\n}",
            "solution": {**ANSWER, "code": head + setup + loop +
                "                if (sum == 0) {\n"
                "                    result.add(Arrays.asList(nums[i], nums[left], nums[right]));\n"
                "                    left++; right--;\n"
                "                    while (left < right && nums[left] == nums[left - 1]) left++;\n"
                "                    while (left < right && nums[right] == nums[right + 1]) right--;\n"
                "                } else if (sum < 0) {\n                    left++;\n"
                "                } else {\n                    right--;\n                }\n"
                "            }\n        }\n        return result;\n    }\n}"},
        }
        self.assertEqual(validate_linked_bundle(levels, context, "java")["solution"]["code"],
                         levels["solution"]["code"])
        unsafe = deepcopy(levels)
        unsafe["level2"] = unsafe["level2"].replace(
            'throw new UnsupportedOperationException("pointer logic");', "left++;")
        self.assertIn("UNSAFE_UNFINISHED_LOOP", [warning["code"] for warning in
            validate_linked_bundle(unsafe, context, "java")["warnings"]])

    def test_min_stack_javascript_stages_keep_one_pair_stack(self):
        with Session(self.engine) as session:
            context = find_problem_context(session, "min-stack", "paired-minimums", "javascript")
        constructor = "var MinStack = function() {\n    this.stack = [];\n};\n"
        def method(name, arg, body):
            return f"MinStack.prototype.{name} = function({arg}) {{\n{body}\n}};\n"
        todo = lambda action: f"    // TODO: {action}.\n    throw new Error('complete {action}');"
        previous = "    const previous = this.stack.length ? this.stack[this.stack.length - 1][1] : Infinity;\n"
        def version(level):
            push = (todo("store value with minimum") if level == 1 else
                    previous + (todo("finish pair insertion") if level == 2 else
                    "    this.stack.push([value, Math.min(previous, value)]);"))
            pop = todo("remove the last pair") if level < 4 else "    this.stack.pop();"
            top = todo("read the last value") if level < 3 else "    return this.stack[this.stack.length - 1][0];"
            minimum = todo("read the last minimum") if level < 4 else "    return this.stack[this.stack.length - 1][1];"
            return (constructor + method("push", "value", push) + method("pop", "", pop) +
                    method("top", "", top) + method("getMin", "", minimum))
        levels = {"level1": version(1), "level2": version(2), "level3": version(3),
                  "solution": {**ANSWER, "code": version(4)}}
        self.assertEqual(validate_linked_bundle(levels, context, "javascript")["solution"]["code"],
                         levels["solution"]["code"].strip())
        minimal = deepcopy(levels)
        minimal["level1"] = minimal["level1"].replace(
            "    this.stack = [];", "    // TODO: set up stack storage.\n    throw new Error('NotImplemented');")
        self.assertIn("INCOMPATIBLE_LEVEL_DESIGN", [warning["code"] for warning in
            validate_linked_bundle(minimal, context, "javascript")["warnings"]])
