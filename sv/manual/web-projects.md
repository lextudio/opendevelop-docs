# Webbprojekt

OpenDevelop skapar, bygger och kör ASP.NET Core-projekttyperna i .NET SDK. Den här sidan visar vad var och en ger dig och hur du kör den. Stegen är desamma för alla, så de kommer först.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Din första webbsida](walkthroughs/first-web-page.md), [Skriv en webbapp med Blazor](walkthroughs/first-blazor-app.md), [Skriv ett webb-API](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Skapa, kör och stoppa {#create-run-and-stop}

1. Välj **Arkiv > Nytt > Lösning**, sök efter mallen (se [Projekttyper och språk](templates.md)), ange ett namn, kontrollera platsen och välj **Skapa**.
2. Kontrollera portarna i `Properties/launchSettings.json`. Se [Ange portarna](#set-the-ports).
3. Välj **Bygg > Bygg lösning**.
4. Välj **Felsök > Kör utan felsökare**. Appen startar med `dotnet`. Servern skriver ut adressen som den lyssnar på, till exempel `Now listening on: http://localhost:5101`. Var den texten visas i utvecklingsmiljön har inte kontrollerats för den här sidan.
5. Öppna adressen i en webbläsare. Om startprofilen i `launchSettings.json` har `"launchBrowser": true` öppnas sidan av sig själv så fort servern svarar. **Felsök > Kör** gör också detta. OpenDevelops utvecklare har provat det; jag har inte provat det. Webbläsaren öppnas även när programmet inte skriver något medan det startar. För att låta servern köra startsidan först, så att en brytpunkt där stoppar innan webbläsaren öppnas, markerar du **Begär startsidan innan webbläsaren öppnas** på sidan **ASP.NET Core Launch** i projektalternativen. Det är avstängt som standard.

För att stanna vid en brytpunkt startar du i stället med **Felsök > Kör**. Se [Felsök en webbapp](#debug-a-web-app).

## Ange portarna {#set-the-ports}

`Properties/launchSettings.json` innehåller adresserna som appen lyssnar på, en lista för varje profil (`http` och `https`). I den version som användes för den här sidan kan ett projekt skapat i OpenDevelop få porten `0` i varje adress:

```json
"applicationUrl": "http://localhost:0"
```

Appen stannar då vid start med meddelandet ”Dynamic port binding is not supported when binding to localhost”. Detta sågs med **ASP.NET Core Web API**. Titta på filen i varje webbprojekt som du skapar och ersätt en `0` med ett fast nummer, till exempel:

```json
"applicationUrl": "http://localhost:5100"
```

I profilen `https` har värdet två adresser, till exempel `"https://localhost:7100;http://localhost:5100"`. Spara filen innan du kör projektet. De andra projekten på den här sidan kördes med portar som hade satts till fasta nummer på det sättet.

## Projekttyperna {#the-project-types}

| Mall | Vad du får | Kör den, sedan |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` som besvarar varje begäran med en text | `GET /` returnerar `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` med en slutpunkt `/weatherforecast`, en `.http`-fil, ett OpenAPI-dokument | `GET /weatherforecast` returnerar JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` med `.cshtml`-sidor och deras `.cshtml.cs`-klasser | `GET /` returnerar startsidan |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` och `Views/` | `GET /` returnerar startsidan |
| **Blazor Web App** | `Components/` med `App.razor`, en layout och sidor som `Counter.razor` | `GET /` returnerar appens sida |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; körs i webbläsaren | `GET /` returnerar sidan som läser in appen |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` och `Services/GreeterService.cs` | svarar gRPC-klienter |
| **Worker Service** | `Program.cs` och `Worker.cs`; ingen webbsida | loggar en rad varje sekund |

Var och en av dem byggs och startar från OpenDevelop. Ett avsnitt för var och en följer, sedan de funktioner som alla delar.

### Web API {#web-api}

`Program.cs` mappar `GET /weatherforecast`, som returnerar en lista med fem prognoser som JSON. I miljön Development tillhandahåller mallen även ett OpenAPI-dokument på `/openapi/v1.json`. Projektet har en `.http`-fil med en exempelbegäran.

### Razor Pages och MVC {#razor-pages-and-mvc}

Båda skapar sidor på servern. Ett Razor Pages-projekt förvarar varje sida som en `.cshtml`-fil med en `.cshtml.cs`-klass bredvid, och en delad layout i `Pages/Shared`. Ett MVC-projekt har `HomeController` i `Controllers/` och en vy för varje åtgärd i `Views/Home`.

### Blazor {#blazor}

En **Blazor Web App** renderar sina komponenter, till exempel `Counter.razor`, på servern. En **Blazor WebAssembly Standalone App** har ingen egen serverkod: webbläsaren laddar ned .NET-körmiljön och kör komponenterna. I båda är en komponent en `.razor`-fil med markering och ett `@code`-block. Redigeraren behandlar `.razor`-filer som Razor och `.razor.css`-filer som CSS.

### gRPC {#grpc}

Tjänsten beskrivs i `Protos/greet.proto`, och `Services/GreeterService.cs` implementerar den. En vanlig begäran från en webbläsare till tjänstens adress får svaret `400 Bad Request`, eftersom adressen talar gRPC och inte vanlig HTTP. Använd en gRPC-klient för att anropa den. Ingen klient provades för den här sidan.

### Worker Service {#worker-service}

En worker-tjänst är ett program som körs i bakgrunden och inte har någon webbsida. `Worker.cs` har en slinga som loggar tiden en gång i sekunden, och `Program.cs` startar den. Kör den med **Felsök > Kör utan felsökare**; loggraderna visas i programmets konsolutdata.

Fönstret Nytt projekt kan lista två mallar med namnet **Worker Service**. En av dem kommer från Microsofts mallpaket för identitet, om det paketet är installerat i ditt .NET SDK, och är ett äldre, annorlunda projekt. Välj posten vars kortnamn är `worker`; fönstret visar kortnamnet under mallens beskrivning.

## Felsök en webbapp {#debug-a-web-app}

Sätt en brytpunkt i koden som hanterar en begäran, till exempel på en rad i hanteraren för `/weatherforecast` i ett Web API-projekt, och välj **Felsök > Kör**. När appen är uppe skickar du en begäran från en webbläsare eller från `.http`-filen. Felsökaren stannar på raden och panelen **Lokala variabler** visar hanterarens variabler. I ett Web API-projekt som provades listade panelen `index` och `summaries`. Fortsätt med kommandona som beskrivs i [Felsökning](debugging.md).

Sidans egen kod felsöks i Chrome, Edge eller Chromium. Arc stöds inte. För att använda en annan Chromium-webbläsare sätter du variabeln `CHROME_PATH` till dess program innan du startar OpenDevelop. Jag har inte provat detta.

Webbläsaren startar med en ny, tom profil, så du är inte inloggad på någon webbplats i den. Edge öppnas som gäst, eftersom den annars loggar in med Windows arbetskonto och synkroniserar dina data. OpenDevelop tar bort profilen när felsökningen avslutas. Jag har läst detta i koden och inte provat det.

## Felsöka i Firefox {#debug-in-firefox}

Tillägget **Firefox debugger**, från [Extra tillägg](extra-addins.md), felsöker en sida i Firefox och i webbläsare som bygger på den. Det behöver [Node.js](https://nodejs.org/). Det är för en mapp som du öppnade med dess `.vscode/launch.json`-fil. Lägg till en konfiguration med `"type": "firefox"` och `"request": "launch"`, med `"file"` för en sida på disken, eller `"url"` och `"webRoot"` för en sida från en server. Välj sedan **Felsök > Kör**. En `attach`-konfiguration stöds inte. En brytpunkt i kod som körs medan sidan läses in kan missas första gången. Läs in sidan igen.

På Ubuntu är Firefox en snap och kan inte läsa den tillfälliga profilen. Felsökningen slutar då med "connect ECONNREFUSED" och Firefox förblir öppet. Ange `"tmpDir"` i konfigurationen till en mapp i din arbetsyta.

Utvecklarna felsökte en sida med ett tidigare bygge på macOS med Zen. Jag har inte provat det.

## Redigera filerna i ett webbprojekt {#editing-the-files-of-a-web-project}

Redigeraren färgar `.razor`-filer som Razor, `.razor.css`-filer som CSS och `.cs`-filer som C#. Kodkomplettering inuti `.razor`- och `.cshtml`-filer och Hot Reload av en webbapp som körs har inte provats för den här sidan.

## Publicera {#publish}

Högerklicka på webbprojektet i panelen **Projekt** och välj **Publicera till mapp...**. Kommandot finns för ASP.NET Core-projekt. Andra program har i stället [**Publicera…**](publishing.md). Enligt koden bakom det frågar det efter en profil, en konfiguration och en utdatamapp (standard är `bin/Release/publish`), kör `dotnet publish` och öppnar mappen när det lyckas. Det kan läsa `.pubxml`-profiler. Ingen publicering kördes för den här sidan. För andra mål, till exempel behållare eller molntjänster, kör du `dotnet publish` med de alternativ som målet kräver i [terminalen](terminal.md).

## Inte behandlat {#not-covered}

Andra webbmallar i fönstret Nytt projekt, till exempel de med Microsoft-identitet, Angular eller React, kördes inte för den här sidan.
