# 在你的應用程式中加入 DevFlow

本頁把代理程式加到一個 [OpenAvalon](../ui-framework/openavalon.md) 程式中並呼叫它。該程式是[移轉程式](../ui-framework/migrating.md)中的 TipCalculator 範例。其他 UI 架構的步驟在套件和一行程式碼上有所不同；請見本頁末尾。

## 加入套件 {#add-the-package}

在專案資料夾中：

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

撰寫本頁時，該命令加入的是 0.4.1 版。

## 啟動代理程式 {#start-the-agent}

在應用程式啟動時註冊代理程式。在 `App.xaml.cs` 中：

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

`AgentOptions` 位於 `Microsoft.Maui.DevFlow.Agent.Core` 命名空間，代理程式套件從上游的 DevFlow 專案取用它。沒有指定選項時，代理程式在連接埠 9223 監聽，這是代理程式原始碼中的預設值。如果不希望發行版本中包含伺服器，請把註冊放在僅限偵錯的程式碼中。

## 執行並查詢 {#run-it-and-ask}

建置並執行程式，然後在另一個 Shell 中：

```bash
curl http://localhost:9500/api/v1/agent/status
```

回應是一份 JSON 文件，列出架構、版本、連接埠和功能。這個程式回應 `"framework": "wpf"`、`"port": 9500` 和 `"running": true`。

```bash
curl http://localhost:9500/api/v1/ui/tree
```

樹狀結構列出各視窗，以及其下帶有 `id`、`type`、文字和邊界的控制項。以這個範例來說，顯示了 `MainWindow` 及其 `TextBlock`、`TextBox` 和 `Button` 控制項。後續要求中使用控制項的 `id`。

## 提供你自己的動作 {#offer-your-own-actions}

**動作**是以 `[DevFlowAction]` 標記的靜態方法。代理程式會找到它並列出。把它放在標有 `[DevFlowUIThread]` 的類別中，呼叫就會在 UI 執行緒上執行：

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

`GET /api/v1/invoke/actions` 列出動作，包含型別以及各參數是否必填。以內容 `{"args":["New title"]}` 傳送 `POST /api/v1/invoke/actions/tip.rename` 即可呼叫其中一個。呼叫任何動作都需要先取得租約；請見 [HTTP API](http-api.md#lease)。

## 擷取圖片 {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

回應是主視窗的 PNG 圖片，包括標題列。

## 其他 UI 架構 {#other-ui-frameworks}

使用 OpenAvalon 的 Windows Forms 程式用 `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` 套件。代理程式隨應用程式內容（application context）啟動，寫在 `Program.cs` 的 `Main` 方法中：

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

各套件的 README 列有相應架構的呼叫；Uno、MewUI 和 Jalium 的套件用類似的呼叫。

我在搭載 Apple 晶片的 macOS 上用 0.4.1 版和 .NET 11 試過本頁：WPF 程式試了每一步，Windows Forms 的 Notes 範例試了狀態、樹狀結構和圖片。沒有試過 Windows、Linux 和其他架構。
