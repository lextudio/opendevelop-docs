# Webprojecten

OpenDevelop maakt, bouwt en voert de ASP.NET Core-projecttypen van de .NET SDK uit. Deze pagina toont wat elk u geeft en hoe u het uitvoert. De stappen zijn voor alle gelijk, dus die komen eerst.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste webpagina](walkthroughs/first-web-page.md), [Een webapp schrijven met Blazor](walkthroughs/first-blazor-app.md), [Een web-API schrijven](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Maken, uitvoeren en stoppen {#create-run-and-stop}

1. Kies **Bestand > Nieuw > Oplossing**, zoek het sjabloon (zie [Projecttypen en talen](templates.md)), voer een naam in, controleer de locatie en kies **Maken**.
2. Controleer de poorten in `Properties/launchSettings.json`. Zie [De poorten instellen](#set-the-ports).
3. Kies **Bouwen > Oplossing bouwen**.
4. Kies **Foutopsporing > Uitvoeren zonder foutopsporing**. De app start met `dotnet`. De server drukt het adres af waarop hij luistert, bijvoorbeeld `Now listening on: http://localhost:5101`. Waar die tekst in de IDE verschijnt, is voor deze pagina niet gecontroleerd.
5. Open dat adres in een browser. Als het startprofiel in `launchSettings.json` `"launchBrowser": true` heeft, wordt de pagina vanzelf geopend zodra de server antwoordt. **Foutopsporing > Uitvoeren** doet dat ook. De ontwikkelaars van OpenDevelop hebben dit getest; ik heb het niet uitgeprobeerd. De browser wordt ook geopend wanneer het programma tijdens het starten niets schrijft. Om de server eerst de startpagina te laten uitvoeren, zodat een onderbrekingspunt daar stopt voordat de browser wordt geopend, selecteert u **De startpagina opvragen voordat de browser wordt geopend** op de pagina **ASP.NET Core-start** van de projectopties. Dit is standaard uit.

Start met **Foutopsporing > Uitvoeren** in plaats daarvan om op een onderbrekingspunt te stoppen. Zie [Een web-app debuggen](#debug-a-web-app).

## De poorten instellen {#set-the-ports}

`Properties/launchSettings.json` bevat de adressen waarop de app luistert, één lijst per profiel (`http` en `https`). In de versie die voor deze pagina is gebruikt, kan een in OpenDevelop gemaakt project de poort `0` in elk adres krijgen:

```json
"applicationUrl": "http://localhost:0"
```

De app stopt dan bij het starten met het bericht "Dynamic port binding is not supported when binding to localhost". Dit is gezien bij **ASP.NET Core Web API**. Kijk in het bestand van elk webproject dat u maakt en vervang een `0` door een vast nummer, bijvoorbeeld:

```json
"applicationUrl": "http://localhost:5100"
```

In het profiel `https` heeft de waarde twee adressen, bijvoorbeeld `"https://localhost:7100;http://localhost:5100"`. Sla het bestand op voordat u het project uitvoert. De andere projecten op deze pagina zijn uitgevoerd met poorten die op deze manier op vaste nummers waren ingesteld.

## De projecttypen {#the-project-types}

| Sjabloon | Wat u krijgt | Voer het uit, dan |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` dat elk verzoek met een tekst beantwoordt | `GET /` retourneert `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` met een eindpunt `/weatherforecast`, een `.http`-bestand, een OpenAPI-document | `GET /weatherforecast` retourneert JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` met `.cshtml`-pagina’s en hun `.cshtml.cs`-klassen | `GET /` retourneert de startpagina |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` en `Views/` | `GET /` retourneert de startpagina |
| **Blazor Web App** | `Components/` met `App.razor`, een layout en pagina’s zoals `Counter.razor` | `GET /` retourneert de pagina van de app |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; draait in de browser | `GET /` retourneert de pagina die de app laadt |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` en `Services/GreeterService.cs` | antwoordt gRPC-clients |
| **Worker Service** | `Program.cs` en `Worker.cs`; geen webpagina | logt elke seconde een regel |

Elk ervan bouwt en start vanuit OpenDevelop. Hieronder volgt een sectie voor elk, en daarna de functies die ze allemaal delen.

### Web API {#web-api}

`Program.cs` koppelt `GET /weatherforecast`, dat een lijst van vijf voorspellingen als JSON retourneert. In de omgeving Development levert het sjabloon ook een OpenAPI-document op `/openapi/v1.json`. Het project heeft een `.http`-bestand met een voorbeeldverzoek.

### Razor Pages en MVC {#razor-pages-and-mvc}

Beide maken pagina’s op de server. Een Razor Pages-project bewaart elke pagina als een `.cshtml`-bestand met een `.cshtml.cs`-klasse ernaast, en een gedeelde layout in `Pages/Shared`. Een MVC-project heeft `HomeController` in `Controllers/` en één weergave voor elke actie in `Views/Home`.

### Blazor {#blazor}

Een **Blazor Web App** rendert zijn componenten, zoals `Counter.razor`, op de server. Een **Blazor WebAssembly Standalone App** heeft geen eigen servercode: de browser downloadt de .NET-runtime en voert de componenten uit. In beide is een component een `.razor`-bestand met markup en een `@code`-blok. De editor behandelt `.razor`-bestanden als Razor en `.razor.css`-bestanden als CSS.

### gRPC {#grpc}

De service wordt beschreven in `Protos/greet.proto`, en `Services/GreeterService.cs` implementeert haar. Een gewoon verzoek van een browser naar het adres van de service krijgt het antwoord `400 Bad Request`, omdat het adres gRPC spreekt en geen gewoon HTTP. Gebruik een gRPC-client om haar aan te roepen. Voor deze pagina is geen client uitgeprobeerd.

### Worker Service {#worker-service}

Een worker service is een programma dat op de achtergrond draait en geen webpagina heeft. `Worker.cs` bevat een lus die eenmaal per seconde de tijd logt, en `Program.cs` start haar. Voer haar uit met **Foutopsporing > Uitvoeren zonder foutopsporing**; de logregels verschijnen in de console-uitvoer van het programma.

Het venster New Project kan twee sjablonen met de naam **Worker Service** vermelden. Een ervan komt uit het pakket met Microsoft-identiteitssjablonen, als dat pakket in uw .NET SDK is geïnstalleerd, en is een ouder, ander project. Selecteer de vermelding met de korte naam `worker`; het venster toont de korte naam onder de beschrijving van het sjabloon.

## Een web-app debuggen {#debug-a-web-app}

Zet een onderbrekingspunt in de code die een verzoek afhandelt, bijvoorbeeld op een regel in de handler `/weatherforecast` van een Web API-project, en kies **Foutopsporing > Uitvoeren**. Wanneer de app draait, stuurt u een verzoek vanuit een browser of vanuit het `.http`-bestand. De debugger stopt op de regel en het venster **Lokale variabelen** toont de variabelen van de handler. In een uitgeprobeerd Web API-project toonde het venster `index` en `summaries`. Ga verder met de opdrachten die in [Foutopsporing](debugging.md) worden beschreven.

De eigen code van de pagina wordt gedebugd in Chrome, Edge of Chromium. Arc wordt niet ondersteund. Stel de variabele `CHROME_PATH` in op het programma van een andere Chromium-browser voordat u OpenDevelop start om die te gebruiken. Ik heb dit niet uitgeprobeerd.

De browser start met een nieuw, leeg profiel, dus u bent daar bij geen enkele site aangemeld. Edge wordt als gast geopend, omdat het anders aanmeldt met het werkaccount van Windows en uw gegevens synchroniseert. OpenDevelop verwijdert het profiel wanneer de foutopsporing eindigt. Ik heb dit in de code gelezen en niet uitgeprobeerd.

## Foutopsporing in Firefox {#debug-in-firefox}

De invoegtoepassing **Firefox debugger**, uit [Extra invoegtoepassingen](extra-addins.md), spoort fouten op in een pagina in Firefox en in browsers die daarop zijn gebouwd. Ze heeft [Node.js](https://nodejs.org/) nodig. Ze is bedoeld voor een map die u hebt geopend met het bestand `.vscode/launch.json`. Voeg een configuratie toe met `"type": "firefox"` en `"request": "launch"`, met `"file"` voor een pagina op schijf, of `"url"` en `"webRoot"` voor een pagina van een server. Kies daarna **Foutopsporing > Uitvoeren**. Een `attach`-configuratie wordt niet ondersteund. Een onderbrekingspunt in code die wordt uitgevoerd terwijl de pagina laadt, kan de eerste keer worden gemist. Laad de pagina opnieuw.

Onder Ubuntu is Firefox een snap en kan het het tijdelijke profiel niet lezen. Foutopsporing eindigt dan met "connect ECONNREFUSED" en Firefox blijft open. Stel `"tmpDir"` in de configuratie in op een map in uw werkruimte.

De ontwikkelaars hebben met een eerdere build op macOS met Zen fouten in een pagina opgespoord. Ik heb het niet geprobeerd.

## De bestanden van een webproject bewerken {#editing-the-files-of-a-web-project}

De editor kleurt `.razor`-bestanden als Razor, `.razor.css`-bestanden als CSS en `.cs`-bestanden als C#. Codeaanvulling in `.razor`- en `.cshtml`-bestanden en Hot Reload van een draaiende web-app zijn voor deze pagina niet uitgeprobeerd.

## Publiceren {#publish}

Klik in het venster **Projecten** met de rechtermuisknop op het webproject en kies **Publiceren naar map...**. De opdracht is er voor ASP.NET Core-projecten. Andere programma’s hebben in plaats daarvan [**Publiceren…**](publishing.md). Volgens de code erachter vraagt ze om een profiel, een configuratie en een uitvoermap (standaard `bin/Release/publish`), voert ze `dotnet publish` uit en opent ze de map als dat slaagt. Ze kan `.pubxml`-profielen lezen. Een publicatie is voor deze pagina niet uitgevoerd. Voor andere doelen, zoals containers of clouddiensten, voert u `dotnet publish` met de opties die het doel nodig heeft uit in de [Terminal](terminal.md).

## Niet behandeld {#not-covered}

Andere websjablonen in het venster New Project, bijvoorbeeld die met Microsoft-identiteit, Angular of React, zijn voor deze pagina niet uitgevoerd.
