import { readFileSync } from "node:fs";
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { betaOrigin } from "./scripts/betaOrigin";

export default defineConfig(({ mode }) => {
  const beta = mode === "beta";
  const origin = beta ? betaOrigin(process.env.LEETCOACH_API_ORIGIN) : "http://localhost:8000";
  const manifest = JSON.parse(readFileSync("public/manifest.json", "utf8"));
  manifest.host_permissions.push(`${origin}/*`);
  manifest.content_security_policy = {
    extension_pages: `script-src 'self'; object-src 'none'; connect-src ${origin}`
  };
  return {
    publicDir: false,
    define: { __LEETCOACH_BETA__: beta, __LEETCOACH_API_ORIGIN__: JSON.stringify(origin) },
    plugins: [react(), {
      name: "leetcoach-manifest",
      generateBundle() {
        this.emitFile({ type: "asset", fileName: "manifest.json", source: JSON.stringify(manifest, null, 2) });
        for (const fileName of Object.values<string>(manifest.icons)) {
          this.emitFile({ type: "asset", fileName, source: readFileSync(`public/${fileName}`) });
        }
        if (origin === "https://leetcoach-alpha.onrender.com") {
          this.emitFile({ type: "asset", fileName: "privacy.html", source: readFileSync("docs/privacy/index.html", "utf8") });
        }
      },
      writeBundle(_, bundle) {
        if (!beta) return;
        for (const file of Object.values(bundle)) {
          const text = file.type === "chunk" ? file.code : file.source.toString();
          if (/\/starter-code\/batch|\/solution\b|localhost|127\.\d+\.|\[::1\]|0\.0\.0\.0|gsk_[\w-]{16,}|\bsk-[\w-]{24,}|PRIVATE KEY-----|GROQ_API_KEY/i.test(text))
            this.error(`Unsafe beta artifact: ${file.fileName}`);
        }
      }
    }],
    build: {
      outDir: beta ? "dist-beta" : "dist",
      rollupOptions: {
        input: { sidePanel: "sidePanel.html", background: "src/background.ts" },
        output: { entryFileNames: "[name].js" }
      }
    }
  };
});
