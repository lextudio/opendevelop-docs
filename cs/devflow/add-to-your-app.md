# Přidání DevFlow do aplikace

Tato stránka přidá agenta do programu používajícího [OpenAvalon](../ui-framework/openavalon.md) a zavolá ho. Program je ukázka TipCalculator ze stránky [Migrace programu](../ui-framework/migrating.md). Postup pro ostatní frameworky uživatelského rozhraní se liší v balíčku a v jednom řádku kódu; viz konec této stránky.

## Přidání balíčku {#add-the-package}

Ve složce projektu:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Pro tuto stránku příkaz přidal verzi 0.4.1.

## Spuštění agenta {#start-the-agent}

Zaregistrujte agenta při spuštění aplikace. V souboru `App.xaml.cs`:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Wpf;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        this.AddWpfDevFlowAgent(new AgentOptions { Port = 9500 });
    }
}
```

`AgentOptions` je v oboru názvů `Microsoft.Maui.DevFlow.Agent.Core`, který balíček agenta přebírá z původního projektu DevFlow. Bez nastavení agent naslouchá na portu 9223, což je výchozí hodnota ve zdrojovém kódu agenta. Pokud server nechcete v sestavení release, ponechte registraci jen v kódu určeném pro ladění.

## Spuštění a dotaz {#run-it-and-ask}

Sestavte a spusťte program a potom v jiném shellu:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Odpovědí je dokument JSON, který uvádí framework, verzi, port a schopnosti. Pro tento program uvedl `"framework": "wpf"`, `"port": 9500` a `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Strom obsahuje okna a pod nimi ovládací prvky s `id`, `type`, textem a mezemi. U ukázky zobrazil `MainWindow` s jeho ovládacími prvky `TextBlock`, `TextBox` a `Button`. Hodnotu `id` ovládacího prvku použijte v dalších požadavcích.

## Nabídnutí vlastních akcí {#offer-your-own-actions}

**Akce** je statická metoda, kterou označíte atributem `[DevFlowAction]`. Agent ji najde a zařadí do seznamu. Umístěte ji do třídy s atributem `[DevFlowUIThread]`, aby volání běželo ve vlákně uživatelského rozhraní:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Core;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

[DevFlowUIThread]
public static class TipActions
{
    [DevFlowAction("tip.title", Description = "Returns the title of the main window")]
    public static string Title() => Application.Current.MainWindow.Title;

    [DevFlowAction("tip.rename", Description = "Sets the title of the main window")]
    public static string Rename(string title)
    {
        Application.Current.MainWindow.Title = title;
        return Application.Current.MainWindow.Title;
    }
}
```

`GET /api/v1/invoke/actions` vypíše akce s typem každého parametru a s informací, zda je povinný. `POST /api/v1/invoke/actions/tip.rename` s tělem `{"args":["New title"]}` jednu z nich zavolá. Každé volání akce nejdřív potřebuje rezervaci (lease); viz [Rozhraní HTTP API](http-api.md#lease).

## Pořízení snímku {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Odpovědí je obrázek PNG hlavního okna i s jeho záhlavím.

## Ostatní frameworky uživatelského rozhraní {#other-ui-frameworks}

Program Windows Forms s OpenAvalon používá balíček `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Agent se spouští spolu s kontextem aplikace v metodě `Main` v souboru `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Soubor README každého balíčku obsahuje volání pro příslušný framework; balíčky pro Uno, MewUI a Jalium mají podobné.

Tuto stránku jsem vyzkoušel s verzí 0.4.1 v macOS s čipem Apple a s .NET 11: všechny kroky s programem WPF a stav, strom a snímek s ukázkou Notes pro Windows Forms. Windows, Linux a ostatní frameworky jsem nezkoušel.
