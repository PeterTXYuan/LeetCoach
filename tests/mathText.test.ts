import { describe, expect, it } from "vitest";
import { mathText } from "../src/mathText";

describe("mathematical notation in coaching text", () => {
  it("formats the pair count and Big O in the same sentence", () => {
    expect(mathText(String.raw`O(n^2) – we examine all \(\frac{n(n-1)}{2}\) pairs.`))
      .toBe("O(n²) – we examine all n(n-1) / 2 pairs.");
    expect(mathText(String.raw`\\(\\frac{n(n-1)}{2}\\)`)).toBe("n(n-1) / 2");
  });

  it("keeps math grouped and handles common generated delimiters", () => {
    expect(mathText(String.raw`\[\frac{a+b}{c+d}\] or $2\frac{x}{y}$`)).toBe("(a+b) / (c+d) or 2(x / y)");
    expect(mathText(String.raw`$$\mathcal{O}(n^{12} \log n)$$ and \(a \times b \leq \sqrt{n}\)`))
      .toBe("O(n¹² log n) and a × b ≤ √n");
  });

  it("keeps code examples, XOR, prices and unsupported notation readable verbatim", () => {
    for (const raw of ["Use `O(n^2)` or x^2 in code", "$5 and $10", "O(n^2.5)",
      String.raw`\(\unknown{x}\)`, String.raw`\(\frac{n}{`]) {
      expect(mathText(raw)).toBe(raw);
    }
  });
});
