# Visual Basic és F# WPF-fel és Windows Forms-szal

WPF- vagy Windows Forms-program Visual Basicben vagy F#-ban is írható, és az [OpenAvalonnal](../ui-framework/openavalon.md) Windowson, macOS-en és Linuxon fut. Ez a lap elmondja, mi működik az egyes nyelveken. Az F#-ról minden egyébről lásd: [F#-projektek](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első WPF-program](walkthroughs/first-wpf-program.md), [Az első Windows Forms-program](walkthroughs/first-windows-forms-program.md), [Ismerkedés a Visual Basickel](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Sablonok {#templates}

| Sablon | Rövid név | Nyelvek |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| A .NET SDK WPF Application sablonja és WPF-kódtárai a Microsoft WPF-hez | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| A .NET SDK Windows Forms App sablonja és kódtárai a Microsoft Windows Forms-hoz | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Válassza a **Fájl > Új > Megoldás** parancsot, és írja be a keresőmezőbe az `openavalon` szót az első kettő megtalálásához. Magában a .NET SDK-ban egyikhez sincs F#-sablon.

A .NET SDK sablonjából készült Visual Basic-projektben egy módosítás szükséges, a projektfájl első sorában:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Erről bővebben a [Program áttelepítése](../ui-framework/migrating.md) lapon olvashat.

## A tervező {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Működik, az eseményekkel együtt | Működik, az eseményekkel együtt |
| F# | Működik, az eseményekkel együtt | Nem érhető el. Az űrlapot kódban írja meg |

Egy Visual Basic-ablakban új gombot adtunk az XAML-hez, és az eseménylépés ott `Click="okButton_Click"` értéket írt, a `MainWindow.xaml.vb` fájlba pedig ezt a metódust:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Egy Visual Basic-űrlapon a tervező a gombot, a szövegét és az eseményét a `Form1.Designer.vb` fájlba, az üres metódust pedig a `Form1.vb` fájlba írta. A lépéseket a [Vizuális tervezők](designers.md#edit-a-window-or-a-form) lap írja le.

## Események F#-ablakban {#events-in-an-f-window}

Az F#-ban nincsenek részleges osztályok. Az összeállítás a teljes `MainWindow` osztályt a `MainWindow.xaml` fájlból készíti, ezért az eseménymetódusok egy abból származó osztályba kerülnek:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

A programot ezzel az osztállyal indítsa, ne a `MainWindow` osztállyal. Minden `x:Name` nevű elem az ablak mezője, ezért kódban is csatolhat eseményt: `window.okButton.Click.Add(fun _ -> ...)`.

A tervező eseménylépése a metódust az ablakból származó osztályhoz adja hozzá, és `Click="okButton_Click"` értéket ír az XAML-be. Egyetlen **Visszavonás** mindkettőt visszavonja. Az új metódus még nem csinál semmit:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Az **OpenAvalon WPF Application** sablonban megvan ez az osztály. Ez a `MainWindow.fs` fájlban lévő `MainWindowCode`, és a `Program.fs` ezzel indítja a programot. A korábban készített projektben nincs ilyen osztály. A tervező ekkor nem módosítja az XAML-t, és egy üzenet mutatja a hozzáadandó sort. Írja meg az osztályt, indítsa vele a programot, és válassza ki újra az eseményt.

Az események listájába [be is írhatja a metódus nevét](designers.md#event-names). A tervező ekkor ugyanígy hozzáad egy ilyen nevű metódust.

A metódus nélkül a program még összeállítható, de induláskor „Method 'MainWindow.okButton_Click' not found” üzenettel leáll. Az OpenAvalon 12.0.0-preview.225 verziótól az összeállítás figyelmezteti. Az `LWXSG1004` figyelmeztetés megnevezi az XAML sorát, a metódust és az osztályt, amelynek szüksége van rá. Az új sablonból készült projektben láttam, és eltűnt, amikor hozzáadtam a metódust. A 6.0.0 egyik tesztverziójában, macOS-en a tervező a metódust a `MainWindowCode` osztályhoz is hozzáadta, és a program összeállt és elindult.

## Összeállítás OpenAvalonnal {#building-with-librewpf-and-librewinforms}

Ezek a projektek Apple-chipes macOS-en, .NET 11-gyel és `OpenAvalon.Sdk` 12.0.0-preview.242-vel összeállíthatók. A 12.0.0-preview.220 verzióval el is indítottam őket, és tizenkét másodpercig futottak:

| Projekt | Nyelv |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` a módosított első sorral | Visual Basic |
| `winforms` a módosított első sorral | Visual Basic |

A tervezőt és egy F#-ablak eseményeit a 6.0.0 tesztverzióiban, az IDE automatizálásán keresztül próbáltam ki. Nem próbáltam ki a Windowst, a Linuxot, valamint a Microsoft WPF-et vagy a Microsoft Windows Formsot használó projekteket, amelyek csak Windowson futnak.
