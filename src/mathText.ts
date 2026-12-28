// Format common algorithm notation as text only. Never interpret HTML or change
// stored provider output, copied code or inline code examples.
const symbols: Record<string, string> = {
  times: "×", cdot: "·", le: "≤", leq: "≤", ge: "≥", geq: "≥", neq: "≠",
  log: "log", ln: "ln", min: "min", max: "max", Theta: "Θ", Omega: "Ω",
  infty: "∞", approx: "≈", to: "→", left: "", right: ""
};

function power(digits: string) {
  return digits.replace(/\d/g, d => "⁰¹²³⁴⁵⁶⁷⁸⁹"[Number(d)]);
}

function group(value: string) {
  const term = value.trim();
  return /^(?:\d+|[a-zA-Z])$/.test(term) ? term : "(" + term + ")";
}

function fraction(match: string, top: string, bottom: string, _offset: number, expression: string) {
  const numerator = /^[a-zA-Z]\([^()]+\)$/.test(top) ? top : group(top);
  const ratio = numerator + " / " + group(bottom);
  // Keep the whole fraction together when it is part of a larger expression.
  return match.length === expression.length ? ratio : "(" + ratio + ")";
}

function formula(original: string, math: string) {
  const text = math.trim().replace(/\\\\(?=[a-zA-Z])/g, "\\")
    .replace(/\\mathcal\{O\}/g, "O")
    .replace(/\\([a-zA-Z]+)/g, (all, name) => Object.prototype.hasOwnProperty.call(symbols, name) ? symbols[name] : all)
    .replace(/\^\{(\d+)\}|\^(\d+)(?!\d|\.\d)/g, (_, braced, plain) => power(braced ?? plain))
    .replace(/\\sqrt\{([^{}]+)\}/g, (_, term) => "√" + group(term))
    .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, fraction);
  // Leave unfamiliar commands and incomplete expressions intact.
  return !text || /[\\{}]/.test(text) ? original : text;
}

export function mathText(value: string) {
  // Match only delimited math, simple fractions and Big O notation.
  return value.replace(/`[^`]*`|\\{1,2}\((.*?)\\{1,2}\)|\\{1,2}\[(.*?)\\{1,2}\]|\$\$(.*?)\$\$|\$([^\s$][^$\n]*?)\$|\\frac\{[^{}]+\}\{[^{}]+\}|\bO\([^)\n]*\)/gs,
    (raw, inline, display, block, dollar) => {
      if (raw.startsWith("`")) return raw;
      if (dollar && (/\s$/.test(dollar) || /^\d+([.,]\d+)?\s/.test(dollar))) return raw;
      return formula(raw, inline ?? display ?? block ?? dollar ?? raw);
    });
}
