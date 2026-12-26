# DevFlow

DevFlow 让程序或脚本可以查看正在运行的桌面应用程序并操作它：读取控件树、截图、点击、键入，以及调用应用程序专门为此提供的函数。OpenDevelop 用它来测试自己，它也可以用于你自己的应用程序。

## 工作原理 {#how-it-works}

包含 DevFlow **代理**（agent）的应用程序会在本机启动一个小型 Web 服务器，用 JSON 回应 HTTP 请求。任何能发送 HTTP 请求的东西都可以使用它：shell 脚本、测试或 AI 编程助手。服务器监听 `localhost`，并不打算让其他电脑访问。

各个组成部分是：

| 部分 | 作用 |
|---|---|
| 代理 | 你添加到应用程序里的 NuGet 包。它承载 Web 服务器，并了解你的 UI 框架。 |
| HTTP API | 代理响应的请求。参见 [HTTP API](http-api.md)。 |
| 自定义动作 | 你在自己代码里做了标记的函数，调用方可以按名称调用。 |
| 驱动程序 | 用于 HTTP API 的 .NET 客户端库。 |
| 命令行工具 | 封装该 API 的 `devflow` 命令。每个 UI 框架有自己的工具。 |
| 检查器和代理调度服务（broker） | 在浏览器里查看正在运行的应用程序，以及一个在本机查找代理的后台服务。 |

各页面会对每个请求说明是否为本文档实际运行过。命令行工具、检查器和 broker 完全没有试过。

## 代理 {#the-agents}

每个 UI 框架有一个代理包。源代码在 [ui-labs 仓库](https://github.com/lextudio/ui-labs)。

| 包 | 适用于 |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon（WPF） |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon（Windows 窗体） |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform 和 WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

它们响应的请求完全相同，所以能用于其中一个的脚本也能用于其他的。

## 接下来看什么 {#where-to-go-next}

- [把 DevFlow 添加到你的应用程序](add-to-your-app.md)：包、三行代码和第一个请求。
- [HTTP API](http-api.md)：所有请求，以及调用方在做任何改动之前需要的租约。
- [自动化操作 OpenDevelop](opendevelop.md)：为脚本启动 IDE 并使用它提供的动作。
