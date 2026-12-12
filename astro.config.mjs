import { defineConfig } from 'astro/config';

// Rocky Mount Water Damage — rockymountwaterdamage.site
// One address only: apex https canonical; URLs have NO trailing slash
// (homepage is / only), matching the pasted URL set exactly.
export default defineConfig({
  site: 'https://rockymountwaterdamage.site',
  output: 'static',
  trailingSlash: 'never',
  build: { format: 'file' },
});
