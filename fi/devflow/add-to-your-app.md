# Lisää DevFlow sovellukseesi

Tällä sivulla agentti lisätään [OpenAvalon](../ui-framework/openavalon.md)-ohjelmaan ja sitä kutsutaan. Ohjelma on TipCalculator-esimerkki sivulta [Ohjelman siirtäminen](../ui-framework/migrating.md). Muilla käyttöliittymäkehyksillä vaiheet eroavat paketin ja yhden koodirivin osalta; katso tämän sivun loppu.

## Lisää paketti {#add-the-package}

Projektin kansiossa:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Tätä sivua varten komento lisäsi version 0.4.1.

## Käynnistä agentti {#start-the-agent}

Rekisteröi agentti, kun sovellus käynnistyy. Tiedostossa `App.xaml.cs`:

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

`AgentOptions` on nimiavaruudessa `Microsoft.Maui.DevFlow.Agent.Core`, jonka agenttipaketti ottaa alkuperäisestä DevFlow-projektista. Ilman asetuksia agentti kuuntelee porttia 9223, joka on oletus agentin lähdekoodissa. Pidä rekisteröinti vain virheenkorjauskäännöksen koodissa, jos et halua palvelinta julkaisukoontiin.

## Suorita ohjelma ja kysy {#run-it-and-ask}

Koosta ja suorita ohjelma ja anna sitten toisessa komentotulkissa:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Vastaus on JSON-asiakirja, joka kertoo kehyksen, version, portin ja ominaisuudet. Tälle ohjelmalle se ilmoitti `"framework": "wpf"`, `"port": 9500` ja `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Puu luettelee ikkunat ja niiden alla ohjausobjektit sekä niiden `id`:n, `type`:n, tekstin ja rajat. Esimerkissä se näytti `MainWindow`-ikkunan ja sen `TextBlock`-, `TextBox`- ja `Button`-ohjausobjektit. Käytä ohjausobjektin `id`:tä myöhemmissä pyynnöissä.

## Tarjoa omia toimintoja {#offer-your-own-actions}

**Toiminto** on staattinen metodi, jonka merkitset määritteellä `[DevFlowAction]`. Agentti löytää sen ja luettelee sen. Sijoita se luokkaan, jossa on `[DevFlowUIThread]`, jotta kutsu suoritetaan käyttöliittymäsäikeessä:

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

`GET /api/v1/invoke/actions` luettelee toiminnot sekä kunkin parametrin tyypin ja sen, onko parametri pakollinen. `POST /api/v1/invoke/actions/tip.rename` rungolla `{"args":["New title"]}` kutsuu yhtä toimintoa. Jokainen toiminnon kutsu vaatii ensin varauksen; katso [HTTP-rajapinta](http-api.md#lease).

## Ota kuva {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Vastaus on PNG-kuva pääikkunasta otsikkoriveineen.

## Muut käyttöliittymäkehykset {#other-ui-frameworks}

OpenAvalonia käyttävä Windows Forms -ohjelma käyttää pakettia `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Agentti käynnistetään sovelluskontekstin kanssa tiedoston `Program.cs` metodissa `Main`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Kunkin paketin README-tiedostossa on sen kehyksen kutsu; Unon, MewUI:n ja Jaliumin paketeissa se on samankaltainen.

Kokeilin tätä sivua versiolla 0.4.1 macOS:ssä Apple-sirulla ja .NET 11:llä: kaikki vaiheet WPF-ohjelmalla sekä tilan, puun ja kuvan Windows Formsin Notes-esimerkillä. En kokeillut Windowsia, Linuxia enkä muita kehyksiä.
