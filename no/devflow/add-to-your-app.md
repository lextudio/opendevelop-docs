# Legg til DevFlow i programmet ditt

Denne siden legger agenten til i et [OpenAvalon](../ui-framework/openavalon.md)-program og kaller den. Programmet er TipCalculator-eksemplet fra [Flytte et program](../ui-framework/migrating.md). Trinnene for andre UI-rammeverk skiller seg i pakken og i én linje med kode; se slutten av denne siden.

## Legg til pakken {#add-the-package}

I mappen til prosjektet:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

For denne siden la kommandoen til versjon 0.4.1.

## Start agenten {#start-the-agent}

Registrer agenten når programmet starter. I `App.xaml.cs`:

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

`AgentOptions` ligger i navneområdet `Microsoft.Maui.DevFlow.Agent.Core`, som agentpakken henter fra DevFlow-prosjektet oppstrøms. Uten alternativer lytter agenten på port 9223, standardverdien i kildekoden til agenten. Behold registreringen i kode som bare brukes ved feilsøking hvis du ikke vil ha serveren i en utgivelsesversjon.

## Kjør det og spør {#run-it-and-ask}

Bygg og kjør programmet, og deretter i et annet skall:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Svaret er et JSON-dokument som oppgir rammeverket, versjonen, porten og funksjonene. For dette programmet sto det `"framework": "wpf"`, `"port": 9500` og `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Treet viser vinduene og under dem kontrollene med en `id`, en `type`, teksten og avgrensningene. For eksemplet viste det `MainWindow` med kontrollene `TextBlock`, `TextBox` og `Button`. Bruk `id`-en til en kontroll i senere forespørsler.

## Tilby dine egne handlinger {#offer-your-own-actions}

En **handling** er en statisk metode som du merker med `[DevFlowAction]`. Agenten finner den og viser den i listen. Legg den i en klasse med `[DevFlowUIThread]`, slik at kallet kjører på UI-tråden:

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

`GET /api/v1/invoke/actions` viser handlingene, med typen og om hver parameter er påkrevd. `POST /api/v1/invoke/actions/tip.rename` med innholdet `{"args":["New title"]}` kaller en av dem. Hvert kall av en handling krever først en leie; se [HTTP-API-et](http-api.md#lease).

## Ta et bilde {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Svaret er en PNG av hovedvinduet med tittellinjen.

## Andre UI-rammeverk {#other-ui-frameworks}

Et Windows Forms-program med OpenAvalon bruker pakken `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Agenten starter med programkonteksten, i `Main`-metoden i `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

README-filen til hver pakke viser kallet for rammeverket sitt; pakkene for Uno, MewUI og Jalium har et lignende kall.

Jeg prøvde denne siden med versjon 0.4.1 på macOS med Apple silicon og .NET 11: alle trinnene med WPF-programmet, og statusen, treet og bildet med Notes-eksemplet for Windows Forms. Jeg prøvde ikke Windows, Linux eller de andre rammeverkene.
