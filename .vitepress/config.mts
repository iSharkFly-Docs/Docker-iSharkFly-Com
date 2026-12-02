import { defineConfig, type DefaultTheme } from 'vitepress';

const FORUM_URL = 'https://www.isharkfly.com/tag/docker';
const REPO_URL = 'https://github.com/iSharkFly-Docs/Docker-Docs';

// 与 Angular-iSharkFly-Com 一致：导航栏末尾的 iSharkFly 下拉菜单
const isharkflyNav: DefaultTheme.NavItem = {
  text: 'iSharkFly',
  items: [
    { text: 'iSharkFly', link: FORUM_URL },
    { text: '文档导航', link: 'https://docs.isharkfly.com/' },
    { text: '本站源码', link: 'https://src.sharkdat.com/iSharkFly-Docs/Docker-iSharkFly-Com' },
  ],
};

// 侧边栏
const sidebar: DefaultTheme.SidebarItem[] = [
  {
    text: 'Docker 文档和手册',
    items: [
      { text: '文档介绍和快速链接', link: '/' },
      { text: '联系方式', link: '/CONTACT' },
    ],
  },
  {
    text: '实践',
    items: [
      { text: 'Docker 实践', link: '/in-action/' },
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
  {
    text: '快速导航',
    items: [
      { text: 'WWW.ISHARKFLY.COM', link: FORUM_URL },
      { text: 'Docker 官方文档', link: 'https://docs.docker.com/' },
    ],
  },
];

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

export default defineConfig({
  srcDir: '.',
  srcExclude: ['node_modules/**'],
  // README.md 作为首页
  rewrites: { 'README.md': 'index.md' },
  lang: 'zh-CN',
  title: 'Docker 文档手册',
  description: 'iSharkFly Docker 文档和手册',
  cleanUrls: true,
  lastUpdated: false,
  ignoreDeadLinks: true,
  head: [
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
  ],
  markdown: {
    theme: { light: 'github-light', dark: 'github-dark' },
    config: md => {
      // 避免正文中的 {{ }} 和行内代码被 Vue 当作模板解析
      const defaultCodeInline = md.renderer.rules.code_inline!;
      md.renderer.rules.code_inline = (tokens, idx, options, env, self) =>
        defaultCodeInline(tokens, idx, options, env, self).replace(/^<code/, '<code v-pre');
      const defaultText = md.renderer.rules.text!;
      md.renderer.rules.text = (tokens, idx, options, env, self) =>
        defaultText(tokens, idx, options, env, self).replace(/\{\{/g, '&#123;&#123;').replace(/\}\}/g, '&#125;&#125;');
    },
  },
  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      { text: '实践', link: '/in-action/', activeMatch: '^/in-action/' },
      { text: '联系方式', link: '/CONTACT' },
      isharkflyNav,
    ],
    sidebar,
    search: {
      provider: 'local',
      options: { translations: zhSearchText },
    },
    socialLinks: [
      { icon: 'github', link: REPO_URL },
    ],
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一页', next: '下一页' },
    darkModeSwitchLabel: '外观',
    lightModeSwitchTitle: '切换到浅色模式',
    darkModeSwitchTitle: '切换到深色模式',
    sidebarMenuLabel: '菜单',
    returnToTopLabel: '回到顶部',
    skipToContentLabel: '跳到正文',
    notFound: {
      title: '页面未找到',
      quote: '你要找的页面不存在，或者已经被移动。',
      linkLabel: '返回首页',
      linkText: '返回首页',
    },
    footer: {
      message: '基于 MIT 许可证发布。',
      copyright: 'Copyright © ossez.com',
    },
  },
  vite: {
    build: { chunkSizeWarningLimit: 4096 },
    plugins: [
      {
        // 与 Docsify-iSharkFly-Com 一致：文档工具链只安装在 .vitepress/node_modules，项目根目录没有 node_modules。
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
