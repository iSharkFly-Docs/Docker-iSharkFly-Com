# iSharkFly Docker 文档和手册

iSharkFly Docker 文档和手册，使用 VitePress 构建。

因为最近项目的工作需要，要求使用 Docker 来对项目进行容器化。

我们可能会用到项目中的一些有关的内容，因此特地整理的了一些相关的文档和翻译。

## Docker 是什么

Docker 是一个开源的应用容器引擎，让开发者可以打包他们的应用以及依赖包到一个可移植的容器中，然后发布到任何流行的 Linux
机器上，也可以实现虚拟化。容器是完全使用沙箱机制，相互之间不会有任何接口。

### Docker的组成
一个完整的Docker有以下几个部分组成:
* docker Client客户端
* Docker Daemon守护进程
* Docker Image镜像
* Docker Container容器

我们通过客户端写命令，然后客户端将命令发送给守护进程，守护进程再将命令执行的结果返回给客户端，这就使我们能通过命令查看执行结果，镜像就是容器的源代码，容器通过镜像启动，使用仓库来保存用户构建的镜像，仓库分为共有和私有。

## 文档结构
本文档的编译发布版本访问地址：[docker-docs.isharkfly.com](https://docker-docs.isharkfly.com) （本 WIKI 中的内容将会与GitHub
中的源代码转换文件在线同步发布）。

iSharkFly（鲨鱼君） 有关 Docker
相关文档和讨论，请访问：[https://www.isharkfly.com/tags/c/computer-technology/system-and-container/25/docker](https://www.isharkfly.com/tags/c/computer-technology/system-and-container/25/docker)

GitHub 上有关 iSharkFly Docker
的项目的源代码文件：[https://github.com/iSharkFly-Docs/Docker-Docs](https://github.com/iSharkFly-Docs/Docker-Docs)

如果您有兴趣参与我们的小组和项目，请使用下面的联系方式和我们联系：

| 联系方式名称       | 联系方式                                                                                                                                                                       |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 电子邮件         | [yhu@ossez.com](mailto:yhu@ossez.com)                                                                                                                                      |
| QQ 或微信       | 103899765                                                                                                                                                                  |
| 社区论坛         | [https://www.isharkfly.com/tags/c/computer-technology/system-and-container/25/docker](https://www.isharkfly.com/tags/c/computer-technology/system-and-container/25/docker) |
| iSharkFly KB | [track.ossez.com/articles](https://track.ossez.com/articles)                                                                                                               |

## 微信及公众平台

我们建议您通过社区论坛来和我们进行沟通，请关注我们的微信公众号。

![](https://cdn.ossez.com/img/cwikius/cwikius-qr-wechat-search-w400.png)

## 文档和手册快速导航

有关相关文档和我们参考过的一些内容的快速导航。

| 网站地址                     | 网站链接                                         |
|--------------------------|----------------------------------------------|
| CWIKIUS Docker Docs 在线文档 | https://docker-docs.isharkfly.com            |
| CWIKI.US 空间              | https://www.cwiki.us/display/DockerZH/Docker |
| Docker 官方文档              | https://docs.docker.com/                     |
| chinese_docker           | https://github.com/widuu/chinese_docker      |
| daocloud.io              | https://guide.daocloud.io/#all-updates       |
| Docker — 从入门到实践          | https://yeasy.gitbook.io/docker_practice     |

## 如何运行文档
本文档使用 [VitePress](https://vitepress.dev/) 构建，并通过 Jenkins 部署到 Cloudflare Workers（配置见 `Jenkinsfile` 和 `wrangler.jsonc`）。
项目结构与 Angular-iSharkFly-Com 一致：

| 目录 / 文件 | 说明 |
|---|---|
| `src/` | 英文原文，由 `scripts/import-docker-docs.mjs` 从 [docker/docs](https://github.com/docker/docs) 导入，不要手工修改 |
| `i18n/zh/` | 中文译文（与 `src/` 同路径），以及只有中文的页面（如 `in-action/` 实践文章、`contact.md`） |
| `scripts/nav.json` | 导入时生成的导航和侧边栏数据 |
| `site/` | 构建前生成的中英文站点（中文在根目录，英文在 `/en/`），不提交到仓库 |

### 安装文档工具链
文档工具链单独安装在 `.vitepress/node_modules` 中：

```bash
npm install --prefix .vitepress --no-save --no-package-lock vitepress@1.6.3 vue@3.5.13 wrangler@4.164.0
```

### 从 docker/docs 更新英文原文
导入脚本还需要 `yaml`：

```bash
npm install --prefix .vitepress --no-save --no-package-lock yaml@2.8.1
git clone --depth 1 https://github.com/docker/docs.git ../docker-docs
node scripts/import-docker-docs.mjs ../docker-docs
```

导入时使用的上游提交记录在 `scripts/nav.json` 的 `upstream` 字段中。

### 本地预览
```bash
node scripts/generate.mjs
node scripts/sync-zh.mjs
node .vitepress/node_modules/vitepress/bin/vitepress.js dev .
```

### 构建
```bash
node scripts/generate.mjs
node scripts/sync-zh.mjs
node --max-old-space-size=16384 .vitepress/node_modules/vitepress/bin/vitepress.js build .
```

构建结果输出到 `.vitepress/dist`。

在 Windows 上请从大写盘符路径（如 `D:\...`）运行构建，小写盘符（`d:\...`）会导致 VitePress 渲染页面时报错。
