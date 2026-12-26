# 把 DevFlow 添加到你的应用程序

本页把代理添加到一个 [OpenAvalon](../ui-framework/openavalon.md) 程序并调用它。所用程序是[迁移程序](../ui-framework/migrating.md)里的 TipCalculator 示例。其他 UI 框架的步骤在包和一行代码上有所不同，见本页末尾。

## 添加包 {#add-the-package}

在项目文件夹里：

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

撰写本页时，该命令添加的是 0.4.1 版。

## 启动代理 {#start-the-agent}

在应用程序启动时注册代理。在 `App.xaml.cs` 里：

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Wpf;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        this.AddWpfDevFlowAgent(new AgentOptions { Port = 9500 });
    }
}
```

`AgentOptions` 位于命名空间 `Microsoft.Maui.DevFlow.Agent.Core`，代理包从上游 DevFlow 项目引入它。不传选项时代理监听端口 9223，这是代理源代码里的默认值。如果不希望发布版本里带有该服务器，请把注册代码只放在调试代码中。

## 运行并发出请求 {#run-it-and-ask}

生成并运行程序，然后在另一个 shell 里：

```bash
curl http://localhost:9500/api/v1/agent/status
```

返回的是一个 JSON 文档，写明框架、版本、端口和能力。对这个程序，它返回了 `"framework": "wpf"`、`"port": 9500` 和 `"running": true`。

```bash
curl http://localhost:9500/api/v1/ui/tree
```

树里列出各个窗口及其下的控件，带有 `id`、`type`、文本和边界。对示例程序，它显示了 `MainWindow` 及其 `TextBlock`、`TextBox` 和 `Button` 控件。后续请求使用控件的 `id`。

## 提供你自己的动作 {#offer-your-own-actions}

**动作**是一个用 `[DevFlowAction]` 标记的静态方法。代理会找到它并列出来。把它放在带 `[DevFlowUIThread]` 的类里，调用就会在 UI 线程上执行：

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Core;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

[DevFlowUIThread]
public static class TipActions
{
    [DevFlowAction("tip.title", Description = "Returns the title of the main window")]
    public static string Title() => Application.Current.MainWindow.Title;

    [DevFlowAction("tip.rename", Description = "Sets the title of the main window")]
    public static string Rename(string title)
    {
        Application.Current.MainWindow.Title = title;
        return Application.Current.MainWindow.Title;
    }
}
```

`GET /api/v1/invoke/actions` 列出动作，以及每个参数的类型和是否必填。向 `/api/v1/invoke/actions/tip.rename` 发送 `POST`，请求体为 `{"args":["New title"]}`，即可调用一个。调用任何动作都需要先取得租约；参见 [HTTP API](http-api.md#lease)。

## 截取图片 {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

返回的是主窗口的 PNG 图片，包括标题栏。

## 其他 UI 框架 {#other-ui-frameworks}

使用 OpenAvalon 的 Windows 窗体程序用 `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` 包。代理随应用程序上下文启动，写在 `Program.cs` 的 `Main` 方法里：

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

各个包的 README 给出相应框架的调用；Uno、MewUI 和 Jalium 的包用类似的调用。

我在搭载 Apple 芯片的 macOS 上用 0.4.1 版和 .NET 11 试过本页：WPF 程序试了每一步，Windows 窗体的 Notes 示例试了状态、控件树和图片。没有试过 Windows、Linux 和其他框架。
