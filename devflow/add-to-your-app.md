# Add DevFlow to your application

This page adds the agent to a LibreWPF program and calls it. The program is the TipCalculator sample of
[Migrating a program](../ui-framework/migrating.md), with `LibreWPF.Sdk/0.1.0-preview.69` in the first line of its project file. The steps for other UI
frameworks differ in the package and in one line of code; see the end of this page.

## Add the package

In the folder of the project:

```bash
dotnet add package LeXtudio.DevFlow.Agent.LibreWpf
```

For this page the command added version 0.3.1.

## Start the agent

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

## Run it and ask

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

## Offer your own actions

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
/api/v1/invoke/actions/tip.rename` with the body `{"args":["New title"]}` calls one. A call that changes something needs a
lease first; see [The HTTP API](http-api.md#lease).

## Other UI frameworks

The package READMEs of the agents give the registration call for each framework: `AddWpfDevFlowAgent` for WPF and LibreWPF,
and a similar call for Windows Forms, Uno, MewUI and Jalium. Only LibreWPF was run for this page.

## What did not work

`GET /api/v1/ui/screenshot` did not give a picture from this program on macOS with version 0.3.1. The agent answered with a
`DllNotFoundException` for `wpfgfx_cor3.dll`. This is a limit of that version: it draws the picture with a Windows-only
library. Window capture for macOS was added to the source after 0.3.1, and the newest version on nuget.org was still 0.3.1 when
this page was written. Requests for the status, the tree and the actions did work. Screenshots of OpenDevelop's own windows do
work; see [Automate OpenDevelop](opendevelop.md).
