# Add DevFlow to your application

This page adds the agent to an [OpenAvalon](../ui-framework/openavalon.md) program and calls it. The program is the TipCalculator sample of
[Migrating a program](../ui-framework/migrating.md). The steps for other UI frameworks differ in the package and in one line of code; see the end of this page.

## Add the package {#add-the-package}

In the folder of the project:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

For this page the command added version 0.4.1.

## Start the agent {#start-the-agent}

Register the agent when the application starts. In `App.xaml.cs`:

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

`AgentOptions` lives in the namespace `Microsoft.Maui.DevFlow.Agent.Core`, which the agent package takes from the upstream
DevFlow project. Without options the agent listens on port 9223, the default in the source of the agent. Keep the registration in debug-only code if you do not want
the server in a release build.

## Run it and ask {#run-it-and-ask}

Build and run the program, then in another shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

The answer is a JSON document that names the framework, the version, the port and the capabilities. For this program it
said `"framework": "wpf"`, `"port": 9500` and `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

The tree lists the windows and, below them, the controls with an `id`, a `type`, the text and the bounds. For the sample it
showed `MainWindow` with its `TextBlock`, `TextBox` and `Button` controls. Use the `id` of a control in later requests.

## Offer your own actions {#offer-your-own-actions}

An **action** is a static method that you mark with `[DevFlowAction]`. The agent finds it and lists it. Put it in a class with
`[DevFlowUIThread]` so that the call runs on the UI thread:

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

`GET /api/v1/invoke/actions` lists the actions, with the type and whether each parameter is required. `POST
/api/v1/invoke/actions/tip.rename` with the body `{"args":["New title"]}` calls one. Every call of an action needs a
lease first; see [The HTTP API](http-api.md#lease).

## Take a picture {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

The answer is a PNG of the main window with its title bar.

## Other UI frameworks {#other-ui-frameworks}

A Windows Forms program with OpenAvalon uses the package `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. The agent starts with the application context, in the `Main` method of `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

The README of each package has the call for its framework; the packages for Uno, MewUI and Jalium have a similar one.

I tried this page with version 0.4.1 on macOS with Apple silicon and .NET 11: every step with the WPF program, and the status, the tree and the picture with the Notes sample for Windows
Forms. I did not try Windows, Linux and the other frameworks.
