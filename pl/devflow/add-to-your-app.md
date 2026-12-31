# Dodawanie DevFlow do aplikacji

Ta strona dodaje agenta do programu [OpenAvalon](../ui-framework/openavalon.md) i wywołuje go. Programem jest przykład TipCalculator ze strony [Migracja programu](../ui-framework/migrating.md). W przypadku innych platform interfejsu użytkownika kroki różnią się pakietem i jednym wierszem kodu; zobacz koniec tej strony.

## Dodawanie pakietu {#add-the-package}

W folderze projektu:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Na potrzeby tej strony polecenie dodało wersję 0.4.1.

## Uruchamianie agenta {#start-the-agent}

Zarejestruj agenta przy uruchamianiu aplikacji. W pliku `App.xaml.cs`:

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

`AgentOptions` znajduje się w przestrzeni nazw `Microsoft.Maui.DevFlow.Agent.Core`, którą pakiet agenta bierze z projektu DevFlow, z którego się wywodzi. Bez opcji agent nasłuchuje na porcie 9223, który jest wartością domyślną w kodzie źródłowym agenta. Jeśli nie chcesz mieć serwera w kompilacji wydaniowej, pozostaw rejestrację w kodzie przeznaczonym tylko do debugowania.

## Uruchom i zapytaj {#run-it-and-ask}

Zbuduj i uruchom program, a następnie w innej powłoce:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Odpowiedzią jest dokument JSON, który podaje platformę, wersję, port i możliwości. Dla tego programu zawierał `"framework": "wpf"`, `"port": 9500` i `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Drzewo zawiera listę okien, a pod nimi kontrolki z `id`, `type`, tekstem i granicami. Dla przykładu pokazało `MainWindow` z jego kontrolkami `TextBlock`, `TextBox` i `Button`. W kolejnych żądaniach używaj `id` kontrolki.

## Udostępnianie własnych akcji {#offer-your-own-actions}

**Akcja** to metoda statyczna oznaczona atrybutem `[DevFlowAction]`. Agent ją znajduje i umieszcza na liście. Umieść ją w klasie z atrybutem `[DevFlowUIThread]`, aby wywołanie było wykonywane w wątku interfejsu użytkownika:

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

`GET /api/v1/invoke/actions` zwraca listę akcji z typem i informacją, czy każdy parametr jest wymagany. `POST /api/v1/invoke/actions/tip.rename` z treścią `{"args":["New title"]}` wywołuje jedną z nich. Każde wywołanie akcji wymaga najpierw dzierżawy; zobacz [Interfejs API HTTP](http-api.md#lease).

## Robienie zdjęcia okna {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Odpowiedzią jest obraz PNG okna głównego wraz z paskiem tytułu.

## Inne platformy interfejsu użytkownika {#other-ui-frameworks}

Program Windows Forms z OpenAvalon używa pakietu `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Agent uruchamia się z kontekstem aplikacji w metodzie `Main` pliku `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Plik README każdego pakietu zawiera wywołanie dla jego platformy; pakiety dla Uno, MewUI i Jalium mają podobne.

Wypróbowałem tę stronę z wersją 0.4.1 w systemie macOS z procesorem Apple silicon i .NET 11: wszystkie kroki z programem WPF oraz stan, drzewo i obraz z przykładem Notes dla Windows Forms. Nie wypróbowałem systemów Windows i Linux ani pozostałych platform.
