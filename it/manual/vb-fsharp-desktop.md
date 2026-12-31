# Visual Basic e F# con WPF e Windows Forms

Un programma WPF o Windows Forms si può scrivere anche in Visual Basic o F#, e con [OpenAvalon](../ui-framework/openavalon.md) viene eseguito su Windows, macOS e Linux. Questa pagina spiega che cosa funziona in ciascun linguaggio. Per tutto il resto su F#, vedi [Progetti F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Il tuo primo programma WPF](walkthroughs/first-wpf-program.md), [Il tuo primo programma Windows Forms](walkthroughs/first-windows-forms-program.md), [Impara Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Modelli {#templates}

| Modello | Nome breve | Linguaggi |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application e le librerie WPF del .NET SDK, per WPF di Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App e le librerie del .NET SDK, per Windows Forms di Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Scegli **File > Nuovo > Soluzione** e digita `openavalon` nella casella di ricerca per trovare i primi due. Il .NET SDK stesso non ha un modello F# per nessuno dei due.

Un progetto Visual Basic creato da un modello del .NET SDK richiede una modifica, la prima riga del file di progetto:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrare un programma](../ui-framework/migrating.md) contiene altre informazioni su questo.

## Il designer {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funziona, eventi inclusi | Funziona, eventi inclusi |
| F# | Funziona, eventi inclusi | Non disponibile. Scrivi il form nel codice |

In una finestra Visual Basic, è stato aggiunto un nuovo pulsante allo XAML, e il passaggio dell'evento ha scritto lì `Click="okButton_Click"` e questo metodo in `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

In un form Visual Basic, il designer ha scritto il pulsante, il suo testo e il suo evento in `Form1.Designer.vb`, e il metodo vuoto in `Form1.vb`. [Designer visuali](designers.md#edit-a-window-or-a-form) contiene i passaggi.

## Eventi in una finestra F# {#events-in-an-f-window}

F# non ha classi parziali. La compilazione crea l'intera classe `MainWindow` da `MainWindow.xaml`, quindi i metodi degli eventi vanno in una classe che eredita da essa:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Avvia il programma con questa classe, non con `MainWindow`. Ogni elemento con un `x:Name` è un campo della finestra, quindi puoi anche associare un evento nel codice: `window.okButton.Click.Add(fun _ -> ...)`.

Il passaggio dell'evento del designer aggiunge il metodo alla classe che eredita dalla finestra e scrive `Click="okButton_Click"` nello XAML. Un solo **Annulla** annulla entrambi. Il nuovo metodo non fa ancora nulla:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Il modello **OpenAvalon WPF Application** ha questa classe. È `MainWindowCode` in `MainWindow.fs`, e `Program.fs` avvia il programma con essa. Un progetto creato in precedenza non ha una classe di questo tipo. In tal caso il designer lascia lo XAML com'è, e un messaggio mostra la riga da aggiungere. Scrivi la classe, avvia il programma con essa e scegli di nuovo l'evento.

Puoi anche [digitare il nome del metodo](designers.md#event-names) nell'elenco degli eventi. Il designer aggiunge allora un metodo con quel nome allo stesso modo.

Senza il metodo il programma si compila comunque, ma si ferma all'avvio con "Method 'MainWindow.okButton_Click' not found". Da OpenAvalon 12.0.0-preview.225, la compilazione ti avvisa. L'avviso `LWXSG1004` indica la riga nello XAML, il metodo e la classe che ne ha bisogno. L'ho visto in un progetto creato dal nuovo modello, ed è sparito quando ho aggiunto il metodo. In una versione di prova della 6.0.0 su macOS, anche il designer ha aggiunto il metodo a `MainWindowCode`, e il programma si è compilato e avviato.

## Compilare con OpenAvalon {#building-with-librewpf-and-librewinforms}

Questi progetti si compilano su macOS con Apple silicon, .NET 11 e `OpenAvalon.Sdk` 12.0.0-preview.242. Con 12.0.0-preview.220 li ho anche avviati, e sono rimasti in esecuzione per dodici secondi:

| Progetto | Linguaggio |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` con la prima riga modificata | Visual Basic |
| `winforms` con la prima riga modificata | Visual Basic |

Ho provato il designer e gli eventi di una finestra F# in versioni di prova della 6.0.0, tramite l'automazione dell'IDE. Non ho provato Windows, Linux né progetti che usano WPF di Microsoft o Windows Forms di Microsoft, che funzionano solo su Windows.
