# Verkkoprojektit

OpenDevelop luo, koostaa ja suorittaa .NET SDK:n ASP.NET Core -projektityypit. Tämä sivu näyttää, mitä kukin antaa ja miten se suoritetaan. Vaiheet ovat kaikille samat, joten ne tulevat ensin.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen verkkosivusi](walkthroughs/first-web-page.md), [Kirjoita verkkosovellus Blazorilla](walkthroughs/first-blazor-app.md), [Kirjoita verkko-API](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Luo, suorita ja pysäytä {#create-run-and-stop}

1. Valitse **Tiedosto > Uusi > Ratkaisu**, etsi malli (katso [Projektityypit ja kielet](templates.md)), anna nimi, tarkista sijainti ja valitse **Luo**.
2. Tarkista portit tiedostossa `Properties/launchSettings.json`. Katso [Aseta portit](#set-the-ports).
3. Valitse **Koosta > Koosta ratkaisu**.
4. Valitse **Virheenkorjaus > Suorita ilman virheenkorjausta**. Sovellus käynnistyy komennolla `dotnet`. Palvelin tulostaa osoitteen, jota se kuuntelee, esimerkiksi `Now listening on: http://localhost:5101`. Sitä, missä tämä teksti näkyy IDE:ssä, ei tarkistettu tätä sivua varten.
5. Avaa osoite selaimessa. Jos `launchSettings.json`-tiedoston käynnistysprofiilissa on `"launchBrowser": true`, sivu avautuu itsestään heti, kun palvelin vastaa. Myös **Virheenkorjaus > Suorita** tekee näin. OpenDevelopin kehittäjät testasivat tämän; en kokeillut sitä. Selain avautuu myös, kun ohjelma ei kirjoita mitään käynnistyessään. Jos haluat palvelimen suorittavan aloitussivun ensin, jotta siinä oleva keskeytyskohta pysäyttää ennen selaimen avaamista, valitse projektin asetusten **ASP.NET Core -käynnistys** -sivulta **Pyydä aloitussivu ennen selaimen avaamista**. Se on oletuksena pois päältä.

Pysähtyäksesi keskeytyskohtaan käynnistä sen sijaan komennolla **Virheenkorjaus > Suorita**. Katso [Tee virheenkorjaus verkkosovellukselle](#debug-a-web-app).

## Aseta portit {#set-the-ports}

`Properties/launchSettings.json` sisältää osoitteet, joita sovellus kuuntelee, yhden luettelon kutakin profiilia (`http` ja `https`) kohti. Tällä sivulla käytetyssä versiossa OpenDevelopissa luotu projekti voi saada portin `0` jokaiseen osoitteeseen:

```json
"applicationUrl": "http://localhost:0"
```

Sovellus pysähtyy silloin käynnistyessä viestiin "Dynamic port binding is not supported when binding to localhost". Tämä nähtiin **ASP.NET Core Web API** -mallilla. Katso tiedostoa jokaisessa luomassasi verkkoprojektissa ja korvaa `0` kiinteällä numerolla, esimerkiksi:

```json
"applicationUrl": "http://localhost:5100"
```

`https`-profiilissa arvossa on kaksi osoitetta, esimerkiksi `"https://localhost:7100;http://localhost:5100"`. Tallenna tiedosto ennen projektin suorittamista. Tämän sivun muut projektit suoritettiin porteilla, jotka asetettiin näin kiinteiksi numeroiksi.

## Projektityypit {#the-project-types}

| Malli | Mitä saat | Suorita se, sitten |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs`, joka vastaa jokaiseen pyyntöön tekstillä | `GET /` palauttaa `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs`, jossa on `/weatherforecast`-päätepiste, `.http`-tiedosto, OpenAPI-asiakirja | `GET /weatherforecast` palauttaa JSON:ia |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/`, jossa on `.cshtml`-sivut ja niiden `.cshtml.cs`-luokat | `GET /` palauttaa aloitussivun |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` ja `Views/` | `GET /` palauttaa aloitussivun |
| **Blazor Web App** | `Components/`, jossa on `App.razor`, asettelu ja sivuja, kuten `Counter.razor` | `GET /` palauttaa sovelluksen sivun |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; toimii selaimessa | `GET /` palauttaa sivun, joka lataa sovelluksen |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` ja `Services/GreeterService.cs` | vastaa gRPC-asiakkaille |
| **Worker Service** | `Program.cs` ja `Worker.cs`; ei verkkosivua | kirjaa rivin lokiin joka sekunti |

Jokainen niistä koostuu ja käynnistyy OpenDevelopista. Kullekin on alla oma osio ja sitten kaikille yhteiset ominaisuudet.

### Web API {#web-api}

`Program.cs` liittää `GET /weatherforecast` -reitin, joka palauttaa viiden ennusteen luettelon JSON:na. Development-ympäristössä malli tarjoaa myös OpenAPI-asiakirjan osoitteessa `/openapi/v1.json`. Projektissa on `.http`-tiedosto, jossa on esimerkkipyyntö.

### Razor Pages ja MVC {#razor-pages-and-mvc}

Molemmat tuottavat sivut palvelimella. Razor Pages -projekti säilyttää jokaisen sivun `.cshtml`-tiedostona, jonka vieressä on `.cshtml.cs`-luokka, ja jaetun asettelun kansiossa `Pages/Shared`. MVC-projektissa on `HomeController` kansiossa `Controllers/` ja yksi näkymä kutakin toimintoa kohti kansiossa `Views/Home`.

### Blazor {#blazor}

**Blazor Web App** hahmontaa komponenttinsa, kuten `Counter.razor`, palvelimella. **Blazor WebAssembly Standalone App** -sovelluksella ei ole omaa palvelinkoodia: selain lataa .NET-suoritusympäristön ja suorittaa komponentit. Molemmissa komponentti on `.razor`-tiedosto, jossa on merkintäkoodia ja `@code`-lohko. Editori käsittelee `.razor`-tiedostoja Razorina ja `.razor.css`-tiedostoja CSS:nä.

### gRPC {#grpc}

Palvelu kuvataan tiedostossa `Protos/greet.proto`, ja `Services/GreeterService.cs` toteuttaa sen. Selaimen tavallinen pyyntö palvelun osoitteeseen saa vastauksen `400 Bad Request`, koska osoite puhuu gRPC:tä eikä tavallista HTTP:tä. Kutsu sitä gRPC-asiakkaalla. Tätä sivua varten ei kokeiltu yhtään asiakasta.

### Worker Service {#worker-service}

Worker-palvelu on ohjelma, joka toimii taustalla ja jolla ei ole verkkosivua. `Worker.cs` sisältää silmukan, joka kirjaa ajan lokiin kerran sekunnissa, ja `Program.cs` käynnistää sen. Suorita se komennolla **Virheenkorjaus > Suorita ilman virheenkorjausta**; lokirivit näkyvät ohjelman konsolitulosteessa.

Uusi projekti -ikkuna voi luetella kaksi **Worker Service** -nimistä mallia. Toinen niistä tulee Microsoftin identiteettimallipaketista, jos paketti on asennettu .NET SDK:hosi, ja on vanhempi, erilainen projekti. Valitse kohta, jonka lyhyt nimi on `worker`; ikkuna näyttää lyhyen nimen mallin kuvauksen alla.

## Tee virheenkorjaus verkkosovellukselle {#debug-a-web-app}

Aseta keskeytyskohta koodiin, joka käsittelee pyynnön, esimerkiksi riville Web API -projektin `/weatherforecast`-käsittelijässä, ja valitse **Virheenkorjaus > Suorita**. Kun sovellus on käynnissä, lähetä pyyntö selaimesta tai `.http`-tiedostosta. Virheenkorjain pysähtyy riville, ja **Paikalliset muuttujat** -paneeli näyttää käsittelijän muuttujat. Kokeillussa Web API -projektissa paneeli luetteli `index`- ja `summaries`-muuttujat. Jatka sivulla [Virheenkorjaus](debugging.md) kuvatuilla komennoilla.

Sivun oman koodin virheenkorjaus tehdään Chromessa, Edgessä tai Chromiumissa. Arcia ei tueta. Jos haluat käyttää toista Chromium-selainta, aseta muuttujaan `CHROME_PATH` sen ohjelma ennen kuin käynnistät OpenDevelopin. En ole kokeillut tätä.

Selain käynnistyy uudella, tyhjällä profiililla, joten et ole kirjautunut siinä mihinkään sivustoon. Edge avautuu vierastilassa, koska muuten se kirjautuu Windowsin työtilillä ja synkronoi tietosi. OpenDevelop poistaa profiilin, kun virheenkorjaus päättyy. Luin tämän koodista enkä ole kokeillut sitä.

## Virheenkorjaus Firefoxissa {#debug-in-firefox}

Apuohjelma **Firefox debugger**, joka löytyy kohdasta [Ylimääräiset apuohjelmat](extra-addins.md), korjaa sivun virheitä Firefoxissa ja siihen perustuvissa selaimissa. Se tarvitsee [Node.js](https://nodejs.org/):n. Se on tarkoitettu kansiolle, jonka avasit sen `.vscode/launch.json`-tiedoston kanssa. Lisää kokoonpano, jossa on `"type": "firefox"` ja `"request": "launch"`, sekä `"file"` levyllä olevalle sivulle tai `"url"` ja `"webRoot"` palvelimelta tulevalle sivulle. Valitse sitten **Virheenkorjaus > Suorita**. `attach`-kokoonpanoa ei tueta. Keskeytyskohta koodissa, joka suoritetaan sivun latautuessa, voi jäädä ensimmäisellä kerralla huomaamatta. Lataa sivu uudelleen.

Ubuntussa Firefox on snap-paketti eikä voi lukea väliaikaista profiilia. Virheenkorjaus päättyy silloin viestiin "connect ECONNREFUSED" ja Firefox jää auki. Aseta kokoonpanon `"tmpDir"` työtilassasi olevaan kansioon.

Kehittäjät korjasivat sivun virheitä aiemmalla koonnilla macOS:ssä Zen-selaimella. En ole kokeillut sitä.

## Verkkoprojektin tiedostojen muokkaaminen {#editing-the-files-of-a-web-project}

Editori värittää `.razor`-tiedostot Razorina, `.razor.css`-tiedostot CSS:nä ja `.cs`-tiedostot C#:na. Koodin täydennystä `.razor`- ja `.cshtml`-tiedostoissa sekä käynnissä olevan verkkosovelluksen Hot Reloadia ei kokeiltu tätä sivua varten.

## Julkaise {#publish}

Napsauta **Projektit**-paneelissa verkkoprojektia hiiren kakkospainikkeella ja valitse **Julkaise kansioon...**. Komento on ASP.NET Core -projekteille. Muilla ohjelmilla on sen sijaan [**Julkaise…**](publishing.md). Sen takana olevan koodin mukaan se kysyy profiilin, kokoonpanon ja tulostekansion (oletus on `bin/Release/publish`), suorittaa `dotnet publish` -komennon ja avaa kansion, kun se onnistuu. Se osaa lukea `.pubxml`-profiileja. Julkaisua ei suoritettu tätä sivua varten. Muita kohteita, kuten säiliöitä tai pilvipalveluja, varten suorita [Terminaalissa](terminal.md) `dotnet publish` kohteen tarvitsemilla asetuksilla.

## Ei käsitelty {#not-covered}

Uusi projekti -ikkunan muita verkkomalleja, esimerkiksi Microsoftin identiteettiä, Angularia tai Reactia käyttäviä, ei suoritettu tätä sivua varten.
