# A DevFlow hozzáadása az alkalmazásához

Ez a lap hozzáadja az ügynököt egy [OpenAvalon](../ui-framework/openavalon.md)-programhoz, és meghívja. A program a TipCalculator minta a [Program áttelepítése](../ui-framework/migrating.md) című lapról. Más felhasználóifelület-keretrendszerek esetén a lépések a csomagban és egyetlen kódsorban térnek el; lásd a lap végét.

## A csomag hozzáadása {#add-the-package}

A projekt mappájában:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Ehhez a laphoz a parancs a 0.4.1-es verziót adta hozzá.

## Az ügynök indítása {#start-the-agent}

Regisztrálja az ügynököt az alkalmazás indulásakor. Az `App.xaml.cs` fájlban:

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

Az `AgentOptions` a `Microsoft.Maui.DevFlow.Agent.Core` névtérben található, amelyet az ügynök csomagja az eredeti DevFlow projektből vesz át. Beállítások nélkül az ügynök a 9223-as porton figyel, ez az alapértelmezés az ügynök forráskódjában. Ha nem szeretné, hogy a kiadási összeállításban is legyen kiszolgáló, tartsa a regisztrációt csak hibakeresési célú kódban.

## Futtassa és kérdezze le {#run-it-and-ask}

Állítsa össze és futtassa a programot, majd egy másik parancsértelmezőben:

```bash
curl http://localhost:9500/api/v1/agent/status
```

A válasz egy JSON-dokumentum, amely megnevezi a keretrendszert, a verziót, a portot és a képességeket. Ennél a programnál a következőket adta: `"framework": "wpf"`, `"port": 9500` és `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

A fa felsorolja az ablakokat, alattuk pedig a vezérlőket az `id`, a `type`, a szöveg és a határok megadásával. A mintánál a `MainWindow` ablakot mutatta a `TextBlock`, `TextBox` és `Button` vezérlőivel. A későbbi kérésekben a vezérlő `id` értékét használja.

## Saját műveletek közzététele {#offer-your-own-actions}

A **művelet** egy statikus metódus, amelyet a `[DevFlowAction]` attribútummal jelöl meg. Az ügynök megtalálja és felsorolja. Tegye egy `[DevFlowUIThread]` attribútummal ellátott osztályba, hogy a hívás a felhasználói felület szálán fusson:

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

A `GET /api/v1/invoke/actions` felsorolja a műveleteket a típusukkal, és megadja, hogy az egyes paraméterek kötelezők-e. A `POST /api/v1/invoke/actions/tip.rename` kérés a `{"args":["New title"]}` törzzsel meghív egyet. Minden műveletíváshoz előbb bérlet (lease) szükséges; lásd: [A HTTP API](http-api.md#lease).

## Kép készítése {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

A válasz a főablak PNG-képe a címsorával együtt.

## Más felhasználóifelület-keretrendszerek {#other-ui-frameworks}

Az OpenAvalont használó Windows Forms-program a `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` csomagot használja. Az ügynök az alkalmazáskörnyezettel együtt indul, a `Program.cs` fájl `Main` metódusában:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Minden csomag README-fájlja tartalmazza a keretrendszeréhez tartozó hívást; az Uno, a MewUI és a Jalium csomagjaiban hasonló található.

Ezt a lapot a 0.4.1-es verzióval próbáltam ki Apple-chipes macOS-en, .NET 11-gyel: a WPF-programmal minden lépést, a Windows Forms Notes mintával pedig az állapotot, a fát és a képet. A Windowst, a Linuxot és a többi keretrendszert nem próbáltam ki.
