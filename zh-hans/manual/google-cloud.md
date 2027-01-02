# Google Cloud

Google Cloud 插件显示 Google Cloud 命令行工具（`gcloud`）的状态，列出你的 Cloud Run 服务及其日志，并把项目部署到 Cloud Run。它只是 `gcloud` 的前端：不包含 `gcloud`，也从不索要或保存密码和令牌。

> **新增，预览版。**此插件包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 版本中，适用于 OpenDevelop 6.0.0 及更高版本。请按照[扩展插件](extra-addins.md)中的说明，从**插件管理器**安装。

## 先要准备什么 {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install)。插件在 `PATH` 和常见安装目录里查找 `gcloud`。
- 一个已开启结算的 Google Cloud 项目，用来列出或部署服务。Cloud Run 是收费服务，即使用量仍在免费额度内也是如此。
- 部署还需要在该项目里启用 **Cloud Run Admin API**，并且你打开的项目位于受信任的文件夹。

## 告诉 OpenDevelop gcloud 在哪里 {#tell-opendevelop-where-gcloud-is}

如果 `gcloud` 装在插件不查找的位置，请在**工具 > 选项 > 工具 > Google Cloud** 里指定。该页面会显示自动查找的结果。输入框留空即使用该结果。你指定了文件后就只用它：如果它不存在，Google Cloud 窗口会如实提示，而不会改用另一个 `gcloud`。

## 查看你的服务 {#look-at-your-services}

在 OpenDevelop 6.0.2 及更早版本中，首次打开该窗口时可能显示过时的提示。OpenDevelop 6.0.3 修正了这个问题。

1. 选择**工具 > Google Cloud...**。窗口显示 `gcloud` 版本、账号、项目、区域，以及是否存在应用默认凭据（Application Default Credentials）。
2. 如果没有账号，选择 **Sign In (gcloud)...**。它会在**终端**面板里运行 `gcloud auth login`，然后按 `gcloud` 的提示在浏览器里登录。
3. 列表显示该项目的 Cloud Run 服务。选中一个可以看到它的 URL、就绪状态和最新修订版本；用 **Logs** 把最新的日志行打印到**输出**窗口，或用 **Copy URL** 复制地址。

当 `gcloud` 报错时，例如缺少权限或某个 API 未启用，窗口会在底部显示它的消息。

## 部署项目 {#deploy-a-project}

在**项目**面板里选中一个项目，然后选择**工具 > Deploy to Cloud Run...**。插件会询问服务名称和区域，显示完整的 `gcloud run deploy` 命令，经你确认后在**终端**面板里运行。`gcloud` 自己提出的问题（例如是否允许未经身份验证的请求）请在那里回答。插件看不到执行结果：之后请在 Google Cloud 窗口里选择**刷新**。

另外还有一个 **Cloud Run Web** 项目模板，是一个 ASP.NET Core 最小 API，监听 Cloud Run 提供的端口。

## 测试过什么 {#what-was-tried}

窗口、服务列表、日志和错误提示行在 macOS 上的 OpenDevelop 6.0 里试过，使用的是一个返回固定答案的 `gcloud` 替身。对 `gcloud` 596.0.0 真实输出的解析，用登录到某个项目的真实 `gcloud` 做过核对，并用相同的命令列出了一个真实的 Cloud Run 服务、读取了它的日志。**Deploy to Cloud Run...** 没有从 IDE 里对 Google Cloud 实际运行过。Windows 和 Linux 没有试过。
