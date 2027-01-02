"""Build an isolated MV3 archive. Never uploads, signs, or changes the installed unpacked build."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://leetcoach-alpha.onrender.com"
OUT = ROOT / "artifacts" / "store"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def icons():
    # Area sampling avoids ringing around the transparent edges of the flat artwork.
    with Image.open(ROOT / "design/logo-concepts/D-Lift.png", formats=["PNG"]) as image:
        require(image.size == (1024, 1024) and image.mode == "RGBA"
                and image.getchannel("A").getextrema() == (0, 255), "Review the Lift master.")
        # Keep the outer eighth fully transparent, including the wing's antialiased tip.
        mark = image.crop((128, 128, 896, 896))
        result = {}
        for size in (16, 32, 48, 128):
            margin = size // 8
            side = size - 2 * margin
            icon = Image.new("RGBA", (size, size))
            icon.paste(mark.resize((side, side), Image.Resampling.BOX), (margin, margin))
            png = BytesIO()
            icon.save(png, "PNG")
            result[f"icons/{size}.png"] = png.getvalue()
        return result


def notices():
    versions = json.loads((ROOT / "package-lock.json").read_text())["packages"]
    licenses = {}
    for name in ("react", "react-dom", "scheduler", "vite"):
        path = ROOT / "node_modules" / name
        package = json.loads((path / "package.json").read_text(encoding="utf-8"))
        require(package["version"] == versions["node_modules/" + name]["version"],
                "Installed dependency drift. Run npm ci.")
        if name == "vite":
            license_text = (path / "LICENSE.md").read_text(encoding="utf-8").split(
                "# Licenses of bundled dependencies")[0]
            name = "vite (module preload helper)"
        else:
            license_text = (path / "LICENSE").read_text(encoding="utf-8")
        require("Permission is hereby granted" in license_text and "COPYRIGHT HOLDERS" in license_text,
                "Review updated dependency notices.")
        licenses.setdefault(license_text.strip(), []).append(name + " " + package["version"])
    return ("\n\n".join(", ".join(packages) + "\n\n" + text
                        for text, packages in licenses.items()) + "\n").encode()


def build(output):
    env = dict(os.environ, LEETCOACH_API_ORIGIN=ORIGIN)
    subprocess.run(["npm.cmd" if os.name == "nt" else "npm", "run", "build:beta",
                    "--", "--outDir", str(output)], cwd=ROOT, env=env, check=True)
    artwork = icons()
    files = {}
    for path in output.rglob("*"):
        if path.is_file():
            name = path.relative_to(output).as_posix()
            if name in artwork:
                require(not path.is_symlink() and path.read_bytes() == artwork[name],
                        f"Icon differs from approved master: {name}")
                continue
            require(not path.is_symlink() and re.fullmatch(
                r"manifest\.json|sidePanel\.html|privacy\.html|(?:background|sidePanel)\.js|assets/sidePanel-[\w-]+\.css",
                name, re.ASCII), f"Unexpected file in hosted build: {name}")
            files[name] = path.read_text(encoding="utf-8").encode()
    require(len(files) == 6 and ORIGIN.encode() in files["sidePanel.js"], "Review hosted bundle.")
    manifest = json.loads(files["manifest.json"])
    require(manifest["manifest_version"] == 3 and manifest["name"] == "LeetCoach"
            and manifest["permissions"] == ["sidePanel", "storage"]
            and manifest["host_permissions"] == ["https://leetcode.com/*", ORIGIN + "/*"]
            and manifest["content_security_policy"] == {
                "extension_pages": f"script-src 'self'; object-src 'none'; connect-src {ORIGIN}"}
            and manifest["background"] == {"service_worker": "background.js", "type": "module"}
            and manifest["side_panel"] == {"default_path": "sidePanel.html"}
            and not (set(manifest) & {"key", "update_url", "content_scripts", "externally_connectable",
                                     "optional_permissions", "optional_host_permissions", "web_accessible_resources"}),
            "Review manifest identity, permissions and execution surfaces.")
    expected = {Path(path).stem: path for path in artwork}
    require(manifest["icons"] == expected and manifest["action"]["default_icon"] ==
            {k: v for k, v in expected.items() if k != "128"}, "Review icon references.")
    for path in artwork:
        require((output / path).is_file(), f"Missing icon: {path}")
    require(b'mailto:leetcoach.support@gmail.com' in files["privacy.html"] and
            b'icons/128.png' in files["sidePanel.js"], "Review contact or branding.")
    for ref in re.findall(rb'(?:src|href)="([^"]+)"', files["sidePanel.html"]):
        require(ref.decode().lstrip("/") in files, "Unexpected side panel resource.")
    require(not re.search(rb"\beval\s*\(|new Function\s*\(|sourceMappingURL|PRIVATE KEY-----|"
                          rb"gsk_[a-z0-9]{12,}|postgres(?:ql)?://|localhost|127\.0\.0\.1|GROQ_API_KEY",
                          b"\n".join(files.values()), re.I), "Review unexpected code or configuration.")
    files.update(artwork)
    return files, manifest


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    with TemporaryDirectory(prefix="leetcoach-store-") as folder:
        files, manifest = build(Path(folder) / "extension")
    files["THIRD_PARTY_NOTICES.txt"] = notices()
    name = f"LeetCoach-{manifest['version']}.zip"
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for path, content in sorted(files.items()):
            item = ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, content, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(data) as archive:
        require(archive.testzip() is None and len(archive.namelist()) == 11, "ZIP verification failed.")
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / name
    target.write_bytes(data.getvalue())
    digest = sha256(data.getvalue()).hexdigest()
    (OUT / (name + ".sha256")).write_bytes(f"{digest}  {name}\n".encode())
    print(target, digest)


if __name__ == "__main__":
    main()
