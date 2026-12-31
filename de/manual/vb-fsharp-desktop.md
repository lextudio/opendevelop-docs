# Visual Basic und F# mit WPF und Windows Forms

Ein WPF- oder Windows Forms-Programm kann auch in Visual Basic oder F# geschrieben werden, und mit [OpenAvalon](../ui-framework/openavalon.md) läuft es unter Windows, macOS und Linux. Diese Seite sagt, was in jeder Sprache funktioniert. Zu allem anderen über F# siehe [F#-Projekte](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihr erstes WPF-Programm](walkthroughs/first-wpf-program.md), [Ihr erstes Windows Forms-Programm](walkthroughs/first-windows-forms-program.md), [Visual Basic lernen](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Vorlagen {#templates}

| Vorlage | Kurzname | Sprachen |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application und die WPF-Bibliotheken des .NET SDK, für Microsofts WPF | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App und die Bibliotheken des .NET SDK, für Microsofts Windows Forms | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Wählen Sie **Datei > Neu > Projektmappe** und geben Sie `openavalon` in das Suchfeld ein, um die ersten beiden zu finden. Das .NET SDK selbst hat für keine eine F#-Vorlage.

Ein Visual Basic-Projekt aus einer Vorlage des .NET SDK braucht eine Änderung, die erste Zeile der Projektdatei:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Ein Programm migrieren](../ui-framework/migrating.md) enthält mehr dazu.

## Der Designer {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funktioniert, einschließlich Ereignissen | Funktioniert, einschließlich Ereignissen |
| F# | Funktioniert, einschließlich Ereignissen | Nicht verfügbar. Schreiben Sie das Formular im Code |

In einem Visual Basic-Fenster wurde eine neue Schaltfläche zum XAML hinzugefügt, und der Ereignisschritt schrieb dort `Click="okButton_Click"` und diese Methode in `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

In einem Visual Basic-Formular schrieb der Designer die Schaltfläche, ihren Text und ihr Ereignis in `Form1.Designer.vb` und die leere Methode in `Form1.vb`. [Visuelle Designer](designers.md#edit-a-window-or-a-form) beschreibt die Schritte.

## Ereignisse in einem F#-Fenster {#events-in-an-f-window}

F# hat keine partiellen Klassen. Der Build erzeugt die ganze Klasse `MainWindow` aus `MainWindow.xaml`, die Ereignismethoden gehören also in eine Klasse, die von ihr erbt:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Starten Sie das Programm mit dieser Klasse, nicht mit `MainWindow`. Jedes Element mit einem `x:Name` ist ein Feld des Fensters, sodass Sie ein Ereignis auch im Code anfügen können: `window.okButton.Click.Add(fun _ -> ...)`.

Der Ereignisschritt des Designers fügt die Methode der Klasse hinzu, die vom Fenster erbt, und schreibt `Click="okButton_Click"` ins XAML. Ein **Rückgängig** nimmt beides zurück. Die neue Methode tut noch nichts:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Die Vorlage **OpenAvalon WPF Application** hat diese Klasse. Sie ist `MainWindowCode` in `MainWindow.fs`, und `Program.fs` startet das Programm mit ihr. Ein früher angelegtes Projekt hat keine solche Klasse. Dann lässt der Designer das XAML unverändert, und eine Meldung zeigt die hinzuzufügende Zeile. Schreiben Sie die Klasse, starten Sie das Programm mit ihr und wählen Sie das Ereignis erneut.

Sie können auch [den Namen der Methode](designers.md#event-names) in die Liste der Ereignisse eintippen. Der Designer fügt dann auf dieselbe Weise eine Methode mit diesem Namen hinzu.

Ohne die Methode wird das Programm trotzdem erstellt, bricht aber beim Start mit „Method 'MainWindow.okButton_Click' not found“ ab. Ab OpenAvalon 12.0.0-preview.225 warnt der Build Sie. Die Warnung `LWXSG1004` nennt die Zeile im XAML, die Methode und die Klasse, die sie braucht. Ich habe sie in einem Projekt aus der neuen Vorlage gesehen, und sie verschwand, als ich die Methode hinzufügte. In einer Testversion von 6.0.0 unter macOS fügte der Designer die Methode auch zu `MainWindowCode` hinzu, und das Programm wurde erstellt und gestartet.

## Erstellen mit OpenAvalon {#building-with-librewpf-and-librewinforms}

Diese Projekte lassen sich unter macOS mit Apple Silicon, .NET 11 und `OpenAvalon.Sdk` 12.0.0-preview.242 erstellen. Mit 12.0.0-preview.220 habe ich sie auch gestartet, und sie liefen zwölf Sekunden lang weiter:

| Projekt | Sprache |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` mit der geänderten ersten Zeile | Visual Basic |
| `winforms` mit der geänderten ersten Zeile | Visual Basic |

Den Designer und die Ereignisse eines F#-Fensters habe ich in Testversionen von 6.0.0 über die Automatisierung der IDE ausprobiert. Windows, Linux und Projekte, die Microsoft WPF oder Microsoft Windows Forms verwenden und nur unter Windows laufen, habe ich nicht ausprobiert.
