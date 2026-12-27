# 隐私

本页针对由 LeXtudio Inc. 运营的网站 [opendevelop.net](https://opendevelop.net)，不涉及你安装的 OpenDevelop 程序。最后修改日期：2026 年 12 月 26 日。

## 只有你接受后才启用 Google Analytics {#google-analytics-only-if-you-accept}

我们希望知道哪些页面有人阅读，以便改进它们。本站为此通过 Google Tag Manager 使用 Google Analytics，但只在你选择**接受**之后。在此之前，以及如果你选择**拒绝**，你的浏览器不会因本站而联系 Google，本站也不设置任何 Cookie。

如果你接受：

- Google 会收到你打开的页面、滚动的深度、点击的链接和下载，以及你的浏览器和设备类型、大致位置和 IP 地址。
- 你的浏览器会保存 `_ga` 和 `_ga_4NTTFFSEWG` 两个 Cookie，最长保存两年。它们用来把同一浏览器的多次访问关联起来。
- Google 可以在美国和其他国家处理这些数据。参见 [Google 如何使用这些数据（英文）](https://policies.google.com/technologies/partner-sites)。

我们看到的是统计数据，而不是你的姓名。

## 更改你的选择 {#change-your-choice}

你可以随时更改选择：<CookieSettings />。如果你在接受之后选择**拒绝**，本站会停止 Google Analytics 并删除其 Cookie。

你的浏览器把这个选择记在本地存储里，不会发送给我们。如果你在浏览器里删除本站数据，本站会再次询问。

## Cloudflare {#cloudflare}

本站由 Cloudflare 分发。和所有 Web 服务器一样，它会收到你的 IP 地址和你请求的页面地址。参见 [Cloudflare 的隐私政策（英文）](https://www.cloudflare.com/privacypolicy/)。

## 网页版 OpenDevelop {#opendevelop-in-the-browser}

网页版在你的浏览器里运行，地址是 [ide.opendevelop.net](https://ide.opendevelop.net/)。IDE 在你的浏览器里工作，不会把你的代码发给我们。只有当你通过 Git 使用 GitHub 时，克隆和推送的内容才会经过我们的服务器。这一节只针对这个地址。如果你使用的是[别人服务器上](manual/web-server.md)的网页版，请向其运营者了解。

- 你的文件、设置和还原的包都留在这个浏览器里，存放在它为该地址保留的存储空间中。如果你打开电脑上的文件夹，OpenDevelop 会在浏览器征得你同意后，读取和修改其中的文件。
- 文档有未保存的修改时，浏览器会在同一存储空间里保留一份文字副本，以及打开的解决方案和文件的名称、光标的位置。保存或关闭文档后，副本就会删除。崩溃后无法恢复的文字会一直保留，直到你删除它。
- 网页由 Cloudflare 分发，和本站一样。
- 克隆、拉取或推送时，你的浏览器把 Git 的请求发给 ide.opendevelop.net，那里有一个在 Cloudflare 上运行的小程序，把请求转发给 GitHub。这是因为 GitHub 不直接响应其他网站的网页。仓库的名称、内容和你的登录信息都会经过这个程序，程序本身没有保存或记录它们的代码。不过，它运行在 Cloudflare 上，Cloudflare 可能保留请求的日志，其中有你的 IP 地址和仓库的名称，参见 [Cloudflare 的隐私政策（英文）](https://www.cloudflare.com/privacypolicy/)。你可以阅读[它的代码](https://github.com/lextudio/opendevelop-web/blob/master/server.js)。
- 登录在 GitHub 自己的网页上进行，使用名为 **OpenDevelop Web** 的 GitHub App，所以我们不会得到你的密码。GitHub 会给网页一个最长八小时有效的密钥。它只在网页的内存里，关闭或重新加载网页后就没有了。你随时可以在 GitHub 的设置里撤销授权。参见 [GitHub 的隐私声明（英文）](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement)。
- 登录后，你的浏览器会直接从 GitHub 获取你的名字、头像和仓库列表。
- 不使用 Git 时不需要登录，也不会发生上面这些事。
- 还原或搜索包时，你的浏览器会访问 nuget.org，以及你添加的其他包源。它们会收到你的 IP 地址和包的名称。关于 nuget.org，参见 [Microsoft 隐私声明](https://go.microsoft.com/fwlink/?LinkId=521839)。
- 你运行的程序可能会自行访问其他服务器。
- 网页版没有使用 Google Analytics。如果你在 opendevelop.net 上接受了它，你的浏览器也会把那两个 Cookie 发送给 ide.opendevelop.net，但我们在那里不使用它们。

要删除全部内容，请在浏览器里删除 ide.opendevelop.net 的数据。你电脑文件夹里的文件会保留。

## 问题反馈 {#questions}

请在 [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) 提交 issue。issue 是公开的，所以不要在里面写个人数据。
