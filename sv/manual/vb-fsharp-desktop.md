# Visual Basic och F# med WPF och Windows Forms

Ett WPF- eller Windows Forms-program kan även skrivas i Visual Basic eller F#, och med [OpenAvalon](../ui-framework/openavalon.md) körs det på Windows, macOS och Linux. Den här sidan beskriver vad som fungerar på vart och ett av språken. För allt annat om F#, se [F#-projekt](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Ditt första WPF-program](walkthroughs/first-wpf-program.md), [Ditt första Windows Forms-program](walkthroughs/first-windows-forms-program.md), [Lär dig Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Mallar {#templates}

| Mall | Kortnamn | Språk |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application och WPF-biblioteken i .NET SDK, för Microsofts WPF | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App och biblioteken i .NET SDK, för Microsofts Windows Forms | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Välj **Arkiv > Nytt > Lösning** och skriv `openavalon` i sökrutan för att hitta de två första. .NET SDK självt har ingen F#-mall för någondera.

Ett Visual Basic-projekt från en mall i .NET SDK behöver en ändring, den första raden i projektfilen:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrera ett program](../ui-framework/migrating.md) har mer om detta.

## Designern {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Fungerar, även händelser | Fungerar, även händelser |
| F# | Fungerar, även händelser | Inte tillgänglig. Skriv formuläret i kod |

I ett Visual Basic-fönster lades en ny knapp till i XAML-koden, och händelsesteget skrev `Click="okButton_Click"` där och den här metoden i `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

I ett Visual Basic-formulär skrev designern knappen, dess text och dess händelse till `Form1.Designer.vb`, och den tomma metoden till `Form1.vb`. [Visuella designers](designers.md#edit-a-window-or-a-form) har stegen.

## Händelser i ett F#-fönster {#events-in-an-f-window}

F# har inga partiella klasser. Bygget skapar hela klassen `MainWindow` från `MainWindow.xaml`, så händelsemetoderna hamnar i en klass som ärver från den:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Starta programmet med den här klassen, inte med `MainWindow`. Varje element med ett `x:Name` är ett fält i fönstret, så du kan även koppla en händelse i kod: `window.okButton.Click.Add(fun _ -> ...)`.

Designerns händelsesteg lägger till metoden i den klass som ärver från fönstret och skriver `Click="okButton_Click"` i XAML-koden. Ett enda **Ångra** tar tillbaka båda. Den nya metoden gör ännu ingenting:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Mallen **OpenAvalon WPF Application** har den här klassen. Den är `MainWindowCode` i `MainWindow.fs`, och `Program.fs` startar programmet med den. Ett projekt som du har skapat tidigare har ingen sådan klass. Designern lämnar då XAML-koden som den är, och ett meddelande visar raden som ska läggas till. Skriv klassen, starta programmet med den och välj händelsen igen.

Du kan även [skriva metodens namn](designers.md#event-names) i listan över händelser. Designern lägger då till en metod med det namnet på samma sätt.

Utan metoden byggs programmet fortfarande, men det stannar vid start med ”Method 'MainWindow.okButton_Click' not found”. Från OpenAvalon 12.0.0-preview.225 varnar bygget dig. Varningen `LWXSG1004` anger raden i XAML-koden, metoden och klassen som behöver den. Jag såg den i ett projekt från den nya mallen, och den försvann när jag lade till metoden. I en testversion av 6.0.0 på macOS lade designern även till metoden i `MainWindowCode`, och programmet byggdes och startade.

## Bygga med OpenAvalon {#building-with-librewpf-and-librewinforms}

Dessa projekt byggs på macOS med Apple silicon, .NET 11 och `OpenAvalon.Sdk` 12.0.0-preview.242. Med 12.0.0-preview.220 startade jag dem även, och de fortsatte att köra i tolv sekunder:

| Projekt | Språk |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` med den ändrade första raden | Visual Basic |
| `winforms` med den ändrade första raden | Visual Basic |

Jag provade designern och händelserna i ett F#-fönster i testversioner av 6.0.0, genom utvecklingsmiljöns automatisering. Jag har inte provat Windows, Linux eller projekt som använder Microsoft WPF eller Microsoft Windows Forms, som bara körs på Windows.
