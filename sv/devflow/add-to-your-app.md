# Lägg till DevFlow i ditt program

Den här sidan lägger till agenten i ett [OpenAvalon](../ui-framework/openavalon.md)-program och anropar den. Programmet är exemplet TipCalculator från [Migrera ett program](../ui-framework/migrating.md). Stegen för andra UI-ramverk skiljer sig i paketet och i en rad kod; se slutet av den här sidan.

## Lägg till paketet {#add-the-package}

I projektets mapp:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

För den här sidan lade kommandot till version 0.4.1.

## Starta agenten {#start-the-agent}

Registrera agenten när programmet startar. I `App.xaml.cs`:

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

`AgentOptions` finns i namnrymden `Microsoft.Maui.DevFlow.Agent.Core`, som agentpaketet hämtar från DevFlow-projektet uppströms. Utan inställningar lyssnar agenten på port 9223, standardvärdet i agentens källkod. Håll registreringen i kod som bara ingår i felsökningsbyggen om du inte vill ha servern i ett utgivningsbygge.

## Kör och fråga {#run-it-and-ask}

Bygg och kör programmet, och sedan i ett annat skal:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Svaret är ett JSON-dokument som anger ramverket, versionen, porten och förmågorna. För det här programmet stod det `"framework": "wpf"`, `"port": 9500` och `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Trädet listar fönstren och, under dem, kontrollerna med ett `id`, en `type`, texten och gränserna. För exemplet visade det `MainWindow` med dess kontroller `TextBlock`, `TextBox` och `Button`. Använd en kontrolls `id` i senare förfrågningar.

## Erbjud egna åtgärder {#offer-your-own-actions}

En **åtgärd** är en statisk metod som du markerar med `[DevFlowAction]`. Agenten hittar den och listar den. Lägg den i en klass med `[DevFlowUIThread]` så att anropet körs på UI-tråden:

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

`GET /api/v1/invoke/actions` listar åtgärderna, med typen och om varje parameter är obligatorisk. `POST /api/v1/invoke/actions/tip.rename` med brödtexten `{"args":["New title"]}` anropar en. Varje anrop av en åtgärd kräver först ett lån (lease); se [HTTP-API:et](http-api.md#lease).

## Ta en bild {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Svaret är en PNG av huvudfönstret med dess namnlist.

## Andra UI-ramverk {#other-ui-frameworks}

Ett Windows Forms-program med OpenAvalon använder paketet `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Agenten startar med programkontexten, i metoden `Main` i `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Varje pakets README innehåller anropet för sitt ramverk; paketen för Uno, MewUI och Jalium har ett liknande.

Jag provade den här sidan med version 0.4.1 på macOS med Apple silicon och .NET 11: varje steg med WPF-programmet, samt status, trädet och bilden med exemplet Notes för Windows Forms. Jag har inte provat Windows, Linux och de andra ramverken.
