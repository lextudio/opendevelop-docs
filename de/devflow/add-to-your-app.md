# DevFlow zu Ihrer Anwendung hinzufügen

Auf dieser Seite wird der Agent in ein [OpenAvalon](../ui-framework/openavalon.md)-Programm eingebaut und aufgerufen. Das Programm ist das Beispiel TipCalculator aus [Ein Programm migrieren](../ui-framework/migrating.md). Bei anderen UI-Frameworks unterscheiden sich die Schritte im Paket und in einer Codezeile; siehe das Ende dieser Seite.

## Das Paket hinzufügen {#add-the-package}

Im Ordner des Projekts:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Für diese Seite hat der Befehl die Version 0.4.1 hinzugefügt.

## Den Agent starten {#start-the-agent}

Registrieren Sie den Agent beim Start der Anwendung. In `App.xaml.cs`:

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

`AgentOptions` befindet sich im Namespace `Microsoft.Maui.DevFlow.Agent.Core`, den das Agent-Paket aus dem Upstream-Projekt DevFlow übernimmt. Ohne Optionen lauscht der Agent auf Port 9223, dem Standardwert im Quellcode des Agents. Behalten Sie die Registrierung in Code, der nur in Debugbuilds enthalten ist, wenn Sie den Server nicht in einem Releasebuild haben wollen.

## Ausführen und abfragen {#run-it-and-ask}

Erstellen Sie das Programm und führen Sie es aus, dann in einer anderen Shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Die Antwort ist ein JSON-Dokument, das das Framework, die Version, den Port und die Fähigkeiten nennt. Für dieses Programm lautete es `"framework": "wpf"`, `"port": 9500` und `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Der Baum listet die Fenster und darunter die Steuerelemente mit einer `id`, einem `type`, dem Text und den Abmessungen. Beim Beispiel zeigte er `MainWindow` mit den Steuerelementen `TextBlock`, `TextBox` und `Button`. Verwenden Sie die `id` eines Steuerelements in späteren Anfragen.

## Eigene Aktionen anbieten {#offer-your-own-actions}

Eine **Aktion** ist eine statische Methode, die Sie mit `[DevFlowAction]` markieren. Der Agent findet sie und listet sie auf. Legen Sie sie in eine Klasse mit `[DevFlowUIThread]`, damit der Aufruf im UI-Thread ausgeführt wird:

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

`GET /api/v1/invoke/actions` listet die Aktionen auf, mit dem Typ und der Angabe, ob jeder Parameter erforderlich ist. `POST /api/v1/invoke/actions/tip.rename` mit dem Body `{"args":["New title"]}` ruft eine auf. Jeder Aufruf einer Aktion braucht vorher einen Lease; siehe [Die HTTP-API](http-api.md#lease).

## Ein Bild aufnehmen {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Die Antwort ist ein PNG des Hauptfensters mit seiner Titelleiste.

## Andere UI-Frameworks {#other-ui-frameworks}

Ein Windows Forms-Programm mit OpenAvalon verwendet das Paket `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Der Agent startet mit dem Anwendungskontext, in der Methode `Main` von `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Die README jedes Pakets enthält den Aufruf für sein Framework; die Pakete für Uno, MewUI und Jalium haben einen ähnlichen.

Ich habe diese Seite mit Version 0.4.1 unter macOS mit Apple Silicon und .NET 11 ausprobiert: jeden Schritt mit dem WPF-Programm und den Status, den Baum und das Bild mit dem Beispiel Notes für Windows Forms. Windows, Linux und die anderen Frameworks habe ich nicht ausprobiert.
