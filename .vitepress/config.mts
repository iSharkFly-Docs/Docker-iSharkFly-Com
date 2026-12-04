import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { defineConfig, type DefaultTheme, type LocaleConfig } from 'vitepress';

type NavGroup = { text: string; link?: string; items: { text: string; link?: string; items?: { text: string; link: string }[] }[] };

type GeneratedLocale = {
  label: string;
  base: string;
  nav: { categories: NavGroup[]; reference: { text: string; link: string }[] };
  sidebar: DefaultTheme.SidebarMulti;
};

const siteFile = path.join(path.dirname(fileURLToPath(import.meta.url)), 'generated', 'site.json');
if (!fs.existsSync(siteFile))
  throw new Error('Run "node scripts/generate.mjs" first. The file .vitepress/generated/site.json is missing.');
const site: { locales: Record<string, GeneratedLocale> } = JSON.parse(fs.readFileSync(siteFile, 'utf8'));
const rootDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const englishSrcDir = path.join(rootDir, 'src');

const EN_PREFIX = '/en';
const FORUM_URL = 'https://www.isharkfly.com/tag/docker';
const REPO_URL = 'https://github.com/iSharkFly-Docs/Docker-Docs';

// iSharkFly links shown as a dropdown at the end of the nav bar.
function isharkflyNav(zh: boolean): DefaultTheme.NavItem {
  return {
    text: 'iSharkFly',
    items: [
      { text: 'iSharkFly', link: FORUM_URL },
      { text: zh ? '文档导航' : 'Docs Portal', link: 'https://docs.isharkfly.com/' },
      { text: zh ? '本站源码' : 'Source Code', link: 'https://src.sharkdat.com/iSharkFly-Docs/Docker-iSharkFly-Com' },
    ],
  };
}

const zhText: Record<string, string> = {
  'Overview': '概览',
  'AI & agents': 'AI 与智能体',
  'Application development': '应用开发',
  'Administration & security': '管理与安全',
  'Accounts & administration': '账户与管理',
  'Reference': '参考',
  'Related reference': '相关参考',
  'Docker Sandboxes': 'Docker 沙箱',
  'Models & assistants': '模型与助手',
  'Build & Run': '构建与运行',
  'Images & supply chain': '镜像与供应链',
  'Testing': '测试',
  'Get started': '快速开始',
  'Get Docker': '获取 Docker',
  'Manuals': '手册',
  'Release notes': '发行说明',
  'FAQs': '常见问题',
  'Security': '安全',
  'Support': '支持',
  'Troubleshoot': '故障排查',
};

function enLink(link: string) {
  return link.startsWith('/') ? EN_PREFIX + link : link;
}

function mapSidebar(
  sidebar: DefaultTheme.SidebarMulti,
  mapLink: (link: string) => string,
  mapGroupText: (text: string) => string,
): DefaultTheme.SidebarMulti {
  const mapItems = (items: DefaultTheme.SidebarItem[]): DefaultTheme.SidebarItem[] => items.map(item => ({
    ...item,
    ...(item.items ? { text: mapGroupText(item.text ?? ''), items: mapItems(item.items) } : {}),
    ...(item.link ? { link: mapLink(item.link) } : {}),
  }));
  return Object.fromEntries(Object.entries(sidebar).map(([key, value]) => [
    mapLink(key),
    Array.isArray(value) ? mapItems(value) : { ...value, base: mapLink(value.base), items: mapItems(value.items) },
  ]));
}

function mapNav(locale: GeneratedLocale, mapLink: (link: string) => string, t: (text: string) => string): DefaultTheme.NavItem[] {
  const categories = locale.nav.categories.map(c => ({
    text: t(c.text),
    items: [
      ...(c.link ? [{ text: t('Overview'), link: mapLink(c.link) }] : []),
      ...c.items.map(g => ({ text: t(g.text), items: (g.items ?? []).map(i => ({ text: i.text, link: mapLink(i.link!) })) })),
    ],
  })) as DefaultTheme.NavItem[];
  const reference: DefaultTheme.NavItem = {
    text: t('Reference'),
    activeMatch: `^${mapLink('/reference/')}`,
    items: locale.nav.reference.map(r => ({ text: r.text, link: mapLink(r.link) })),
  };
  return [...categories, reference];
}

const zhThemeText: DefaultTheme.Config = {
  outline: { level: [2, 3], label: '本页目录' },
  docFooter: { prev: '上一页', next: '下一页' },
  darkModeSwitchLabel: '外观',
  lightModeSwitchTitle: '切换到浅色模式',
  darkModeSwitchTitle: '切换到深色模式',
  sidebarMenuLabel: '菜单',
  returnToTopLabel: '回到顶部',
  langMenuLabel: '切换语言',
  skipToContentLabel: '跳到正文',
  notFound: {
    title: '页面未找到',
    quote: '你要找的页面不存在，或者已经被移动。',
    linkLabel: '返回首页',
    linkText: '返回首页',
  },
  footer: {
    message: '基于 Apache License 2.0 发布。',
    copyright: 'Copyright © Docker Inc.',
  },
};

const zhSearchText = {
  button: { buttonText: '搜索', buttonAriaLabel: '搜索' },
  modal: {
    displayDetails: '显示详细列表',
    resetButtonTitle: '清除查询',
    backButtonTitle: '关闭搜索',
    noResultsText: '没有找到结果',
    footer: {
      selectText: '选择',
      selectKeyAriaLabel: '回车',
      navigateText: '切换',
      navigateUpKeyAriaLabel: '向上',
      navigateDownKeyAriaLabel: '向下',
      closeText: '关闭',
      closeKeyAriaLabel: 'Esc',
    },
  },
};

// Pages written only in Chinese (i18n/zh/ without an English page in src/).
const zhOnlySidebar: DefaultTheme.SidebarMulti = {
  '/in-action/': [
    {
      text: 'Docker 实践',
      link: '/in-action/',
      items: [
        {
          text: '操作系统镜像',
          link: '/in-action/os-image/',
          items: [
            { text: 'Alpine', link: '/in-action/os-image/alpine' },
            { text: 'BusyBox', link: '/in-action/os-image/busybox' },
          ],
        },
      ],
    },
    { text: '联系方式', link: '/contact' },
  ],
};

const zhLocales: LocaleConfig<DefaultTheme.Config> = {};
const enLocales: LocaleConfig<DefaultTheme.Config> = {};

for (const [key, locale] of Object.entries(site.locales)) {
  const zh = (text: string) => zhText[text] ?? text;
  zhLocales[key] = {
    label: '简体中文',
    lang: 'zh-CN',
    link: locale.base,
    title: 'Docker 文档',
    description: 'iSharkFly Docker 中文文档和手册',
    themeConfig: {
      ...zhThemeText,
      nav: [
        ...mapNav(locale, link => link, zh),
        { text: '实践', link: '/in-action/', activeMatch: '^/(in-action/|contact)' },
        isharkflyNav(true),
      ],
      sidebar: { ...mapSidebar(locale.sidebar, link => link, zh), ...zhOnlySidebar },
    },
  };

  const enBase = enLink(locale.base);
  enLocales[key === 'root' ? 'en' : `en/${key}`] = {
    label: 'English',
    lang: 'en-US',
    link: enBase,
    title: 'Docker Docs',
    description: 'Docker documentation',
    themeConfig: {
      nav: [
        ...mapNav(locale, enLink, text => text),
        isharkflyNav(false),
      ],
      sidebar: mapSidebar(locale.sidebar, enLink, text => text),
    },
  };
}

const locales: LocaleConfig<DefaultTheme.Config> = { ...zhLocales };
for (const key of Object.keys(enLocales).sort((a, b) => b.length - a.length))
  locales[key] = enLocales[key];

function listPages(dir: string, rel = ''): string[] {
  if (!fs.existsSync(dir))
    return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const entryRel = rel + entry.name;
    if (entry.isDirectory()) {
      if (!rel && (['zh', 'en', 'public'].includes(entry.name) || site.locales[entry.name]))
        return [];
      return listPages(path.join(dir, entry.name), `${entryRel}/`);
    }
    return entry.name.endsWith('.md') ? [entryRel] : [];
  });
}

const pagesByLanguage = Object.fromEntries(Object.keys(site.locales).map(key => [
  key,
  listPages(key === 'root' ? englishSrcDir : path.join(englishSrcDir, key)),
]));

export default defineConfig({
  srcDir: 'site',
  lang: 'zh-CN',
  title: 'Docker 文档',
  description: 'iSharkFly Docker 中文文档和手册',
  cleanUrls: true,
  // 站点配置（含全部侧边栏，约 480 KB）放到单独的 JS chunk 中，而不是内联到 3,000 多个 HTML 页面里
  metaChunk: true,
  lastUpdated: false,
  ignoreDeadLinks: true,
  // 构建时生成 .vitepress/dist/sitemap.xml
  sitemap: {
    hostname: 'https://docker-docs.isharkfly.com/',
    // 中文页面在根目录、英文页面在 /en/ 下：互相标注 hreflang，方便搜索引擎关联两种语言的同一页面
    transformItems: items => {
      const urls = new Set(items.map(item => item.url));
      return items.map(item => {
        const zhUrl = item.url.replace(/^en\//, '');
        const enUrl = `en/${zhUrl}`;
        if (!urls.has(zhUrl) || !urls.has(enUrl))
          return item;
        return {
          ...item,
          links: [
            { lang: 'zh-CN', url: zhUrl },
            { lang: 'en', url: enUrl },
            { lang: 'x-default', url: zhUrl },
          ],
        };
      });
    },
  },
  locales,
  head: [
    ['link', { rel: 'icon', href: 'https://docs.docker.com/favicons/docs@2x.ico' }],
    // Google Tag Manager
    ['script', {}, `(function (w, d, s, l, i) {
        w[l] = w[l] || [];
        w[l].push({
            'gtm.start':
                new Date().getTime(), event: 'gtm.js'
        });
        var f = d.getElementsByTagName(s)[0],
            j = d.createElement(s), dl = l != 'dataLayer' ? '&l=' + l : '';
        j.async = true;
        j.src =
            'https://www.googletagmanager.com/gtm.js?id=' + i + dl;
        f.parentNode.insertBefore(j, f);
    })(window, document, 'script', 'dataLayer', 'GTM-W3NL9V');`],
    // End Google Tag Manager
    // Matomo Tag Manager
    ['script', {}, `var _mtm = window._mtm = window._mtm || [];
    _mtm.push({'mtm.startTime': (new Date().getTime()), 'event': 'mtm.Start'});
    (function() {
      var d=document, g=d.createElement('script'), s=d.getElementsByTagName('script')[0];
      g.async=true; g.src='https://analytics.sharkdat.com/js/container_yMtZdGlf.js'; s.parentNode.insertBefore(g,s);
    })();`],
    // End Matomo Tag Manager
  ],
  markdown: {
    theme: { light: 'github-light', dark: 'github-dark' },
    // Upstream uses languages that Shiki does not bundle (e.g. "dockerfile" variants); fall back to plain text.
    defaultHighlightLang: 'text',
    config: md => {
      // 避免正文中的 {{ }} 和行内代码被 Vue 当作模板解析
      const defaultCodeInline = md.renderer.rules.code_inline!;
      md.renderer.rules.code_inline = (tokens, idx, options, env, self) =>
        defaultCodeInline(tokens, idx, options, env, self).replace(/^<code/, '<code v-pre');
      // 缩进式代码块（非 ``` 围栏）中的 {{ }} 同样不能被 Vue 解析
      const defaultCodeBlock = md.renderer.rules.code_block!;
      md.renderer.rules.code_block = (tokens, idx, options, env, self) =>
        defaultCodeBlock(tokens, idx, options, env, self).replace(/^<pre/, '<pre v-pre');
      const defaultText = md.renderer.rules.text!;
      md.renderer.rules.text = (tokens, idx, options, env, self) =>
        defaultText(tokens, idx, options, env, self).replace(/\{\{/g, '&#123;&#123;').replace(/\}\}/g, '&#125;&#125;');
    },
  },
  themeConfig: {
    logo: 'https://docs.docker.com/assets/images/docker-logo.svg',
    search: {
      provider: 'local',
      options: {
        locales: Object.fromEntries(Object.keys(zhLocales).map(key => [key, { translations: zhSearchText }])),
      },
    },
    outline: { level: [2, 3] },
    socialLinks: [
      { icon: 'github', link: REPO_URL },
    ],
    editLink: undefined,
    footer: {
      message: 'Released under the Apache License 2.0.',
      copyright: 'Copyright © Docker Inc.',
    },
    languageSwitcher: {
      enPrefix: EN_PREFIX,
      pages: pagesByLanguage,
    },
  } as DefaultTheme.Config,
  vite: {
    build: { chunkSizeWarningLimit: 4096 },
    resolve: {
      alias: [
        {
          find: /^.*\/VPNavBarTranslations\.vue$/,
          replacement: fileURLToPath(new URL('./theme/components/NavBarLanguageSwitcher.vue', import.meta.url)),
        },
        {
          find: /^.*\/VPNavScreenTranslations\.vue$/,
          replacement: fileURLToPath(new URL('./theme/components/NavScreenLanguageSwitcher.vue', import.meta.url)),
        },
      ],
    },
    plugins: [
      {
        // 文档工具链只安装在 .vitepress/node_modules，项目根目录没有 node_modules。
        // SSR 构建时 *.md 会 import "vue" 和 "vue/server-renderer"，Vite 从页面目录向上查找解析不到
        // （Jenkins 上报 "Rollup failed to resolve import"）。SSR 产物在 .vitepress/.temp/ 中由 Node 运行，
        // 能从 .vitepress/node_modules 加载这些包，所以 SSR 时直接标为 external。
        name: 'docs-tools-ssr-externals',
        enforce: 'pre',
        resolveId(id, _importer, options) {
          if (options?.ssr && /^(vue|@vue\/[^/]+)(\/.*)?$/.test(id))
            return { id, external: true };
        },
      },
    ],
  },
});
