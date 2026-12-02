// Imports the Docker documentation (Hugo site) from a checkout of
// https://github.com/docker/docs into src/, converting Hugo-specific Markdown
// (shortcodes, content-path links, page bundles) to VitePress Markdown.
//
// Usage: node scripts/import-docker-docs.mjs <path-to-docker-docs-repo>
//
// - Pages are laid out by their docs.docker.com URL (content/manuals/ is served
//   from the site root), so root-relative links keep working.
// - Content that upstream mounts from other repositories (hugo.yaml module
//   imports) is read from the vendored copies in _vendor/.
// - CLI reference pages, RHEL-family install pages and API overviews, which
//   upstream builds with Hugo content adapters, are generated from the data files.
// - The sidebar structure is written to scripts/nav.json and consumed by generate.mjs.
// - Requires the "yaml" package in .vitepress/node_modules:
//     npm install --prefix .vitepress --no-save --no-package-lock yaml@2.8.1
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const SITE_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC_DIR = path.join(SITE_DIR, 'src');
const NAV_FILE = path.join(SITE_DIR, 'scripts', 'nav.json');
const UPSTREAM_SITE = 'https://docs.docker.com';
const YAML = createRequire(path.join(SITE_DIR, '.vitepress', 'noop.js'))('yaml');

const repoRoot = process.argv[2] && path.resolve(process.argv[2]);
if (!repoRoot || !fs.existsSync(path.join(repoRoot, 'hugo.yaml')) || !fs.existsSync(path.join(repoRoot, 'content')))
  throw new Error('Usage: node scripts/import-docker-docs.mjs <path-to-docker-docs-repo>');

const posix = path.posix;
const hugo = YAML.parse(read(path.join(repoRoot, 'hugo.yaml')));
const siteParams = hugo.params ?? {};
let warnings = 0;

function read(file) {
  return fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
}

function warn(message) {
  console.warn(`[import-docker-docs] ${message}`);
  warnings++;
}

function walk(dir, rel = '') {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const entryRel = rel ? `${rel}/${entry.name}` : entry.name;
    return entry.isDirectory() ? walk(path.join(dir, entry.name), entryRel) : [entryRel];
  });
}

// ---------------------------------------------------------------------------
// Source files: content/ plus vendored module mounts
// ---------------------------------------------------------------------------

const contentFiles = new Map(); // content-relative path -> absolute file
const dataFiles = new Map(); // data-relative path -> absolute file

for (const rel of walk(path.join(repoRoot, 'content')))
  contentFiles.set(rel, path.join(repoRoot, 'content', rel));
for (const rel of walk(path.join(repoRoot, 'data')))
  dataFiles.set(rel, path.join(repoRoot, 'data', rel));

function globToRegExp(glob) {
  return new RegExp(`^${glob.replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '[^/]*').replace(/\?/g, '.')}$`);
}

for (const imp of hugo.module?.imports ?? []) {
  const vendorDir = path.join(repoRoot, '_vendor', imp.path);
  for (const mount of imp.mounts ?? []) {
    const target = mount.target.replace(/\/$/, '');
    const map = target.startsWith('content/') ? contentFiles : target.startsWith('data/') ? dataFiles : null;
    if (!map) continue;
    const prefix = target.slice(target.indexOf('/') + 1);
    const source = path.join(vendorDir, mount.source);
    if (!fs.existsSync(source)) {
      warn(`vendored mount missing: ${imp.path}/${mount.source}`);
      continue;
    }
    if (fs.statSync(source).isFile()) {
      map.set(prefix, source);
      continue;
    }
    const include = (mount.files ?? []).filter(f => !f.startsWith('!')).map(globToRegExp);
    const exclude = (mount.files ?? []).filter(f => f.startsWith('!')).map(f => globToRegExp(f.slice(1).trim()));
    for (const rel of walk(source)) {
      const name = posix.basename(rel);
      if (include.length && !include.some(r => r.test(name) || r.test(rel))) continue;
      if (exclude.some(r => r.test(name) || r.test(rel))) continue;
      map.set(`${prefix}/${rel}`, path.join(source, rel));
    }
  }
}

function dataYaml(rel) {
  const file = dataFiles.get(rel);
  return file ? YAML.parse(read(file)) : undefined;
}

function dataJson(rel) {
  const file = dataFiles.get(rel);
  return file ? JSON.parse(read(file)) : undefined;
}

// ---------------------------------------------------------------------------
// Pages
// ---------------------------------------------------------------------------

function splitFrontMatter(text) {
  const m = text.match(/^---\n([\s\S]*?)\n---[ \t]*(?:\n|$)/);
  if (!m) return { fm: {}, body: text };
  let fm = {};
  try {
    fm = YAML.parse(m[1]) ?? {};
  } catch (e) {
    warn(`front matter not parsed: ${e.message.split('\n')[0]}`);
  }
  // Hugo front matter keys are case-insensitive.
  const lower = Object.fromEntries(Object.entries(fm).map(([k, v]) => [k.toLowerCase(), v]));
  return { fm: lower, body: text.slice(m[0].length) };
}

const pages = []; // { rel, fm, body, url, isSection, rendered, generated }
const pageByRel = new Map();

// content path -> URL path without leading slash; sections end in "index".
function urlFor(rel, fm) {
  if (fm.url) {
    const clean = String(fm.url).replace(/^\/+|\/+$/g, '');
    return /(^|\/)_?index\.md$/.test(rel) ? (clean ? `${clean}/index` : 'index') : clean;
  }
  let url = rel.replace(/^manuals\//, '').replace(/\.md$/, '');
  url = url.replace(/(^|\/)_index$/, '$1index');
  return url;
}

function addPage(rel, fm, body, generated = false) {
  if (fm.draft === true) return;
  const build = fm.build ?? fm._build ?? {};
  const isSection = /(^|\/)_index\.md$/.test(rel);
  const page = {
    rel,
    fm,
    body,
    url: urlFor(rel, fm),
    isSection,
    rendered: build.render !== 'never' && build.render !== false && build.render !== 'link',
    listed: build.list !== 'never',
    generated,
  };
  pages.push(page);
  pageByRel.set(rel, page);
  return page;
}

for (const [rel, file] of contentFiles) {
  if (!rel.endsWith('.md') || rel.startsWith('includes/')) continue;
  const { fm, body } = splitFrontMatter(read(file));
  addPage(rel, fm, body);
}

// --- CLI reference (content adapter reference/cli/_content.gotmpl) -----------

const CLI_SHORTCUTS = {
  'docker/ps': '/reference/cli/docker/container/ls/',
  'docker/run': '/reference/cli/docker/container/run/',
  'docker/exec': '/reference/cli/docker/container/exec/',
  'docker/build': '/reference/cli/docker/buildx/build/',
  'docker/images': '/reference/cli/docker/image/ls/',
  'docker/pull': '/reference/cli/docker/image/pull/',
  'docker/push': '/reference/cli/docker/image/push/',
  'docker/info': '/reference/cli/docker/system/info/',
};

const cliCommands = new Map(); // command -> data
for (const [rel, file] of dataFiles) {
  if (!/^cli\/[^/]+\/[^/]+\.ya?ml$/.test(rel)) continue;
  const data = YAML.parse(read(file));
  if (!data?.command || data.hidden) continue;
  const words = data.command.split(' ').length;
  const isAlias = String(data.aliases ?? '').split(', ').some(a => a.split(' ').length > words);
  if (isAlias) continue;
  cliCommands.set(data.command, data);
}

function cliRel(command, isSection) {
  const p = command.replace(/ /g, '/');
  return `reference/cli/${p}${isSection ? '/_index.md' : '.md'}`;
}

for (const [command, data] of cliCommands) {
  const isSection = Boolean(data.cname) || [...cliCommands.keys()].some(c => c.startsWith(`${command} `));
  addPage(cliRel(command, isSection), { title: command, description: data.short, cli: data }, '', true);
}
for (const [p, gotoUrl] of Object.entries(CLI_SHORTCUTS)) {
  const page = addPage(`reference/cli/${p}.md`, { title: p.replace(/\//g, ' '), params: { sidebar: { goto: gotoUrl } } }, '', true);
  page.rendered = false;
}

// --- sbx CLI reference (reference/cli/sbx/_content.gotmpl) -------------------

const sbxCommands = new Map();
for (const [rel, file] of dataFiles) {
  if (!/^sbx_cli\/[^/]+\.ya?ml$/.test(rel)) continue;
  const data = YAML.parse(read(file));
  if (data?.name) sbxCommands.set(data.name, data);
}
for (const [name, data] of sbxCommands) {
  const hasChildren = (data.see_also ?? []).some(s => s.split(' - ')[0].startsWith(`${name} `));
  addPage(cliRel(name, hasChildren || name === 'sbx'), { title: name, description: data.synopsis, sbx: data }, '', true);
}

// --- RHEL-family install pages (manuals/engine/install/_content.gotmpl) ------

{
  const adapter = contentFiles.get('manuals/engine/install/_content.gotmpl');
  const include = contentFiles.get('includes/engine-install-rhel.md');
  if (adapter && include) {
    const src = read(adapter);
    const body = splitFrontMatter(read(include)).body;
    for (const m of src.matchAll(/\(dict\s+("path"[\s\S]*?)\n\s*\)/g)) {
      const block = m[1];
      const str = key => block.match(new RegExp(`"${key}"\\s+"([^"]*)"`))?.[1];
      const list = key => [...(block.match(new RegExp(`"${key}"\\s+\\(slice([^)]*)\\)`))?.[1] ?? '').matchAll(/"?([\w.-]+)"?/g)].map(x => x[1]);
      const name = str('name');
      const arches = list('arches').map(a => `\`${a}\``);
      const archList = arches.length > 2 ? `${arches.slice(0, -1).join(', ')}, or ${arches.at(-1)}` : arches.join(' or ');
      addPage(`manuals/engine/install/${str('path')}.md`, {
        title: `Install Docker Engine on ${name}`,
        linktitle: name,
        description: `Learn how to install Docker Engine on ${name}. These instructions cover the different installation methods, how to uninstall, and next steps.`,
        weight: Number(block.match(/"weight"\s+(\d+)/)?.[1] ?? 0),
        params: {
          toc_max: 4,
          'download-url-base': `https://download.docker.com/linux/${str('repo')}`,
          distro: name,
          'distro-versions': list('versions').map(v => `- ${name} ${v}`).join('\n'),
          'distro-arches': archList,
        },
      }, body, true);
    }
  }
}

// --- API reference overviews (reference/api/_content.gotmpl) ----------------

const apiReference = dataJson('api-reference.json');
if (apiReference) {
  if (!pageByRel.has('reference/api/_index.md'))
    addPage('reference/api/_index.md', { title: 'Docker APIs', linktitle: 'API reference', description: 'Explore Docker HTTP APIs, connection requirements, and versioned references.', apiCatalog: true }, '', true);
  for (const api of apiReference.apis) {
    if (api.authoredOverview) continue;
    const dir = api.url.replace(/^\/+|\/+$/g, '');
    addPage(`${dir}/_index.md`, {
      title: `${api.title} API ${api.version}`,
      linktitle: 'Latest',
      description: `${api.title} HTTP API reference, version ${api.version}.`,
      weight: 1,
      api,
    }, '', true);
  }
}

// ---------------------------------------------------------------------------
// Page tree (Hugo sections)
// ---------------------------------------------------------------------------

const sectionDirs = new Map(); // content dir -> section page
for (const page of pages) {
  if (page.isSection) sectionDirs.set(posix.dirname(page.rel) === '.' ? '' : posix.dirname(page.rel), page);
}

function pageDir(page) {
  const dir = posix.dirname(page.rel);
  return dir === '.' ? '' : dir;
}

function parentSection(page) {
  let dir = pageDir(page);
  if (page.isSection || posix.basename(page.rel) === 'index.md') {
    if (!dir) return null;
    dir = posix.dirname(dir) === '.' ? '' : posix.dirname(dir);
  }
  for (;;) {
    if (sectionDirs.has(dir)) return sectionDirs.get(dir);
    if (!dir) return null;
    dir = posix.dirname(dir) === '.' ? '' : posix.dirname(dir);
  }
}

const children = new Map(); // section page -> child pages
for (const page of pages) {
  const parent = parentSection(page);
  if (!parent || parent === page) continue;
  if (!children.has(parent)) children.set(parent, []);
  children.get(parent).push(page);
}

function label(page) {
  if (page.fm.cli || page.fm.sbx) return page.fm.title.split(' ').at(-1);
  if (page.rel.startsWith('reference/cli/') && page.generated) return page.fm.title.split(' ').at(-1);
  return String(page.fm.linktitle ?? page.fm.title ?? posix.basename(page.rel, '.md'));
}

function sortPages(list) {
  const weight = p => (Number(p.fm.weight) > 0 ? Number(p.fm.weight) : Infinity);
  return [...list].sort((a, b) => weight(a) - weight(b) || label(a).localeCompare(label(b), 'en'));
}

function sidebarParams(page) {
  return page.fm.params?.sidebar ?? page.fm.sidebar ?? {};
}

// ---------------------------------------------------------------------------
// Links
// ---------------------------------------------------------------------------

const urlIndex = new Map(); // URL path without slashes -> page
for (const page of pages) {
  if (!page.rendered) continue;
  const key = page.url.replace(/(^|\/)index$/, '').replace(/\/$/, '');
  if (urlIndex.has(key)) {
    warn(`duplicate URL /${key}: ${urlIndex.get(key).rel} and ${page.rel}`);
    continue;
  }
  urlIndex.set(key, page);
}

function pageLink(page) {
  if (page.url === 'index') return '/';
  return page.url.endsWith('/index') ? `/${page.url.slice(0, -'index'.length)}` : `/${page.url}`;
}

const assets = new Map(); // public path -> absolute source file

function asset(contentRel) {
  const file = contentFiles.get(contentRel);
  if (!file || contentRel.endsWith('.md')) return null;
  const publicPath = `assets/${contentRel.replace(/^manuals\//, '')}`;
  assets.set(publicPath, file);
  return `/${publicPath}`;
}

function staticAsset(urlPath) {
  const file = path.join(repoRoot, 'static', urlPath);
  if (!fs.existsSync(file) || !fs.statSync(file).isFile()) return null;
  const publicPath = `assets/static/${urlPath}`;
  assets.set(publicPath, file);
  return `/${publicPath}`;
}

const pagesByName = new Map(); // file name -> pages, for Hugo's unique-name lookup
for (const page of pages) {
  if (page.generated) continue;
  const name = posix.basename(page.rel);
  if (!pagesByName.has(name)) pagesByName.set(name, []);
  pagesByName.get(name).push(page);
}

// Mirrors Hugo's ref/GetPage: "x.md" may be a section "x/_index.md", and
// "index.md" and "_index.md" are interchangeable.
function findPage(base) {
  const clean = posix.normalize(base).replace(/^\/+|\/+$/g, '').replace(/\.md$/, '');
  const dir = posix.dirname(clean) === '.' ? '' : `${posix.dirname(clean)}/`;
  const candidates = /(^|\/)_?index$/.test(clean)
    ? [`${dir}_index.md`, `${dir}index.md`]
    : [`${clean}.md`, `${clean}/_index.md`, `${clean}/index.md`, clean];
  for (const prefix of ['', 'manuals/'])
    for (const c of candidates) {
      const page = pageByRel.get(prefix + c);
      if (page) return page;
    }
  return null;
}

function findByName(linkPath) {
  const name = posix.basename(linkPath.replace(/[?#].*$/, ''));
  const matches = pagesByName.get(name.endsWith('.md') ? name : `${name}.md`) ?? [];
  return matches.length === 1 ? matches[0] : null;
}

function resolveTarget(target, page) {
  // Absolute links to docs.docker.com stay on this site when the page exists here.
  const upstream = target.match(/^https?:\/\/docs\.docker\.com(\/[^?#]*)?([?#].*)?$/);
  if (upstream) {
    const found = urlIndex.get((upstream[1] ?? '/').replace(/^\/+|\/+$/g, ''));
    return found ? pageLink(found) + (upstream[2] ?? '') : target;
  }
  if (/^([a-z][a-z0-9+.-]*:|\/\/|#|\{)/i.test(target) || !target) return target;
  const [, rawPath, suffix = ''] = target.match(/^([^?#]*)(.*)$/);
  let linkPath;
  try {
    linkPath = decodeURI(rawPath);
  } catch {
    linkPath = rawPath;
  }
  if (!linkPath) return target;

  if (!linkPath.startsWith('/') || linkPath.endsWith('.md')) {
    const base = linkPath.startsWith('/') ? posix.normalize(linkPath.slice(1)) : posix.normalize(posix.join(pageDir(page), linkPath));
    const found = findPage(base)
      ?? (linkPath.startsWith('/') ? null : findPage(linkPath))
      ?? (linkPath.endsWith('.md') ? findByName(linkPath) : null);
    if (found?.rendered) return pageLink(found) + suffix;
    if (found?.fm.params?.sidebar?.goto) return found.fm.params.sidebar.goto + suffix;
    // Images and files: relative to the page file, or (render hooks) to the page URL.
    const urlBase = posix.normalize(posix.join(page.url.replace(/(^|\/)index$/, ''), linkPath));
    const file = asset(base) ?? asset(`manuals/${base}`) ?? asset(urlBase) ?? asset(`manuals/${urlBase}`);
    if (file) return file + suffix;
    if (linkPath.endsWith('.md') || !linkPath.startsWith('/'))
      warn(`${page.rel}: unresolved link ${target}`);
    return `${UPSTREAM_SITE}/${base.replace(/^manuals\//, '').replace(/(_?index)?\.md$/, '')}${suffix}`;
  }

  const key = linkPath.replace(/^\/+|\/+$/g, '');
  const found = urlIndex.get(key);
  if (found) return pageLink(found) + suffix;
  const file = asset(key) ?? asset(`manuals/${key}`) ?? staticAsset(key);
  if (file) return file + suffix;
  return `${UPSTREAM_SITE}${linkPath}${suffix}`;
}

// ---------------------------------------------------------------------------
// Shortcodes
// ---------------------------------------------------------------------------

const SHORTCODE = /\{\{([<%])\s*(\/)?\s*([\w.-]+)((?:"(?:[^"\\]|\\.)*"|'[^']*'|`[^`]*`|[^"'`>%])*?)\s*[>%]\}\}/g;
const ESCAPED_SHORTCODE = /\{\{([<%])\/\*([\s\S]*?)\*\/([>%])\}\}/g;

function parseArgs(source) {
  const args = { _: [] };
  const trimmed = source.replace(/\s*\/\s*$/, '');
  for (const m of trimmed.matchAll(/(?:([\w-]+)=)?("(?:[^"\\]|\\.)*"|'[^']*'|`[^`]*`|[^\s"'`]+)/g)) {
    let value = m[2];
    if (/^["'`]/.test(value)) value = value.slice(1, -1).replace(/\\"/g, '"');
    if (m[1]) args[m[1]] = value;
    else args._.push(value);
  }
  return args;
}

function tokenize(text) {
  const tokens = [];
  let last = 0;
  for (const m of text.matchAll(SHORTCODE)) {
    if (m.index > last) tokens.push({ type: 'text', value: text.slice(last, m.index) });
    const selfClosing = /\/\s*$/.test(m[4]);
    tokens.push({ type: 'sc', close: Boolean(m[2]), name: m[3], args: parseArgs(m[4]), selfClosing, raw: m[0] });
    last = m.index + m[0].length;
  }
  if (last < text.length) tokens.push({ type: 'text', value: text.slice(last) });
  return tokens;
}

function parseNodes(tokens) {
  const root = { children: [] };
  const stack = [root];
  for (let i = 0; i < tokens.length; i++) {
    const t = tokens[i];
    const top = stack.at(-1);
    if (t.type === 'text') { top.children.push(t); continue; }
    if (t.close) {
      const idx = stack.findLastIndex(n => n.name === t.name);
      if (idx > 0) stack.length = idx;
      continue;
    }
    const node = { type: 'sc', name: t.name, args: t.args, children: [], paired: false };
    top.children.push(node);
    if (t.selfClosing) continue;
    // Paired when a matching close tag follows at the same nesting depth.
    let depth = 0;
    for (let j = i + 1; j < tokens.length; j++) {
      const u = tokens[j];
      if (u.type !== 'sc' || u.name !== t.name || u.selfClosing) continue;
      if (!u.close) depth++;
      else if (depth === 0) { node.paired = true; break; } else depth--;
    }
    if (node.paired) stack.push(node);
  }
  return root.children;
}

function dedent(text) {
  const lines = text.replace(/^\n+|\s+$/g, '').split('\n');
  const indent = Math.min(...lines.filter(l => l.trim()).map(l => l.match(/^ */)[0].length));
  return lines.map(l => l.slice(Number.isFinite(indent) ? indent : 0)).join('\n');
}

function indentRest(text, indent) {
  return text.split('\n').map((l, i) => (i && l ? indent + l : l)).join('\n');
}

function quoteProp(value) {
  return String(value).replace(/\\/g, '\\\\').replace(/'/g, '\\\'').replace(/"/g, '&quot;');
}

function paramValue(name, page) {
  const lookup = (obj, key) => key.split('.').reduce((o, k) => (o == null ? undefined : o[k] ?? o[k.toLowerCase()]), obj);
  return lookup(page.fm.params ?? {}, name) ?? lookup(page.fm, name) ?? lookup(siteParams, name) ?? '';
}

const BADGE_TYPES = { blue: 'info', violet: 'tip', green: 'tip', amber: 'warning', yellow: 'warning', red: 'danger', gray: 'info' };
const summary = dataYaml('summary.yaml') ?? {};

function renderSummaryBar(feature, page) {
  const data = summary[feature];
  if (!data) {
    warn(`${page.rel}: unknown summary-bar feature ${feature}`);
    return '';
  }
  const rows = [];
  if (data.subscription) rows.push(`**Subscription:** ${[].concat(data.subscription).join(', ')}`);
  if (data.availability) rows.push(`**Availability:** ${data.availability}`);
  if (data.requires) rows.push(`**Requires:** ${data.requires}`);
  if (data.for) rows.push(`**For:** ${data.for}`);
  return rows.map(r => `> ${r}`).join('  \n');
}

function renderDesktopInstall(args) {
  const b = args.build_path ?? '/';
  const lines = ['Download Docker Desktop:', ''];
  if (args.all || args.win) lines.push(`- [Windows](https://desktop.docker.com/win/main/amd64${b}Docker%20Desktop%20Installer.exe)`);
  if (args.win_arm_release) lines.push(`- [Windows ARM ${args.win_arm_release}](https://desktop.docker.com/win/main/arm64${b}Docker%20Desktop%20Installer.exe)`);
  if (args.all || args.mac) {
    lines.push(`- [Mac (Apple chip)](https://desktop.docker.com/mac/main/arm64${b}Docker.dmg)`);
    lines.push(`- [Mac (Intel chip)](https://desktop.docker.com/mac/main/amd64${b}Docker.dmg)`);
  }
  if (args.all || args.linux) {
    lines.push(`- [Linux (Debian)](https://desktop.docker.com/linux/main/amd64${b}docker-desktop-amd64.deb)`);
    lines.push(`- [Linux (RPM)](https://desktop.docker.com/linux/main/amd64${b}docker-desktop-x86_64.rpm)`);
    lines.push(`- [Linux (Arch)](https://desktop.docker.com/linux/main/amd64${b}docker-desktop-x86_64.pkg.tar.zst)`);
  }
  return lines.join('\n');
}

function renderNodes(nodes, page, ctx) {
  let out = '';
  for (const node of nodes) {
    if (node.type === 'text') { out += node.value; continue; }
    const indent = out.match(/(?:^|\n)([ \t]*)$/)?.[1] ?? '';
    out += indentRest(renderShortcode(node, page, ctx), indent);
  }
  return out;
}

function renderShortcode(node, page, ctx) {
  const { name, args } = node;
  const inner = () => renderNodes(node.children, page, ctx);
  switch (name) {
    case 'include': {
      const rel = `includes/${args._[0]}`;
      const file = contentFiles.get(rel);
      if (!file) { warn(`${page.rel}: include not found ${rel}`); return ''; }
      return renderShortcodes(splitFrontMatter(read(file)).body, page, ctx).replace(/\s+$/, '');
    }
    case 'param':
      return String(paramValue(args._[0] ?? args.name, page));
    case 'tabs': {
      const tabs = node.children.filter(n => n.type === 'sc' && n.name === 'tab');
      const labels = tabs.map((t, i) => String(t.args.name ?? t.args._[0] ?? `Tab ${i + 1}`).trim());
      const list = labels.map(l => `{label:'${quoteProp(l)}',value:'${quoteProp(l)}'}`);
      const group = args.group ? ` group-id="${quoteProp(args.group)}"` : '';
      const items = tabs.map((t, i) => `<TabItem value="${quoteProp(labels[i])}">\n\n${dedent(renderNodes(t.children, page, ctx))}\n\n</TabItem>`);
      return `<Tabs :tabs="[${list.join(',')}]"${group}>\n\n${items.join('\n\n')}\n\n</Tabs>`;
    }
    case 'tab':
      return dedent(inner());
    case 'accordion':
      return `<details class="details custom-block">\n<summary>${args.title ?? ''}</summary>\n\n${dedent(inner())}\n\n</details>`;
    case 'experimental': {
      const body = dedent(inner()).split('\n').map(l => (l ? `> ${l}` : '>')).join('\n');
      return `> [!WARNING]\n> **${args.title ?? 'Experimental'}**\n>\n${body}`;
    }
    case 'summary-bar':
      return renderSummaryBar(args.feature_name ?? args._[0], page);
    case 'release-date':
      return `*${args.date ?? ''}*`;
    case 'grid': {
      const items = page.fm[args.items ?? 'grid'] ?? page.fm.params?.[args.items ?? 'grid'] ?? [];
      return items.map(i => `- ${i.link ? `[${i.title}](${i.link})` : `**${i.title}**`}${i.description ? `: ${String(i.description).trim()}` : ''}`).join('\n');
    }
    case 'setting-metadata':
      return [`- Type: ${args.type}`, `- Default: ${args.default}`, ...(args.env ? [`- Environment variable: \`${args.env}\``] : [])].join('\n');
    case 'button':
      return `[${args.text}](${args.url})`;
    case 'inline-image':
      return `![${args.alt ?? ''}](${args.src}${args.title ? ` "${args.title}"` : ''})`;
    case 'figure':
      return `![${args.alt ?? ''}](${args.src})${args.caption ? `\n\n*${args.caption}*` : ''}`;
    case 'badge':
      return `<Badge type="${BADGE_TYPES[args.color] ?? 'info'}" text="${quoteProp(args.text ?? '')}" />`;
    case 'desktop-install':
    case 'desktop-install-v2':
      return renderDesktopInstall(args);
    case 'youtube-embed':
      return `<iframe src="https://www.youtube-nocookie.com/embed/${args._[0] ?? args.id}" title="YouTube video" style="width:100%;aspect-ratio:16/9;border:0" allowfullscreen></iframe>`;
    case 'card':
      return `- ${args.link ? `[**${args.title}**](${args.link})` : `**${args.title}**`}${args.description ? `: ${args.description}` : ''}`;
    case 'copy-as-prompt':
      return dedent(inner());
    case 'recipe-list': {
      const section = page.isSection ? page : parentSection(page);
      const list = sortPages((children.get(section) ?? []).filter(p => sidebarParams(p).group === args.group && p.rendered));
      return list.map(p => `- [${label(p)}](/${p.rel})${p.fm.description ? `: ${String(p.fm.description).trim()}` : ''}`).join('\n');
    }
    case 'interactive-diagram': {
      const rel = posix.normalize(posix.join(pageDir(page), args.src));
      const file = contentFiles.get(rel);
      if (!file) { warn(`${page.rel}: diagram not found ${rel}`); return ''; }
      const d = YAML.parse(read(file));
      const steps = (d.steps ?? []).map((s, i) => `${i + 1}. **${s.label}**: ${String(s.body ?? '').trim()}`);
      return [`**${d.title}**`, '', String(d.description ?? '').trim(), '', ...steps].join('\n');
    }
    case 'custom_role_permissions.inline': {
      const data = dataYaml('custom_role_permissions.yaml') ?? {};
      const esc = s => String(s).replace(/\|/g, '\\|');
      return (data.groups ?? []).filter(g => g.relations?.length).map(g =>
        `## ${g.name}\n\n| Permission | Description |\n| :--------- | :---------- |\n${g.relations.map(r => `| ${esc(r.name)} | ${esc(r.description)} |`).join('\n')}`).join('\n\n');
    }
    case 'apiVersionPrevious.inline': {
      const [major, minor] = String(siteParams.latest_engine_api_version).split('.').map(Number);
      return `\`\`\`console\n$ DOCKER_API_VERSION=${major}.${minor - 1}\n\`\`\``;
    }
    default:
      if (name.endsWith('.inline')) {
        // Inline shortcodes without template code: the first use defines the text, "/ " reuses it.
        if (node.paired) {
          const text = dedent(inner());
          if (/\{\{/.test(text)) warn(`${page.rel}: inline shortcode ${name} has template code`);
          ctx.inline.set(name, text);
          return text;
        }
        return ctx.inline.get(name) ?? '';
      }
      warn(`${page.rel}: unsupported shortcode ${name}`);
      return node.paired ? inner() : '';
  }
}

function renderShortcodes(text, page, ctx = { inline: new Map() }) {
  return renderNodes(parseNodes(tokenize(text)), page, ctx);
}

// ---------------------------------------------------------------------------
// Markdown conversion
// ---------------------------------------------------------------------------

// HTML elements (and global Vue components) that may appear as raw HTML.
const HTML_TAGS = new Set(`a abbr address area article aside audio b bdi bdo blockquote br button canvas caption cite code col
colgroup data dd del details dfn div dl dt em embed fieldset figcaption figure footer form h1 h2 h3 h4 h5 h6 header hr i
iframe img input ins kbd label legend li main map mark meter nav noscript object ol optgroup option output p param picture
pre progress q rp rt ruby s samp section select small source span strong sub summary sup svg table tbody td textarea tfoot
th thead time tr track u ul var video wbr center font path g circle rect line polyline polygon ellipse text defs use
Badge Tabs TabItem`.split(/\s+/));

function convertFenceInfo(info) {
  const m = info.match(/^\s*([\w+#.-]*)\s*(?:\{(.*)\})?\s*$/);
  if (!m) return info;
  const attrs = m[2] ?? '';
  const title = attrs.match(/title\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s,}]+))/);
  const hl = attrs.match(/hl_lines\s*=\s*(?:\[([^\]]*)\]|"([^"]*)"|([\d-]+))/);
  const lines = hl ? (hl[1] ?? hl[2] ?? hl[3]).replace(/["'\s]/g, '').replace(/,+/g, ',').replace(/^,|,$/g, '') : '';
  let lang = m[1] || (title || lines ? 'text' : '');
  if (lang === 'go-html-template' || lang === 'gotmpl') lang = 'go-template';
  return `${lang}${lines ? `{${lines.replace(/\s/g, '').replace(/ /g, ',')}}` : ''}${title ? ` [${title[1] ?? title[2] ?? title[3]}]` : ''}`;
}

// Splits text into prose and code (fenced blocks, inline code spans).
function mapProse(text, fn) {
  const out = [];
  const lines = text.split('\n');
  let fence = null;
  let prose = [];
  const flush = () => {
    if (!prose.length) return;
    // In raw HTML lines backticks are literal text, not code spans.
    const chunks = prose.join('\n').split(/^([ \t]*<\/?[A-Za-z][^\n]*)$/m);
    out.push(chunks.map((chunk, n) => (n % 2 ? fn(chunk)
      : chunk.split(/(`+[^`\n]*?`+)/).map((part, i) => (i % 2 ? part : fn(part))).join(''))).join(''));
    prose = [];
  };
  for (const line of lines) {
    const f = line.match(/^(\s*(?:>\s*)*)(`{3,}|~{3,})(.*)$/);
    if (f && !fence) {
      flush();
      fence = f[2];
      out.push(`${f[1]}${f[2]}${convertFenceInfo(f[3])}`);
      continue;
    }
    if (fence) {
      if (f && f[2].startsWith(fence[0]) && f[2].length >= fence.length && !f[3].trim()) fence = null;
      out.push(line);
      continue;
    }
    prose.push(line);
  }
  flush();
  return out.join('\n');
}

function convertProse(text, page) {
  return text
    // Upstream typo: <kdb>…</kbd>.
    .replace(/<kdb>/g, '<kbd>')
    // Markdown links and images.
    .replace(/(\]\()(<?)([^)\s>]+)(>?)/g, (_, pre, lt, target, gt) => `${pre}${lt}${resolveTarget(target, page)}${gt}`)
    // Reference-style link definitions.
    .replace(/^(\s*\[(?!\^)[^\]]+\]:\s*)(\S+)/gm,(_, pre, target) => `${pre}${resolveTarget(target, page)}`)
    // Raw HTML attributes.
    .replace(/\b(href|src)="([^"]+)"/g, (_, attr, target) => `${attr}="${resolveTarget(target, page)}"`)
    // Tags that are not HTML (e.g. "<container>" placeholders in prose) would be compiled by Vue.
    .replace(/<(\/?)([A-Za-z][\w-]*)(?=[\s/>])/g, (m, slash, tag) => (HTML_TAGS.has(tag) ? m : `&lt;${slash}${tag}`))
    .replace(/<(script|style)\b/gi, '&lt;$1');
}

function hasTitleHeading(body) {
  return /^\s*(<!--[\s\S]*?-->\s*)*#\s+\S/.test(body);
}

function frontMatter(page) {
  const fm = { title: String(page.fm.title ?? label(page)) };
  if (page.fm.description) fm.description = String(page.fm.description).trim();
  if (page.fm.toc_max || page.fm.params?.toc_max)
    fm.outline = [Math.max(2, Number(page.fm.toc_min ?? 2)), Math.min(6, Number(page.fm.toc_max ?? page.fm.params.toc_max))];
  return `---\n${YAML.stringify(fm).trimEnd()}\n---\n\n`;
}

// --- generated page bodies --------------------------------------------------

const SKIP_DEFAULTS = new Set(['[]', 'map[]', 'false', '0', '0s', 'default', '\'\'', '""', '']);

function cellText(s) {
  return String(s).trim().replace(/\|/g, '\\|').replace(/\n/g, '<br>');
}

function childLinks(page) {
  return sortPages((children.get(page) ?? []).filter(p => p.rendered));
}

function cliBody(page) {
  const d = page.fm.cli;
  const out = [`# ${d.command}`, ''];
  if (d.short) out.push(`**Description:** ${d.short}`, '');
  if (d.usage) out.push(`**Usage:** \`${d.usage}\``, '');
  if (d.aliases) {
    const aliases = d.aliases.split(', ').filter(a => a !== d.command);
    if (aliases.length) out.push(`**Aliases:** ${aliases.map(a => `\`${a}\``).join(', ')}`, '');
  }
  if (d.deprecated) out.push('> [!WARNING]', '> **Deprecated**', '>', '> This command is deprecated. It may be removed in a future Docker version.', '');
  if (d.experimental || d.experimentalcli) out.push('> [!NOTE]', '> **Experimental**', '>', '> This command is experimental. Experimental features are intended for testing and feedback as their functionality or design may change between releases without warning or can be removed entirely in a future release.', '');
  if (d.kubernetes) out.push('**Orchestrator:** Kubernetes', '');
  if (d.swarm) out.push('**Orchestrator:** Swarm', '');
  if (d.long) out.push('## Description', '', d.long, '');
  const options = (d.options ?? []).filter(o => !o.hidden);
  if (options.length) {
    out.push('## Options', '', '| Option | Default | Description |', '|--------|---------|-------------|');
    for (const o of options) {
      const def = o.default_value !== undefined && !SKIP_DEFAULTS.has(String(o.default_value)) ? `\`${cellText(o.default_value)}\`` : '';
      const flags = [o.min_api_version && `API ${o.min_api_version}+`, o.deprecated && '**Deprecated**', o.experimental && '**experimental (daemon)**',
        o.experimentalcli && '**experimental (CLI)**', o.kubernetes && '**Kubernetes**', o.swarm && '**Swarm**'].filter(Boolean).join(' ');
      out.push(`| ${o.shorthand ? `\`-${o.shorthand}\`, ` : ''}\`--${o.option}\` | ${def} | ${[flags, o.description ? cellText(o.description) : ''].filter(Boolean).join(' ')} |`);
    }
    out.push('');
  }
  if (d.examples) out.push('## Examples', '', d.examples, '');
  if (page.isSection) {
    const subs = childLinks(page).filter(p => p.fm.cli);
    if (subs.length) {
      out.push('## Subcommands', '', '| Command | Description |', '|---------|-------------|');
      for (const p of subs) out.push(`| [\`${p.fm.title}\`](/${p.rel}) | ${cellText(p.fm.cli.short ?? '')} |`);
      out.push('');
    }
  }
  return out.join('\n');
}

function sbxBody(page) {
  const d = page.fm.sbx;
  const out = [`# ${d.name}`, ''];
  if (d.synopsis) out.push(`**Description:** ${String(d.synopsis).trim()}`, '');
  if (d.usage) out.push(`**Usage:** \`${d.usage}\``, '');
  if (d.experimental) out.push('> [!NOTE]', '> **Experimental**', '>', '> This command is experimental. Experimental features are intended for testing and feedback as their functionality or design may change between releases without warning or can be removed entirely in a future release.', '');
  if (d.description) out.push('## Description', '', d.description, '');
  if (page.isSection) {
    const subs = childLinks(page).filter(p => p.fm.sbx);
    if (subs.length) {
      out.push('## Commands', '', '| Command | Description |', '|---------|-------------|');
      for (const p of subs) out.push(`| [\`${p.fm.title}\`](/${p.rel}) | ${p.fm.sbx.experimental ? '**experimental** ' : ''}${cellText(p.fm.sbx.synopsis ?? '')} |`);
      out.push('');
    }
  }
  const table = (title, opts) => {
    const list = (opts ?? []).filter(o => o.name !== 'help');
    if (!list.length) return;
    out.push(`## ${title}`, '', '| Option | Default | Description |', '|--------|---------|-------------|');
    for (const o of list) {
      const def = o.default_value !== undefined && !['[]', 'false', ''].includes(String(o.default_value)) ? `\`${cellText(o.default_value)}\`` : '';
      out.push(`| ${o.shorthand ? `\`-${o.shorthand}\`, ` : ''}\`--${o.name}\` | ${def} | ${o.experimental ? '**experimental** ' : ''}${cellText(o.usage ?? '')} |`);
    }
    out.push('');
  };
  table('Options', d.options);
  table('Global options', d.inherited_options);
  if (d.example) out.push('## Examples', '', '```console', String(d.example).replace(/^ {2,6}/gm, '').trim(), '```', '');
  return out.join('\n');
}

function apiBody(page) {
  const api = page.fm.api;
  const out = [`# ${page.fm.title}`, '', String(api.description ?? '').trim(), ''];
  if (api.servers?.length) out.push('## Servers', '', ...api.servers.map(s => `- \`${s.url ?? s}\`${s.description ? `: ${s.description}` : ''}`), '');
  const byTag = new Map();
  for (const op of api.operations) {
    const tag = op.tags?.[0] ?? 'Operations';
    if (!byTag.has(tag)) byTag.set(tag, []);
    byTag.get(tag).push(op);
  }
  out.push('## Operations', '', `Full request and response details are on [docs.docker.com](${UPSTREAM_SITE}${api.url}).`, '');
  for (const [tag, ops] of byTag) {
    out.push(`### ${tag}`, '', '| Method | Path | Summary |', '|--------|------|---------|');
    for (const op of ops) out.push(`| \`${op.method}\` | \`${cellText(op.path)}\` | [${cellText(op.summary ?? op.id)}](${UPSTREAM_SITE}${op.url}) |`);
    out.push('');
  }
  return out.join('\n');
}

function apiCatalogBody() {
  const out = ['# Docker APIs', '', 'Explore Docker HTTP APIs, connection requirements, and versioned references.', ''];
  for (const api of apiReference.apis)
    out.push(`- [${api.title} API](${api.url})${api.experimental ? ' <Badge type="warning" text="Experimental" />' : ''}`);
  return out.join('\n');
}

const products = dataJson('navigation/products.json') ?? {};
const categories = dataJson('navigation/categories.json') ?? [];
const references = dataJson('navigation/references.json') ?? [];

function productLink(product) {
  return product.root;
}

function categoryBody(page) {
  const out = [];
  if (page.fm.layout === 'category-directory') {
    for (const c of categories) out.push(`- [${c.label}](${c.landing})`);
  } else {
    const category = categories.find(c => c.landing === `/${page.url.replace(/index$/, '')}`) ?? categories.find(c => page.rel === `c/${c.id}/_index.md`);
    for (const group of category?.groups ?? []) {
      out.push(`## ${group.label}`, '');
      for (const e of group.entries ?? []) {
        const product = products[e.collection];
        if (product) out.push(`- [${product.label}](${productLink(product)})`);
        else if (e.link) out.push(`- [${e.label ?? e.link}](${e.link})`);
      }
      out.push('');
    }
  }
  return out.join('\n');
}

function referenceDirectoryBody() {
  return references.map(r => `- [${r.label}](${r.root})`).join('\n');
}

function pageBody(page) {
  if (page.fm.cli) return cliBody(page);
  if (page.fm.sbx) return sbxBody(page);
  if (page.fm.api) return apiBody(page);
  if (page.fm.apiCatalog) return apiCatalogBody();
  let body = page.body;
  if (['category', 'category-directory'].includes(page.fm.layout)) body += `\n\n${categoryBody(page)}`;
  if (page.fm.layout === 'reference-directory' || page.rel === 'reference/_index.md') body += `\n\n${referenceDirectoryBody()}`;
  if (page.rel === 'reference/api/_index.md' && apiReference) body += `\n\n${apiCatalogBody().split('\n').slice(4).join('\n')}`;
  return body;
}

function convertPage(page) {
  let text = renderShortcodes(pageBody(page).replace(ESCAPED_SHORTCODE, (_, a, inner, b) => `\u0000ESC${a}${inner}${b}\u0000`), page);
  text = mapProse(text, prose => convertProse(prose, page));
  text = text.replace(/\u0000ESC([<%])([\s\S]*?)([>%])\u0000/g, '{{$1$2$3}}');
  const heading = page.url === 'index' ? 'Docker Documentation' : page.fm.title ?? label(page);
  if (!hasTitleHeading(text)) text = `# ${heading}\n\n${text.replace(/^\s+/, '')}`;
  const outside = mapProse(text, prose => prose.replace(/\{\{[<%]/g, '\u0001')).split('\u0001').length - 1;
  if (outside) warn(`${page.rel}: ${outside} shortcode(s) left in prose`);
  return frontMatter(page) + text.replace(/\s+$/, '') + '\n';
}

// ---------------------------------------------------------------------------
// Navigation
// ---------------------------------------------------------------------------

function badgeHtml(page) {
  const badge = sidebarParams(page).badge;
  return badge?.text ? ` <span class="nav-badge nav-badge-${BADGE_TYPES[badge.color] ?? 'info'}">${badge.text}</span>` : '';
}

function sidebarItems(section) {
  const list = sortPages((children.get(section) ?? []).filter(p => p.listed && p.fm.sitemap !== false));
  const toItem = page => {
    const kids = page.isSection ? sidebarItems(page) : [];
    const goto = sidebarParams(page).goto;
    const item = { text: label(page) + badgeHtml(page) };
    if (goto || page.rendered) item.link = goto ?? pageLink(page);
    if (kids.length) Object.assign(item, { collapsed: true, items: kids });
    return item.link || kids.length ? item : null;
  };
  const groups = sidebarParams(section).groups ?? [];
  const ungrouped = list.filter(p => !groups.includes(sidebarParams(p).group)).map(toItem).filter(Boolean);
  const grouped = groups.map(g => ({ text: g, items: list.filter(p => sidebarParams(p).group === g).map(toItem).filter(Boolean) }))
    .filter(g => g.items.length);
  return [...ungrouped, ...grouped];
}

function sidebarFor(rootUrl, title, related = []) {
  const key = rootUrl.replace(/^\/+|\/+$/g, '');
  const root = findPage(key) ?? urlIndex.get(key.replace(/^manuals\//, ''));
  if (!root) {
    warn(`sidebar root not found: ${rootUrl}`);
    return null;
  }
  const items = [{ text: title ?? label(root), link: root.rendered ? pageLink(root) : undefined, items: sidebarItems(root) }];
  const relatedItems = related.map(r => findPage(r.replace(/^\/+|\/+$/g, ''))).filter(Boolean)
    .map(p => ({ text: label(p), link: p.rendered ? pageLink(p) : (sidebarParams(p).goto ?? pageLink(p)) }));
  if (relatedItems.length) items.push({ text: 'Related reference', items: relatedItems });
  // VitePress matches sidebar keys as prefixes of the page path ("compose/index.md", "reference/dockerfile.md").
  return { key: root.isSection ? pageLink(root) : `/${root.url}`, items };
}

function buildNav() {
  const sidebar = {};
  const add = s => { if (s && !sidebar[s.key]) sidebar[s.key] = s.items; };
  // The docker CLI tree owns every page below it (navigation/context.html).
  add(sidebarFor('/reference/cli/docker', 'docker'));
  for (const r of references) {
    if (r.root.startsWith('/reference/cli/docker/')) continue;
    add(sidebarFor(r.root, r.label));
  }
  for (const p of Object.values(products)) add(sidebarFor(p.root, p.label, p.references ?? []));
  // Fallback: one sidebar per top-level section that no product covers.
  for (const page of pages) {
    if (!page.isSection || !page.rendered) continue;
    const parent = parentSection(page);
    if (parent && parent.url !== 'index' && parent.url !== 'reference/index') continue;
    if (['c/index', 'index'].includes(page.url) || page.rel.startsWith('c/')) continue;
    add(sidebarFor(`/${page.rel.replace(/\/_index\.md$/, '')}`));
  }

  const nav = {
    categories: categories.map(c => ({
      text: c.label,
      link: c.landing,
      items: (c.groups ?? []).map(g => ({
        text: g.label,
        items: (g.entries ?? []).map(e => products[e.collection]).filter(Boolean).map(p => ({ text: p.label, link: productLink(p).replace(/^\/manuals\//, '/') })),
      })).filter(g => g.items.length),
    })),
    reference: references.map(r => ({ text: r.label, link: r.root })),
  };
  // Root paths in the navigation data are content paths.
  const fix = link => {
    if (!link || /^https?:/.test(link)) return link;
    const page = findPage(link.replace(/^\/+|\/+$/g, '')) ?? urlIndex.get(link.replace(/^\/+|\/+$/g, ''));
    return page ? pageLink(page) : link;
  };
  for (const c of nav.categories) {
    c.link = fix(c.link);
    for (const g of c.items) for (const i of g.items) i.link = fix(i.link);
  }
  for (const r of nav.reference) r.link = fix(r.link);
  return { nav, sidebar };
}

// ---------------------------------------------------------------------------

function main() {
  const navigation = buildNav();

  fs.rmSync(SRC_DIR, { recursive: true, force: true });
  let written = 0;
  for (const page of pages) {
    if (!page.rendered) continue;
    const out = path.join(SRC_DIR, `${page.url}.md`);
    if (fs.existsSync(out)) continue;
    let text = convertPage(page);
    // Links produced from content paths in generated tables ("/<rel>") are resolved here.
    text = text.replace(/\]\(\/([^)\s]+\.md)\)/g, (m, rel) => {
      const p = pageByRel.get(rel);
      return p ? `](${pageLink(p)})` : m;
    });
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, text);
    written++;
  }

  for (const [publicPath, file] of assets) {
    const out = path.join(SRC_DIR, 'public', publicPath);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.copyFileSync(file, out);
  }

  const upstream = (() => {
    try {
      const head = fs.readFileSync(path.join(repoRoot, '.git', 'HEAD'), 'utf8').trim();
      const ref = head.startsWith('ref: ') ? fs.readFileSync(path.join(repoRoot, '.git', head.slice(5)), 'utf8').trim() : head;
      return ref;
    } catch {
      return undefined;
    }
  })();
  fs.writeFileSync(NAV_FILE, JSON.stringify({ upstream, ...navigation }, null, 2) + '\n');
  console.log(`[import-docker-docs] ${written} pages, ${assets.size} assets, ${Object.keys(navigation.sidebar).length} sidebars, ${warnings} warnings. Navigation: scripts/nav.json`);
}

main();
