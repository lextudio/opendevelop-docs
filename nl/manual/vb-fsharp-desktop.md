# Visual Basic en F# met WPF en Windows Forms

Een WPF- of Windows Forms-programma kan ook in Visual Basic of F# worden geschreven, en met [OpenAvalon](../ui-framework/openavalon.md) draait het op Windows, macOS en Linux. Deze pagina vertelt wat in elke taal werkt. Zie [F#-projecten](fsharp.md) voor al het andere over F#.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste WPF-programma](walkthroughs/first-wpf-program.md), [Uw eerste Windows Forms-programma](walkthroughs/first-windows-forms-program.md), [Visual Basic leren](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Sjablonen {#templates}

| Sjabloon | Korte naam | Talen |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application en de WPF-bibliotheken van de .NET SDK, voor Microsoft WPF | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App en de bibliotheken van de .NET SDK, voor Microsoft Windows Forms | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Kies **Bestand > Nieuw > Oplossing** en typ `openavalon` in het zoekvak om de eerste twee te vinden. De .NET SDK zelf heeft voor geen van beide een F#-sjabloon.

Een Visual Basic-project van een sjabloon van de .NET SDK heeft één wijziging nodig, de eerste regel van het projectbestand:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Een programma migreren](../ui-framework/migrating.md) vertelt hier meer over.

## De designer {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Werkt, gebeurtenissen inbegrepen | Werkt, gebeurtenissen inbegrepen |
| F# | Werkt, gebeurtenissen inbegrepen | Niet beschikbaar. Schrijf het formulier in code |

In een Visual Basic-venster is een nieuwe knop aan de XAML toegevoegd, en de gebeurtenisstap schreef daar `Click="okButton_Click"` en deze methode in `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

In een Visual Basic-formulier schreef de designer de knop, de tekst en de gebeurtenis ervan in `Form1.Designer.vb`, en de lege methode in `Form1.vb`. [Visuele designers](designers.md#edit-a-window-or-a-form) heeft de stappen.

## Gebeurtenissen in een F#-venster {#events-in-an-f-window}

F# heeft geen partiële klassen. De build maakt de hele klasse `MainWindow` uit `MainWindow.xaml`, dus de gebeurtenismethoden komen in een klasse die ervan erft:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Start het programma met deze klasse, niet met `MainWindow`. Elk element met een `x:Name` is een veld van het venster, dus u kunt een gebeurtenis ook in code koppelen: `window.okButton.Click.Add(fun _ -> ...)`.

De gebeurtenisstap van de designer voegt de methode toe aan de klasse die van het venster erft, en schrijft `Click="okButton_Click"` in de XAML. Eén keer **Ongedaan maken** draait beide terug. De nieuwe methode doet nog niets:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Het sjabloon **OpenAvalon WPF Application** heeft deze klasse. Dat is `MainWindowCode` in `MainWindow.fs`, en `Program.fs` start het programma ermee. Een project dat u eerder hebt gemaakt, heeft zo’n klasse niet. De designer laat de XAML dan zoals hij is, en een bericht toont de regel die moet worden toegevoegd. Schrijf de klasse, start het programma ermee en kies de gebeurtenis opnieuw.

U kunt ook [de naam van de methode typen](designers.md#event-names) in de lijst met gebeurtenissen. De designer voegt dan op dezelfde manier een methode met die naam toe.

Zonder de methode bouwt het programma nog wel, maar het stopt bij het starten met "Method 'MainWindow.okButton_Click' not found". Vanaf OpenAvalon 12.0.0-preview.225 waarschuwt de build u. De waarschuwing `LWXSG1004` noemt de regel in de XAML, de methode en de klasse die haar nodig heeft. Ik zag haar in een project van het nieuwe sjabloon, en ze verdween toen ik de methode toevoegde. In een testversie van 6.0.0 op macOS voegde de designer de methode ook aan `MainWindowCode` toe, en het programma bouwde en startte.

## Bouwen met OpenAvalon {#building-with-librewpf-and-librewinforms}

Deze projecten bouwen op macOS met Apple silicon, .NET 11 en `OpenAvalon.Sdk` 12.0.0-preview.242. Met 12.0.0-preview.220 heb ik ze ook gestart, en ze bleven twaalf seconden draaien:

| Project | Taal |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` met de gewijzigde eerste regel | Visual Basic |
| `winforms` met de gewijzigde eerste regel | Visual Basic |

Ik heb de designer en de gebeurtenissen van een F#-venster in testversies van 6.0.0 uitgeprobeerd, via de automatisering van de IDE. Ik heb Windows en Linux niet uitgeprobeerd, en ook geen projecten die Microsoft WPF of Microsoft Windows Forms gebruiken, die alleen op Windows draaien.
