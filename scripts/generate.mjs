// Generates the site.json configuration file for the Docker documentation.
// The navigation comes from scripts/nav.json, which import-docker-docs.mjs writes
// from the upstream docs (data/navigation and the content tree).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SITE_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const NAV_FILE = path.join(SITE_DIR, 'scripts', 'nav.json');
const GENERATED_DIR = path.join(SITE_DIR, '.vitepress', 'generated');

function main() {
  if (!fs.existsSync(NAV_FILE))
    throw new Error('scripts/nav.json is missing. Run "node scripts/import-docker-docs.mjs <docker-docs-repo>" first.');
  const { nav, sidebar } = JSON.parse(fs.readFileSync(NAV_FILE, 'utf8'));

  fs.mkdirSync(GENERATED_DIR, { recursive: true });
  const site = {
    locales: {
      root: {
        label: 'Docker',
        base: '/',
        nav,
        sidebar,
      },
    },
  };

  fs.writeFileSync(path.join(GENERATED_DIR, 'site.json'), JSON.stringify(site, null, 2));
  console.log(`[generate] Generated site.json (${Object.keys(sidebar).length} sidebars)`);
}

main();
