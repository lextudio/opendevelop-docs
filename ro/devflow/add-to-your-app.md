# Adăugați DevFlow la aplicația dumneavoastră

Această pagină adaugă agentul la un program [OpenAvalon](../ui-framework/openavalon.md) și îl apelează. Programul este exemplul TipCalculator din [Migrarea unui program](../ui-framework/migrating.md). Pașii pentru alte framework-uri de UI diferă prin pachet și printr-o linie de cod; consultați sfârșitul acestei pagini.

## Adăugați pachetul {#add-the-package}

În folderul proiectului:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Pentru această pagină, comanda a adăugat versiunea 0.4.1.

## Porniți agentul {#start-the-agent}

Înregistrați agentul la pornirea aplicației. În `App.xaml.cs`:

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

`AgentOptions` se află în spațiul de nume `Microsoft.Maui.DevFlow.Agent.Core`, pe care pachetul agentului îl preia din proiectul DevFlow original. Fără opțiuni, agentul ascultă pe portul 9223, valoarea implicită din codul sursă al agentului. Păstrați înregistrarea în cod numai pentru depanare dacă nu doriți serverul într-o compilare de lansare.

## Rulați-l și întrebați {#run-it-and-ask}

Compilați și rulați programul, apoi, într-un alt shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Răspunsul este un document JSON care numește framework-ul, versiunea, portul și capabilitățile. Pentru acest program a spus `"framework": "wpf"`, `"port": 9500` și `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Arborele listează ferestrele și, sub ele, controalele cu un `id`, un `type`, textul și limitele. Pentru exemplu a arătat `MainWindow` cu controalele sale `TextBlock`, `TextBox` și `Button`. Folosiți `id`-ul unui control în cererile următoare.

## Oferiți propriile acțiuni {#offer-your-own-actions}

O **acțiune** este o metodă statică pe care o marcați cu `[DevFlowAction]`. Agentul o găsește și o listează. Puneți-o într-o clasă cu `[DevFlowUIThread]`, astfel încât apelul să ruleze pe firul de execuție al interfeței:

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

`GET /api/v1/invoke/actions` listează acțiunile, cu tipul fiecărui parametru și dacă este obligatoriu. `POST /api/v1/invoke/actions/tip.rename` cu corpul `{"args":["New title"]}` apelează una. Fiecare apel al unei acțiuni are nevoie mai întâi de un lease; consultați [API-ul HTTP](http-api.md#lease).

## Faceți o captură {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Răspunsul este un PNG al ferestrei principale, cu bara de titlu.

## Alte framework-uri de UI {#other-ui-frameworks}

Un program Windows Forms cu OpenAvalon folosește pachetul `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Agentul pornește odată cu contextul aplicației, în metoda `Main` din `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

README-ul fiecărui pachet conține apelul pentru framework-ul său; pachetele pentru Uno, MewUI și Jalium au unul similar.

Am încercat această pagină cu versiunea 0.4.1 pe macOS cu Apple silicon și .NET 11: fiecare pas cu programul WPF, iar starea, arborele și captura cu exemplul Notes pentru Windows Forms. Nu am încercat Windows, Linux și celelalte framework-uri.
