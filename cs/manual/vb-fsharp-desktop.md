# Visual Basic a F# s WPF a Windows Forms

Program WPF nebo Windows Forms lze napsat také ve Visual Basic nebo F# a s [OpenAvalon](../ui-framework/openavalon.md) běží ve Windows, macOS a Linuxu. Tato stránka říká, co v kterém jazyce funguje. Vše ostatní o F# najdete na stránce [Projekty F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Váš první program WPF](walkthroughs/first-wpf-program.md), [Váš první program Windows Forms](walkthroughs/first-windows-forms-program.md), [Naučte se Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Šablony {#templates}

| Šablona | Krátký název | Jazyky |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application a knihovny WPF ze sady .NET SDK, pro WPF od Microsoftu | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App a knihovny ze sady .NET SDK, pro Windows Forms od Microsoftu | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

První dvě najdete tak, že zvolíte **Soubor > Nový > Řešení** a do pole hledání napíšete `openavalon`. Samotná sada .NET SDK nemá šablonu F# ani pro jedno z nich.

Projekt Visual Basic ze šablony sady .NET SDK potřebuje jednu změnu, první řádek souboru projektu:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Víc o tom je na stránce [Migrace programu](../ui-framework/migrating.md).

## Návrhář {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funguje, včetně událostí | Funguje, včetně událostí |
| F# | Funguje, včetně událostí | Není k dispozici. Formulář napište v kódu |

V okně Visual Basic bylo do XAML přidáno nové tlačítko a krok události tam zapsal `Click="okButton_Click"` a tuto metodu do `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Ve formuláři Visual Basic zapsal návrhář tlačítko, jeho text a událost do `Form1.Designer.vb` a prázdnou metodu do `Form1.vb`. Kroky uvádí oddíl [Vizuální návrháři](designers.md#edit-a-window-or-a-form).

## Události v okně F# {#events-in-an-f-window}

F# nemá částečné třídy. Sestavení vytvoří z `MainWindow.xaml` celou třídu `MainWindow`, takže metody událostí patří do třídy, která z ní dědí:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Spusťte program s touto třídou, ne s `MainWindow`. Každý element s `x:Name` je polem okna, takže událost můžete připojit i v kódu: `window.okButton.Click.Add(fun _ -> ...)`.

Krok události v návrháři přidá metodu do třídy, která dědí z okna, a do XAML zapíše `Click="okButton_Click"`. Jedno **Zpět** vrátí obojí. Nová metoda zatím nic nedělá:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Šablona **OpenAvalon WPF Application** tuto třídu má. Je to `MainWindowCode` v `MainWindow.fs` a `Program.fs` s ní spouští program. Projekt, který jste vytvořili dřív, takovou třídu nemá. Návrhář pak XAML ponechá, jak je, a zpráva ukáže řádek, který je třeba přidat. Napište třídu, spusťte s ní program a zvolte událost znovu.

Do seznamu událostí můžete také [napsat název metody](designers.md#event-names). Návrhář pak stejným způsobem přidá metodu s tímto názvem.

Bez metody se program stále sestaví, ale při spuštění se zastaví s „Method 'MainWindow.okButton_Click' not found“. Od OpenAvalon 12.0.0-preview.225 vás sestavení varuje. Upozornění `LWXSG1004` jmenuje řádek v XAML, metodu a třídu, která ji potřebuje. Viděl jsem ho v projektu z nové šablony a zmizelo, když jsem metodu přidal. V testovací verzi 6.0.0 v macOS návrhář také přidal metodu do `MainWindowCode` a program se sestavil a spustil.

## Sestavování s OpenAvalon {#building-with-librewpf-and-librewinforms}

Tyto projekty se sestaví v macOS na čipu Apple s .NET 11 a `OpenAvalon.Sdk` 12.0.0-preview.242. S verzí 12.0.0-preview.220 jsem je také spustil a běžely dvanáct sekund:

| Projekt | Jazyk |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` se změněným prvním řádkem | Visual Basic |
| `winforms` se změněným prvním řádkem | Visual Basic |

Návrhář a události okna F# jsem vyzkoušel v testovacích verzích 6.0.0 prostřednictvím automatizace IDE. Nezkoušel jsem Windows, Linux ani projekty, které používají WPF nebo Windows Forms od Microsoftu a běží jen ve Windows.
