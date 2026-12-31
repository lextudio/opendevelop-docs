# Aggiungere DevFlow alla tua applicazione

Questa pagina aggiunge l'agente a un programma [OpenAvalon](../ui-framework/openavalon.md) e lo chiama. Il programma è l'esempio TipCalculator di [Migrare un programma](../ui-framework/migrating.md). Per gli altri framework UI i passaggi cambiano nel pacchetto e in una riga di codice; vedi la fine di questa pagina.

## Aggiungere il pacchetto {#add-the-package}

Nella cartella del progetto:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Per questa pagina il comando ha aggiunto la versione 0.4.1.

## Avviare l'agente {#start-the-agent}

Registra l'agente all'avvio dell'applicazione. In `App.xaml.cs`:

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

`AgentOptions` si trova nello spazio dei nomi `Microsoft.Maui.DevFlow.Agent.Core`, che il pacchetto dell'agente riprende dal progetto DevFlow upstream. Senza opzioni l'agente è in ascolto sulla porta 9223, il valore predefinito nel codice sorgente dell'agente. Tieni la registrazione in codice solo di debug se non vuoi il server in una build di rilascio.

## Eseguirlo e interrogarlo {#run-it-and-ask}

Compila ed esegui il programma, poi in un'altra shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

La risposta è un documento JSON che indica il framework, la versione, la porta e le funzionalità. Per questo programma ha restituito `"framework": "wpf"`, `"port": 9500` e `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

L'albero elenca le finestre e, sotto di esse, i controlli con un `id`, un `type`, il testo e i limiti. Per l'esempio ha mostrato `MainWindow` con i relativi controlli `TextBlock`, `TextBox` e `Button`. Usa l'`id` di un controllo nelle richieste successive.

## Offrire azioni proprie {#offer-your-own-actions}

Un'**azione** è un metodo statico che contrassegni con `[DevFlowAction]`. L'agente lo trova e lo elenca. Inseriscilo in una classe con `[DevFlowUIThread]` in modo che la chiamata venga eseguita sul thread dell'interfaccia utente:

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

`GET /api/v1/invoke/actions` elenca le azioni, con il tipo di ciascun parametro e se è obbligatorio. `POST /api/v1/invoke/actions/tip.rename` con il corpo `{"args":["New title"]}` ne chiama una. Ogni chiamata di un'azione richiede prima un lease; vedi [L'API HTTP](http-api.md#lease).

## Acquisire un'immagine {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

La risposta è un PNG della finestra principale con la barra del titolo.

## Altri framework UI {#other-ui-frameworks}

Un programma Windows Forms con OpenAvalon usa il pacchetto `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. L'agente si avvia con il contesto dell'applicazione, nel metodo `Main` di `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Il README di ciascun pacchetto riporta la chiamata per il relativo framework; i pacchetti per Uno, MewUI e Jalium ne hanno una simile.

Ho provato questa pagina con la versione 0.4.1 su macOS con Apple silicon e .NET 11: tutti i passaggi con il programma WPF, e lo stato, l'albero e l'immagine con l'esempio Notes per Windows Forms. Non ho provato Windows, Linux e gli altri framework.
