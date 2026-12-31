# Visual Basic ja F# sekä WPF ja Windows Forms

WPF- tai Windows Forms -ohjelman voi kirjoittaa myös Visual Basicilla tai F#:lla, ja [OpenAvalonin](../ui-framework/openavalon.md) avulla se toimii Windowsissa, macOS:ssä ja Linuxissa. Tämä sivu kertoo, mikä toimii kussakin kielessä. Kaikesta muusta F#:iin liittyvästä katso [F#-projektit](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen WPF-ohjelmasi](walkthroughs/first-wpf-program.md), [Ensimmäinen Windows Forms -ohjelmasi](walkthroughs/first-windows-forms-program.md), [Opi Visual Basicia](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Mallit {#templates}

| Malli | Lyhyt nimi | Kielet |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| .NET SDK:n WPF Application ja WPF-kirjastot Microsoftin WPF:lle | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| .NET SDK:n Windows Forms App ja kirjastot Microsoftin Windows Formsille | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Löydät kaksi ensimmäistä valitsemalla **Tiedosto > Uusi > Ratkaisu** ja kirjoittamalla hakuruutuun `openavalon`. .NET SDK:ssa itsessään ei ole F#-mallia kummallekaan.

.NET SDK:n mallista luotu Visual Basic -projekti tarvitsee yhden muutoksen, projektitiedoston ensimmäisen rivin:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Ohjelman siirtäminen](../ui-framework/migrating.md) kertoo tästä lisää.

## Suunnittelija {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Toimii, tapahtumat mukaan lukien | Toimii, tapahtumat mukaan lukien |
| F# | Toimii, tapahtumat mukaan lukien | Ei käytettävissä. Kirjoita lomake koodina |

Visual Basic -ikkunassa XAML:iin lisättiin uusi painike, ja tapahtumavaihe kirjoitti sinne `Click="okButton_Click"` ja tämän metodin tiedostoon `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Visual Basic -lomakkeessa suunnittelija kirjoitti painikkeen, sen tekstin ja tapahtuman tiedostoon `Form1.Designer.vb` ja tyhjän metodin tiedostoon `Form1.vb`. [Visuaaliset suunnittelijat](designers.md#edit-a-window-or-a-form) sisältää vaiheet.

## Tapahtumat F#-ikkunassa {#events-in-an-f-window}

F#:ssa ei ole osittaisia luokkia. Koonti tekee koko `MainWindow`-luokan tiedostosta `MainWindow.xaml`, joten tapahtumametodit sijoitetaan luokkaan, joka periytyy siitä:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Käynnistä ohjelma tällä luokalla, älä `MainWindow`-luokalla. Jokainen elementti, jolla on `x:Name`, on ikkunan kenttä, joten voit myös liittää tapahtuman koodissa: `window.okButton.Click.Add(fun _ -> ...)`.

Suunnittelijan tapahtumavaihe lisää metodin ikkunasta periytyvään luokkaan ja kirjoittaa `Click="okButton_Click"` XAML:iin. Yksi **Kumoa** perii molemmat takaisin. Uusi metodi ei vielä tee mitään:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Mallissa **OpenAvalon WPF Application** on tämä luokka. Se on `MainWindowCode` tiedostossa `MainWindow.fs`, ja `Program.fs` käynnistää ohjelman sillä. Aiemmin tekemässäsi projektissa tällaista luokkaa ei ole. Suunnittelija jättää silloin XAML:n ennalleen, ja viesti näyttää lisättävän rivin. Kirjoita luokka, käynnistä ohjelma sillä ja valitse tapahtuma uudelleen.

Voit myös [kirjoittaa metodin nimen](designers.md#event-names) tapahtumien luetteloon. Suunnittelija lisää silloin sennimisen metodin samalla tavalla.

Ilman metodia ohjelma koostuu silti, mutta se pysähtyy käynnistyessä virheeseen "Method 'MainWindow.okButton_Click' not found". OpenAvalon 12.0.0-preview.225:stä alkaen koonti varoittaa sinua. Varoitus `LWXSG1004` nimeää XAML:n rivin, metodin ja luokan, joka tarvitsee sen. Näin sen uudesta mallista tehdyssä projektissa, ja se katosi, kun lisäsin metodin. Version 6.0.0 testiversiossa macOS:ssä suunnittelija myös lisäsi metodin `MainWindowCode`-luokkaan, ja ohjelma koostui ja käynnistyi.

## Koostaminen OpenAvalonin kanssa {#building-with-librewpf-and-librewinforms}

Nämä projektit koostuvat macOS:ssä Apple-sirulla .NET 11:llä ja `OpenAvalon.Sdk` 12.0.0-preview.242:lla. Versiolla 12.0.0-preview.220 myös käynnistin ne, ja ne pysyivät käynnissä kaksitoista sekuntia:

| Projekti | Kieli |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` muutetulla ensimmäisellä rivillä | Visual Basic |
| `winforms` muutetulla ensimmäisellä rivillä | Visual Basic |

Kokeilin suunnittelijaa ja F#-ikkunan tapahtumia version 6.0.0 testiversioissa IDE:n automaation kautta. En kokeillut Windowsia, Linuxia enkä projekteja, jotka käyttävät Microsoftin WPF:ää tai Windows Formsia ja toimivat vain Windowsissa.
