import { defineConfig } from 'astro/config';
import { fileURLToPath } from 'node:url';

export default defineConfig({
  output: 'static',
  trailingSlash: 'always',
  redirects: {
    '/purity/': '/targets/?view=market',
    '/migration/': { destination: '/rotation/', status: 301 },
  },
  // Keep redirects in routing configuration without emitting a legacy HTML page.
  build: { redirects: false },
  server: { port: 4322 },
  vite: {
    // Prerender chunks move inside dist; resolve the read-only KB root before bundling.
    define: { __KB_ROOT__: JSON.stringify(fileURLToPath(new URL('../', import.meta.url))) },
  },
});
