---
description: 用自己的地址提供网页版 OpenDevelop。介绍怎样部署到 Cloudflare、其他服务器必须发送什么，以及如何更新。
---

# 把网页版放到自己的服务器上

我们发布新版本时，[ide.opendevelop.net](web.md) 会随之更换。如果想自己决定何时更换，可以用自己的地址提供网页版。它是一个由现成文件组成的文件夹，放在 [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web) 仓库里。IDE 在访问者的浏览器里运行，服务器不需要 .NET，也不需要数据库。只有 [Git](web.md#git) 需要服务器上的一个小程序，它已经为 Cloudflare 准备好了。

## 先选好地址 {#choose-the-address-first}

- 使用单独的主机名，例如 `ide.example.com`，文件放在它的根目录。用户运行的程序和 IDE 使用同一个地址，所以不要在这个地址上放其他网站。
- 在别人开始使用之前确定最终的名称。浏览器按地址保存用户的项目和设置，它们不会转移到另一个地址。
- 需要 HTTPS，并使用浏览器信任的证书。只有在自己电脑上用 `http://localhost` 试用时可以不用。

## 部署到 Cloudflare {#deploy-to-cloudflare}

1. 复刻（fork）这个仓库。
2. 在 `wrangler.jsonc` 中，把 `routes` 改为你的地址；也可以删除它，使用 Cloudflare 提供的地址。
3. 在 Cloudflare 的控制台中，用你的仓库创建一个 Worker：名称为 `opendevelop-web`，不填生成命令，部署命令为 `npx wrangler deploy`。

以后每次推送都会部署 `site` 文件夹。也可以在装有 Node.js 22 或更高版本的电脑上部署：

```bash
npm install
npx wrangler login
npm run deploy
```

请关闭会在传输途中修改文件的功能，例如 Rocket Loader 和 Email Address Obfuscation。

### Git 和登录 GitHub {#github-app}

仓库里的 `server.js` 负责把 Git 的请求转发给 GitHub，并响应以 `/open/` 开头的地址。`wrangler.jsonc` 里的 `GITHUB_APP_ID` 和 `GITHUB_APP_NAME` 是 ide.opendevelop.net 的应用，不能用于你的地址。请选择一种做法：

- **不使用登录：**删除这两个值。这样，能打开你网站的人都可以通过它克隆公开的仓库，但不能使用私有的仓库和 `git push`。
- **使用自己的应用：**每个人都必须登录，可以使用私有的仓库和 `git push`。
  1. [注册一个 GitHub App](https://github.com/settings/apps/new)，回调地址为 `https://<你的地址>/github/signed-in`，仓库权限为 **Contents: Read and write**。允许任何账号安装，保持用户令牌会过期的设置，并关闭 webhook。
  2. 把它的 client ID 填入 `GITHUB_APP_ID`，把它公开地址的最后一段填入 `GITHUB_APP_NAME`。
  3. 为这个应用创建一个 client secret，在 Cloudflare 的控制台里把它添加为 Worker 的机密 `GITHUB_APP_SECRET`。不要把它写进仓库的任何文件。

## 使用其他服务器 {#use-another-server}

任何静态文件服务器都可以，只要它发送 `site` 文件夹时带上以下标头。这些标头写在 `_headers` 文件里，Cloudflare 会读取它，而大多数其他服务器不会，所以请把它们写入服务器的配置。在这样的服务器上，`/open/` 和 Git 不能使用，除非你自己设法运行 `server.js`。

| 对象 | 标头 | 原因 |
|---|---|---|
| 所有文件 | `Cross-Origin-Opener-Policy: same-origin` | 网页与它的工作线程共享内存 |
| 所有文件 | `Cross-Origin-Embedder-Policy: require-corp` | 同上 |
| `.wasm` 文件 | `Content-Type: application/wasm` | 浏览器可以边下载边编译 |
| `v-...` 文件夹里的 `parts` | `Content-Encoding: zstd` | 这些文件已经压缩过，服务器不能再压缩一次 |
| `index.html` | `Cache-Control: no-cache` | 浏览器每次都会检查有没有新版本 |
| `v-...` 文件夹 | `Cache-Control: public, max-age=31536000, immutable` | 其中的文件不会改变，新版本会使用新文件夹 |

文件不存在时，必须返回 404，并且不带最后一个标头，否则浏览器会一直记住这个结果。

## 检查 {#check-it}

用 Chrome 或 Edge 打开你的地址。如果缺少两个 `Cross-Origin` 标头，网页会在开始大量下载之前告诉你。然后打开示例 `Menu`，按 Ctrl+F5，步骤见[试试示例](web.md#try-a-sample)。这样也能检查 .NET SDK，浏览器到这时才会下载它。

## 更新 {#update}

把原仓库的新提交合并到你的复刻中。使用其他服务器时，先复制新的 `v-...` 文件夹，最后复制 `index.html`，这样不会有人打开网页却找不到文件。旧文件夹请保留一段时间，供仍然打开的标签页使用。

## 由你负责的事项 {#what-you-are-responsible-for}

服务器由你运营，日志和隐私说明也由你负责。使用 Git 时，用户的代码和登录信息会经过它。本站的[隐私页面](../privacy.md#opendevelop-in-the-browser)只针对 ide.opendevelop.net。还原包时，用户的浏览器还会访问 nuget.org 或用户添加的包源。

网站全部内容的许可证在 `licenses` 文件夹里，请保留这个文件夹。

本页根据仓库的 README 和文件写成，我自己没有部署过。
