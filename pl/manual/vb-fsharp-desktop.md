# Visual Basic i F# z WPF i Windows Forms

Program WPF lub Windows Forms można napisać także w Visual Basic lub F#, a z [OpenAvalon](../ui-framework/openavalon.md) działa on w Windows, macOS i Linux. Ta strona mówi, co działa w każdym z tych języków. O wszystkim innym związanym z F# zobacz [Projekty F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twój pierwszy program WPF](walkthroughs/first-wpf-program.md), [Twój pierwszy program Windows Forms](walkthroughs/first-windows-forms-program.md), [Naucz się Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Szablony {#templates}

| Szablon | Krótka nazwa | Języki |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application i biblioteki WPF zestawu .NET SDK, dla WPF firmy Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App i biblioteki zestawu .NET SDK, dla Windows Forms firmy Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Wybierz **Plik > Nowy > Rozwiązanie** i wpisz `openavalon` w polu wyszukiwania, aby znaleźć dwa pierwsze. Sam zestaw .NET SDK nie ma dla żadnego z nich szablonu F#.

Projekt Visual Basic z szablonu zestawu .NET SDK wymaga jednej zmiany, w pierwszym wierszu pliku projektu:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Więcej na ten temat w [Migrowaniu programu](../ui-framework/migrating.md).

## Projektant {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Działa, łącznie ze zdarzeniami | Działa, łącznie ze zdarzeniami |
| F# | Działa, łącznie ze zdarzeniami | Niedostępny. Napisz formularz w kodzie |

W oknie Visual Basic do XAML dodano nowy przycisk, a krok zdarzenia zapisał tam `Click="okButton_Click"` oraz tę metodę w `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

W formularzu Visual Basic projektant zapisał przycisk, jego tekst i zdarzenie w `Form1.Designer.vb`, a pustą metodę w `Form1.vb`. Kroki opisują [Projektanci wizualni](designers.md#edit-a-window-or-a-form).

## Zdarzenia w oknie F# {#events-in-an-f-window}

F# nie ma klas częściowych. Budowanie tworzy całą klasę `MainWindow` z `MainWindow.xaml`, więc metody zdarzeń trafiają do klasy, która z niej dziedziczy:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Uruchamiaj program z tą klasą, a nie z `MainWindow`. Każdy element z `x:Name` jest polem okna, więc zdarzenie można też podłączyć w kodzie: `window.okButton.Click.Add(fun _ -> ...)`.

Krok zdarzenia w projektancie dodaje metodę do klasy dziedziczącej z okna i zapisuje `Click="okButton_Click"` w XAML. Jedno **Cofnij** wycofuje oba. Nowa metoda jeszcze nic nie robi:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Szablon **OpenAvalon WPF Application** ma tę klasę. To `MainWindowCode` w `MainWindow.fs`, a `Program.fs` uruchamia z nią program. Projekt utworzony wcześniej nie ma takiej klasy. Projektant pozostawia wtedy XAML bez zmian, a komunikat pokazuje wiersz do dodania. Napisz klasę, uruchamiaj program z nią i wybierz zdarzenie ponownie.

Możesz też [wpisać nazwę metody](designers.md#event-names) w liście zdarzeń. Projektant dodaje wtedy w ten sam sposób metodę o tej nazwie.

Bez metody program nadal się buduje, ale zatrzymuje się przy starcie z komunikatem „Method 'MainWindow.okButton_Click' not found”. Od OpenAvalon 12.0.0-preview.225 budowanie o tym ostrzega. Ostrzeżenie `LWXSG1004` wskazuje wiersz w XAML, metodę i klasę, która jej potrzebuje. Zobaczyłem je w projekcie z nowego szablonu i zniknęło, gdy dodałem metodę. W testowej wersji 6.0.0 w macOS projektant również dodał metodę do `MainWindowCode`, a program się zbudował i uruchomił.

## Budowanie z OpenAvalon {#building-with-librewpf-and-librewinforms}

Te projekty budują się w macOS z procesorem Apple silicon, .NET 11 i `OpenAvalon.Sdk` 12.0.0-preview.242. Z wersją 12.0.0-preview.220 także je uruchomiłem i działały przez dwanaście sekund:

| Projekt | Język |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` ze zmienionym pierwszym wierszem | Visual Basic |
| `winforms` ze zmienionym pierwszym wierszem | Visual Basic |

Wypróbowałem projektanta i zdarzenia okna F# w testowych wersjach 6.0.0, przez automatyzację środowiska IDE. Nie wypróbowałem Windows, Linux ani projektów używających WPF lub Windows Forms firmy Microsoft, które działają tylko w Windows.
