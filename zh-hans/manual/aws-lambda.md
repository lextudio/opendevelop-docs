# AWS Lambda

AWS Lambda 插件显示 AWS 命令行工具（`aws`）的状态，列出你的 Lambda 函数及其日志，并把项目部署到 Lambda。它只是 `aws` 和 `dotnet lambda` 的前端：两者都不包含，也从不索要或保存密码、密钥和令牌。

> **新增，预览版。**此插件包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 版本中，适用于 OpenDevelop 6.0.0 及更高版本。请按照[扩展插件](extra-addins.md)中的说明，从**插件管理器**安装。

## 先要准备什么 {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)，并且已登录（例如用 `aws sso login`）且设置了默认区域。插件在 `PATH` 和常见安装目录里查找 `aws`。
- 部署还需要 **Amazon.Lambda.Tools** 全局工具（`dotnet tool install -g Amazon.Lambda.Tools`）、一个供函数使用的现有 IAM 角色，并且你打开的项目位于受信任的文件夹。Lambda 是收费服务，即使用量仍在免费额度内也是如此。

## 告诉 OpenDevelop aws 在哪里 {#tell-opendevelop-where-aws-is}

如果 `aws` 装在插件不查找的位置，请在**工具 > 选项 > 工具 > AWS Lambda** 里指定。该页面会显示自动查找的结果。你指定了文件后就只用它：如果它不存在，窗口会如实提示。

## 查看你的函数 {#look-at-your-functions}

1. 选择**工具 > AWS Lambda...**。窗口显示 `aws` 版本、账号、区域以及你登录的身份。
2. 如果没有身份，选择 **Sign In (SSO)...**。它会在**终端**面板里运行 `aws sso login`。
3. 列表显示该区域的 Lambda 函数。选中一个可以看到它的运行时、状态、内存和 ARN；用 **Logs** 把最近一小时的日志打印到**输出**窗口，或用 **Copy ARN** 复制 ARN。

当 `aws` 报错时，例如缺少权限，窗口会在底部显示它的消息。

## 部署项目 {#deploy-a-project}

在**项目**面板里选中一个项目，然后选择**工具 > Deploy to Lambda...**。插件会询问函数名称、区域和 IAM 角色的**名称**（不是 ARN），显示完整的 `dotnet lambda deploy-function` 命令和它将使用的账号，经你确认后在**终端**面板里运行。插件不会创建角色，也看不到执行结果：之后请选择**刷新**。

## 测试过什么 {#what-was-tried}

窗口、函数列表、日志和错误提示行在 macOS 上的 OpenDevelop 6.0 里试过，使用的是一个返回固定答案的 `aws` 替身。真实的 `aws` 和 `dotnet lambda` 的输出**没有**核对过：这台机器上没有安装它们，所以解析是依照 AWS 的文档编写的。**Deploy to Lambda...** 没有对 AWS 实际运行过。Windows 和 Linux 没有试过。
