# Visual Basic og F# med WPF og Windows Forms

Et WPF- eller Windows Forms-program kan også skrives i Visual Basic eller F#, og med [OpenAvalon](../ui-framework/openavalon.md) kjører det på Windows, macOS og Linux. Denne siden sier hva som virker i hvert språk. For alt annet om F#, se [F#-prosjekter](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Ditt første WPF-program](walkthroughs/first-wpf-program.md), [Ditt første Windows Forms-program](walkthroughs/first-windows-forms-program.md), [Lær Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Maler {#templates}

| Mal | Kortnavn | Språk |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application og WPF-bibliotekene i .NET SDK, for Microsofts WPF | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App og bibliotekene i .NET SDK, for Microsofts Windows Forms | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Velg **Fil > Ny > Løsning** og skriv `openavalon` i søkeboksen for å finne de to første. .NET SDK har ikke selv noen F#-mal for noen av dem.

Et Visual Basic-prosjekt fra en mal i .NET SDK trenger én endring, den første linjen i prosjektfilen:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrere et program](../ui-framework/migrating.md) har mer om dette.

## Designeren {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Virker, hendelser inkludert | Virker, hendelser inkludert |
| F# | Virker, hendelser inkludert | Ikke tilgjengelig. Skriv skjemaet i kode |

I et Visual Basic-vindu ble en ny knapp lagt til i XAML-koden, og hendelsestrinnet skrev `Click="okButton_Click"` der og denne metoden i `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

I et Visual Basic-skjema skrev designeren knappen, teksten og hendelsen til `Form1.Designer.vb`, og den tomme metoden til `Form1.vb`. [Visuelle designere](designers.md#edit-a-window-or-a-form) har trinnene.

## Hendelser i et F#-vindu {#events-in-an-f-window}

F# har ikke delklasser. Byggingen lager hele klassen `MainWindow` fra `MainWindow.xaml`, så hendelsesmetodene legges i en klasse som arver fra den:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Start programmet med denne klassen, ikke med `MainWindow`. Hvert element med en `x:Name` er et felt i vinduet, så du kan også koble til en hendelse i kode: `window.okButton.Click.Add(fun _ -> ...)`.

Hendelsestrinnet i designeren legger metoden til i klassen som arver fra vinduet, og skriver `Click="okButton_Click"` til XAML-koden. Én **Angre** tar tilbake begge. Den nye metoden gjør ingenting ennå:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Malen **OpenAvalon WPF Application** har denne klassen. Den er `MainWindowCode` i `MainWindow.fs`, og `Program.fs` starter programmet med den. Et prosjekt du laget tidligere, har ingen slik klasse. Designeren lar da XAML-koden være som den er, og en melding viser linjen du skal legge til. Skriv klassen, start programmet med den, og velg hendelsen på nytt.

Du kan også [skrive navnet på metoden](designers.md#event-names) i listen over hendelser. Designeren legger da til en metode med det navnet på samme måte.

Uten metoden bygger programmet fortsatt, men det stopper ved start med «Method 'MainWindow.okButton_Click' not found». Fra OpenAvalon 12.0.0-preview.225 varsler byggingen deg. Advarselen `LWXSG1004` navngir linjen i XAML-koden, metoden og klassen som trenger den. Jeg så den i et prosjekt fra den nye malen, og den forsvant da jeg la til metoden. I en testversjon av 6.0.0 på macOS la designeren også metoden til i `MainWindowCode`, og programmet bygget og startet.

## Bygge med OpenAvalon {#building-with-librewpf-and-librewinforms}

Disse prosjektene bygger på macOS med Apple silicon, .NET 11 og `OpenAvalon.Sdk` 12.0.0-preview.242. Med 12.0.0-preview.220 startet jeg dem også, og de fortsatte å kjøre i tolv sekunder:

| Prosjekt | Språk |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` med den endrede første linjen | Visual Basic |
| `winforms` med den endrede første linjen | Visual Basic |

Jeg prøvde designeren og hendelsene i et F#-vindu i testversjoner av 6.0.0, gjennom automatiseringen i IDE-en. Jeg prøvde ikke Windows, Linux eller prosjekter som bruker Microsoft WPF eller Microsoft Windows Forms, som bare kjører på Windows.
