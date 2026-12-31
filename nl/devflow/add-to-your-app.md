# DevFlow aan uw toepassing toevoegen

Deze pagina voegt de agent toe aan een [OpenAvalon](../ui-framework/openavalon.md)-programma en roept hem aan. Het programma is het voorbeeld TipCalculator uit [Een programma migreren](../ui-framework/migrating.md). Voor andere UI-frameworks verschillen de stappen in het pakket en in één regel code; zie het einde van deze pagina.

## Het pakket toevoegen {#add-the-package}

In de map van het project:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Voor deze pagina voegde de opdracht versie 0.4.1 toe.

## De agent starten {#start-the-agent}

Registreer de agent wanneer de toepassing start. In `App.xaml.cs`:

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

`AgentOptions` staat in de naamruimte `Microsoft.Maui.DevFlow.Agent.Core`, die het agentpakket overneemt van het upstream-project DevFlow. Zonder opties luistert de agent op poort 9223, de standaardwaarde in de broncode van de agent. Houd de registratie in code die alleen voor foutopsporing is als u de server niet in een release-build wilt.

## Uitvoeren en vragen {#run-it-and-ask}

Bouw het programma en voer het uit, en daarna in een andere shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Het antwoord is een JSON-document dat het framework, de versie, de poort en de mogelijkheden noemt. Voor dit programma stond er `"framework": "wpf"`, `"port": 9500` en `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

De boom bevat de vensters en daaronder de besturingselementen met een `id`, een `type`, de tekst en de grenzen. Voor het voorbeeld toonde de boom `MainWindow` met de besturingselementen `TextBlock`, `TextBox` en `Button`. Gebruik de `id` van een besturingselement in latere aanvragen.

## Eigen acties aanbieden {#offer-your-own-actions}

Een **actie** is een statische methode die u markeert met `[DevFlowAction]`. De agent vindt de methode en zet haar in de lijst. Plaats haar in een klasse met `[DevFlowUIThread]`, zodat de aanroep op de UI-thread wordt uitgevoerd:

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

`GET /api/v1/invoke/actions` geeft een lijst van de acties, met het type en of elke parameter verplicht is. `POST /api/v1/invoke/actions/tip.rename` met de body `{"args":["New title"]}` roept er een aan. Voor elke aanroep van een actie is eerst een lease nodig; zie [De HTTP-API](http-api.md#lease).

## Een afbeelding maken {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Het antwoord is een PNG van het hoofdvenster met de titelbalk.

## Andere UI-frameworks {#other-ui-frameworks}

Een Windows Forms-programma met OpenAvalon gebruikt het pakket `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. De agent start met de toepassingscontext, in de methode `Main` van `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

De README van elk pakket bevat de aanroep voor het bijbehorende framework; de pakketten voor Uno, MewUI en Jalium hebben een vergelijkbare.

Ik heb deze pagina uitgeprobeerd met versie 0.4.1 op macOS met Apple silicon en .NET 11: elke stap met het WPF-programma, en de status, de boom en de afbeelding met het voorbeeld Notes voor Windows Forms. Windows, Linux en de andere frameworks heb ik niet uitgeprobeerd.
