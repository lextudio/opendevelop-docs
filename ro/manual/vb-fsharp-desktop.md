# Visual Basic și F# cu WPF și Windows Forms

Un program WPF sau Windows Forms poate fi scris și în Visual Basic sau F#, iar cu [OpenAvalon](../ui-framework/openavalon.md) rulează pe Windows, macOS și Linux. Această pagină spune ce funcționează în fiecare limbaj. Pentru tot restul despre F#, consultați [Proiecte F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Primul dumneavoastră program WPF](walkthroughs/first-wpf-program.md), [Primul dumneavoastră program Windows Forms](walkthroughs/first-windows-forms-program.md), [Învățați Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Șabloane {#templates}

| Șablon | Nume scurt | Limbaje |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application și bibliotecile WPF din SDK-ul .NET, pentru WPF de la Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App și bibliotecile din SDK-ul .NET, pentru Windows Forms de la Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Alegeți **Fișier > Nou > Soluție** și tastați `openavalon` în caseta de căutare pentru a găsi primele două. SDK-ul .NET însuși nu are niciun șablon F# pentru vreuna dintre ele.

Un proiect Visual Basic dintr-un șablon al SDK-ului .NET are nevoie de o modificare, prima linie a fișierului de proiect:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrarea unui program](../ui-framework/migrating.md) are mai multe despre acest lucru.

## Designerul {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funcționează, inclusiv evenimentele | Funcționează, inclusiv evenimentele |
| F# | Funcționează, inclusiv evenimentele | Indisponibil. Scrieți formularul în cod |

Într-o fereastră Visual Basic, un buton nou a fost adăugat în XAML, iar pasul de eveniment a scris acolo `Click="okButton_Click"` și această metodă în `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Într-un formular Visual Basic, designerul a scris butonul, textul și evenimentul lui în `Form1.Designer.vb`, iar metoda goală în `Form1.vb`. [Designere vizuale](designers.md#edit-a-window-or-a-form) are pașii.

## Evenimente într-o fereastră F# {#events-in-an-f-window}

F# nu are clase parțiale. Compilarea creează întreaga clasă `MainWindow` din `MainWindow.xaml`, așa că metodele de eveniment merg într-o clasă care moștenește din ea:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Porniți programul cu această clasă, nu cu `MainWindow`. Fiecare element cu un `x:Name` este un câmp al ferestrei, așa că puteți atașa un eveniment și în cod: `window.okButton.Click.Add(fun _ -> ...)`.

Pasul de eveniment al designerului adaugă metoda în clasa care moștenește din fereastră și scrie `Click="okButton_Click"` în XAML. Un singur **Anulează** le anulează pe amândouă. Metoda nouă nu face încă nimic:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Șablonul **OpenAvalon WPF Application** are această clasă. Este `MainWindowCode` în `MainWindow.fs`, iar `Program.fs` pornește programul cu ea. Un proiect creat mai devreme nu are o asemenea clasă. Designerul lasă atunci XAML-ul așa cum este, iar un mesaj arată linia de adăugat. Scrieți clasa, porniți programul cu ea și alegeți din nou evenimentul.

Puteți și [să tastați numele metodei](designers.md#event-names) în lista de evenimente. Designerul adaugă atunci o metodă cu acel nume în același mod.

Fără metodă, programul se compilează totuși, dar se oprește la pornire cu „Method 'MainWindow.okButton_Click' not found”. Începând cu OpenAvalon 12.0.0-preview.225, compilarea vă avertizează. Avertismentul `LWXSG1004` numește linia din XAML, metoda și clasa care are nevoie de ea. L-am văzut într-un proiect din șablonul nou și a dispărut când am adăugat metoda. Într-o versiune de test 6.0.0 pe macOS, designerul a adăugat și metoda în `MainWindowCode`, iar programul s-a compilat și a pornit.

## Compilarea cu OpenAvalon {#building-with-librewpf-and-librewinforms}

Aceste proiecte se compilează pe macOS cu Apple silicon, .NET 11 și `OpenAvalon.Sdk` 12.0.0-preview.242. Cu 12.0.0-preview.220 le-am și pornit, și au rămas în funcțiune douăsprezece secunde:

| Proiect | Limbaj |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` cu prima linie modificată | Visual Basic |
| `winforms` cu prima linie modificată | Visual Basic |

Am încercat designerul și evenimentele unei ferestre F# în versiuni de test 6.0.0, prin automatizarea IDE-ului. Nu am încercat Windows, Linux sau proiecte care folosesc Microsoft WPF sau Microsoft Windows Forms, care rulează numai pe Windows.
