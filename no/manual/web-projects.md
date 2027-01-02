# Nettprosjekter

OpenDevelop oppretter, bygger og kjører prosjekttypene for ASP.NET Core i .NET SDK. Denne siden viser hva hver av dem gir deg, og hvordan du kjører den. Trinnene er de samme for alle, så de kommer først.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Din første nettside](walkthroughs/first-web-page.md), [Skriv en webapp med Blazor](walkthroughs/first-blazor-app.md), [Skriv et web-API](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Opprette, kjøre og stoppe {#create-run-and-stop}

1. Velg **Fil > Ny > Løsning**, søk etter malen (se [Prosjekttyper og språk](templates.md)), skriv inn et navn, kontroller plasseringen og velg **Opprett**.
2. Kontroller portene i `Properties/launchSettings.json`. Se [Angi portene](#set-the-ports).
3. Velg **Bygg > Bygg løsning**.
4. Velg **Feilsøking > Kjør uten feilsøker**. Appen starter med `dotnet`. Serveren skriver ut adressen den lytter på, for eksempel `Now listening on: http://localhost:5101`. Hvor den teksten vises i IDE-en, ble ikke kontrollert for denne siden.
5. Åpne den adressen i en nettleser. Hvis startprofilen i `launchSettings.json` har `"launchBrowser": true`, åpnes siden av seg selv så snart serveren svarer. **Feilsøking > Kjør** gjør også dette. Utviklerne av OpenDevelop har testet det; jeg prøvde det ikke. Nettleseren åpnes også når programmet ikke skriver noe mens det starter. For at serveren skal kjøre startsiden først, slik at et stoppunkt der stopper før nettleseren åpnes, merker du **Be om startsiden før nettleseren åpnes** på siden **Oppstart av ASP.NET Core** i prosjektalternativene. Det er av som standard.

For å stoppe ved et stoppunkt starter du med **Feilsøking > Kjør** i stedet. Se [Feilsøke en nettapp](#debug-a-web-app).

## Angi portene {#set-the-ports}

`Properties/launchSettings.json` inneholder adressene appen lytter på, én liste for hver profil (`http` og `https`). I versjonen som ble brukt for denne siden, kan et prosjekt opprettet i OpenDevelop få porten `0` i hver adresse:

```json
"applicationUrl": "http://localhost:0"
```

Appen stopper da ved start med meldingen «Dynamic port binding is not supported when binding to localhost». Dette ble sett med **ASP.NET Core Web API**. Se på filen i hvert nettprosjekt du oppretter, og bytt ut en `0` med et fast tall, for eksempel:

```json
"applicationUrl": "http://localhost:5100"
```

I profilen `https` har verdien to adresser, for eksempel `"https://localhost:7100;http://localhost:5100"`. Lagre filen før du kjører prosjektet. De andre prosjektene på denne siden ble kjørt med porter som var satt til faste tall på denne måten.

## Prosjekttypene {#the-project-types}

| Mal | Hva du får | Kjør den, deretter |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` som svarer på hver forespørsel med en tekst | `GET /` returnerer `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` med et endepunkt `/weatherforecast`, en `.http`-fil, et OpenAPI-dokument | `GET /weatherforecast` returnerer JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` med `.cshtml`-sider og `.cshtml.cs`-klassene deres | `GET /` returnerer Home-siden |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` og `Views/` | `GET /` returnerer Home-siden |
| **Blazor Web App** | `Components/` med `App.razor`, et oppsett og sider som `Counter.razor` | `GET /` returnerer siden til appen |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; kjører i nettleseren | `GET /` returnerer siden som laster inn appen |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` og `Services/GreeterService.cs` | svarer gRPC-klienter |
| **Worker Service** | `Program.cs` og `Worker.cs`; ingen nettside | logger en linje hvert sekund |

Hver av dem bygger og starter fra OpenDevelop. En del om hver følger, og deretter funksjonene de alle har felles.

### Web API {#web-api}

`Program.cs` tilordner `GET /weatherforecast`, som returnerer en liste med fem værvarsler som JSON. I miljøet Development leverer malen også et OpenAPI-dokument på `/openapi/v1.json`. Prosjektet har en `.http`-fil med en eksempelforespørsel.

### Razor Pages og MVC {#razor-pages-and-mvc}

Begge lager sider på serveren. Et Razor Pages-prosjekt har hver side som en `.cshtml`-fil med en `.cshtml.cs`-klasse ved siden av, og et felles oppsett i `Pages/Shared`. Et MVC-prosjekt har `HomeController` i `Controllers/` og én visning for hver handling i `Views/Home`.

### Blazor {#blazor}

En **Blazor Web App** gjengir komponentene sine, for eksempel `Counter.razor`, på serveren. En **Blazor WebAssembly Standalone App** har ingen egen serverkode: Nettleseren laster ned .NET-kjøretiden og kjører komponentene. I begge er en komponent en `.razor`-fil med markering og en `@code`-blokk. Redigeringsprogrammet behandler `.razor`-filer som Razor og `.razor.css`-filer som CSS.

### gRPC {#grpc}

Tjenesten er beskrevet i `Protos/greet.proto`, og `Services/GreeterService.cs` implementerer den. En vanlig forespørsel fra en nettleser til adressen til tjenesten får svaret `400 Bad Request`, fordi adressen snakker gRPC og ikke vanlig HTTP. Bruk en gRPC-klient for å kalle den. Ingen klient ble prøvd for denne siden.

### Worker Service {#worker-service}

En worker-tjeneste er et program som kjører i bakgrunnen og ikke har noen nettside. `Worker.cs` har en løkke som logger klokkeslettet én gang i sekundet, og `Program.cs` starter den. Kjør den med **Feilsøking > Kjør uten feilsøker**; logglinjene vises i konsollutdataene til programmet.

Vinduet for nytt prosjekt kan liste opp to maler med navnet **Worker Service**. Den ene kommer fra Microsofts identitetsmalpakke, hvis den pakken er installert i .NET SDK-en din, og er et eldre, annet prosjekt. Velg oppføringen med kortnavnet `worker`; vinduet viser kortnavnet under beskrivelsen av malen.

## Feilsøke en nettapp {#debug-a-web-app}

Sett et stoppunkt i koden som håndterer en forespørsel, for eksempel på en linje i behandleren for `/weatherforecast` i et Web API-prosjekt, og velg **Feilsøking > Kjør**. Når appen er oppe, sender du en forespørsel fra en nettleser eller fra `.http`-filen. Feilsøkeren stopper på linjen, og panelet **Lokale variabler** viser variablene i behandleren. I et Web API-prosjekt som ble prøvd, listet panelet opp `index` og `summaries`. Fortsett med kommandoene beskrevet i [Feilsøking](debugging.md).

Sidens egen kode feilsøkes i Chrome, Edge eller Chromium. Arc støttes ikke. For å bruke en annen Chromium-nettleser setter du variabelen `CHROME_PATH` til programmet før du starter OpenDevelop. Jeg har ikke prøvd dette.

Nettleseren starter med en ny, tom profil, så du er ikke logget på noe nettsted der. Edge åpnes som gjest, fordi den ellers logger på med jobbkontoen i Windows og synkroniserer dataene dine. OpenDevelop sletter profilen når feilsøkingen er ferdig. Jeg har lest dette i koden og har ikke prøvd det.

## Feilsøke i Firefox {#debug-in-firefox}

Tillegget **Firefox debugger**, fra [Ekstra tillegg](extra-addins.md), feilsøker en side i Firefox og i nettlesere som bygger på den. Det trenger [Node.js](https://nodejs.org/). Det er for en mappe som du har åpnet med `.vscode/launch.json`-filen. Legg til en konfigurasjon med `"type": "firefox"` og `"request": "launch"`, med `"file"` for en side på disk, eller `"url"` og `"webRoot"` for en side fra en server. Velg deretter **Feilsøking > Kjør**. En `attach`-konfigurasjon støttes ikke. Et stoppunkt i kode som kjører mens siden lastes, kan bli hoppet over første gang. Last inn siden på nytt.

På Ubuntu er Firefox en snap og kan ikke lese den midlertidige profilen. Feilsøkingen ender da med "connect ECONNREFUSED", og Firefox blir stående åpen. Sett `"tmpDir"` i konfigurasjonen til en mappe i arbeidsområdet ditt.

Utviklerne feilsøkte en side med et tidligere bygg på macOS med Zen. Jeg har ikke prøvd det.

## Redigere filene i et nettprosjekt {#editing-the-files-of-a-web-project}

Redigeringsprogrammet farger `.razor`-filer som Razor, `.razor.css`-filer som CSS og `.cs`-filer som C#. Kodefullføring inne i `.razor`- og `.cshtml`-filer og Hot Reload av en kjørende nettapp ble ikke prøvd for denne siden.

## Publisere {#publish}

Høyreklikk på nettprosjektet i panelet **Prosjekter** og velg **Publiser til mappe**. Kommandoen finnes for ASP.NET Core-prosjekter. Andre programmer har [**Publiser**](publishing.md) i stedet. Ifølge koden bak den spør den om en profil, en konfigurasjon og en utdatamappe (standard er `bin/Release/publish`), kjører `dotnet publish` og åpner mappen når det lykkes. Den kan lese `.pubxml`-profiler. Ingen publisering ble kjørt for denne siden. For andre mål, for eksempel beholdere eller skytjenester, kjører du `dotnet publish` med alternativene målet trenger, i [terminalen](terminal.md).

## Ikke dekket {#not-covered}

Andre nettmaler i vinduet for nytt prosjekt, for eksempel de med Microsoft-identitet, Angular eller React, ble ikke kjørt for denne siden.
