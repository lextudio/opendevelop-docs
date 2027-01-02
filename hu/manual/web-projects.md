# Webprojektek

Az OpenDevelop a .NET SDK ASP.NET Core projekttípusait hozza létre, állítja össze és futtatja. Ez a lap megmutatja, mit ad mindegyik, és hogyan futtatható. A lépések mindnél ugyanazok, ezért ezek következnek először.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első weblap](walkthroughs/first-web-page.md), [Webalkalmazás írása Blazorral](walkthroughs/first-blazor-app.md), [Webes API írása](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Létrehozás, futtatás és leállítás {#create-run-and-stop}

1. Válassza a **Fájl > Új > Megoldás** parancsot, keresse meg a sablont (lásd: [Projekttípusok és nyelvek](templates.md)), adjon meg egy nevet, ellenőrizze a helyet, és válassza a **Létrehozás** gombot.
2. Ellenőrizze a portokat a `Properties/launchSettings.json` fájlban. Lásd: [A portok beállítása](#set-the-ports).
3. Válassza az **Összeállítás > Megoldás összeállítása** parancsot.
4. Válassza a **Hibakeresés > Futtatás hibakereső nélkül** parancsot. Az alkalmazás `dotnet` segítségével indul. A kiszolgáló kiírja a címet, amelyen figyel, például `Now listening on: http://localhost:5101`. Azt, hogy ez a szöveg hol jelenik meg az IDE-ben, ehhez a laphoz nem ellenőriztük.
5. Nyissa meg ezt a címet böngészőben. Ha a `launchSettings.json` indítási profiljában `"launchBrowser": true` szerepel, a lap magától megnyílik, amint a kiszolgáló válaszol. A **Hibakeresés > Futtatás** is így tesz. Ezt az OpenDevelop fejlesztői tesztelték; én nem próbáltam ki. A böngésző akkor is megnyílik, ha a program indulás közben semmit sem ír ki. Ha azt szeretné, hogy előbb a kiszolgáló futtassa a kezdőlapot, hogy az ott lévő töréspont a böngésző megnyitása előtt megálljon, jelölje be a **A kezdőlap lekérése a böngésző megnyitása előtt** beállítást a projektbeállítások **ASP.NET Core indítása** lapján. Alapértelmezés szerint ki van kapcsolva.

Ha töréspontnál szeretne megállni, inkább a **Hibakeresés > Futtatás** paranccsal indítson. Lásd: [Webalkalmazás hibakeresése](#debug-a-web-app).

## A portok beállítása {#set-the-ports}

A `Properties/launchSettings.json` tartalmazza a címeket, amelyeken az alkalmazás figyel, profilonként (`http` és `https`) egy listát. Az ehhez a laphoz használt verzióban az OpenDevelopban létrehozott projekt minden címben `0` portot kaphat:

```json
"applicationUrl": "http://localhost:0"
```

Az alkalmazás ekkor induláskor a „Dynamic port binding is not supported when binding to localhost” üzenettel leáll. Ezt az **ASP.NET Core Web API** sablonnál láttuk. Nézze meg a fájlt minden létrehozott webprojektben, és cserélje a `0` értéket rögzített számra, például:

```json
"applicationUrl": "http://localhost:5100"
```

A `https` profilban az értéknek két címe van, például `"https://localhost:7100;http://localhost:5100"`. A projekt futtatása előtt mentse a fájlt. A lap többi projektjét ilyen módon rögzített számokra állított portokkal futtattuk.

## A projekttípusok {#the-project-types}

| Sablon | Mit kap | Futtassa, majd |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs`, amely minden kérésre szöveggel válaszol | a `GET /` a `Hello World!` szöveget adja vissza |
| **ASP.NET Core Web API** | `Program.cs` egy `/weatherforecast` végponttal, egy `.http` fájl, egy OpenAPI-dokumentum | a `GET /weatherforecast` JSON-t ad vissza |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` `.cshtml` lapokkal és `.cshtml.cs` osztályaikkal | a `GET /` a kezdőlapot adja vissza |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` és `Views/` | a `GET /` a kezdőlapot adja vissza |
| **Blazor Web App** | `Components/` az `App.razor` fájllal, egy elrendezéssel és olyan lapokkal, mint a `Counter.razor` | a `GET /` az alkalmazás lapját adja vissza |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; a böngészőben fut | a `GET /` az alkalmazást betöltő lapot adja vissza |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` és `Services/GreeterService.cs` | gRPC-ügyfeleknek válaszol |
| **Worker Service** | `Program.cs` és `Worker.cs`; nincs weboldal | másodpercenként naplóz egy sort |

Mindegyik összeállítható és elindítható az OpenDevelopból. Mindegyikről következik egy szakasz, majd a közös funkciók.

### Web API {#web-api}

A `Program.cs` leképezi a `GET /weatherforecast` kérést, amely öt előrejelzés listáját adja vissza JSON-ként. Fejlesztői környezetben a sablon egy OpenAPI-dokumentumot is kiszolgál a `/openapi/v1.json` címen. A projektben van egy `.http` fájl egy mintakéréssel.

### Razor Pages és MVC {#razor-pages-and-mvc}

Mindkettő a kiszolgálón állít elő lapokat. A Razor Pages-projekt minden lapot `.cshtml` fájlként tart, mellette egy `.cshtml.cs` osztállyal, és egy közös elrendezéssel a `Pages/Shared` mappában. Az MVC-projektben a `Controllers/` mappában van a `HomeController`, a `Views/Home` mappában pedig minden művelethez egy nézet.

### Blazor {#blazor}

A **Blazor Web App** a komponenseit, például a `Counter.razor` fájlt, a kiszolgálón rendereli. A **Blazor WebAssembly Standalone App** nem rendelkezik saját kiszolgálókóddal: a böngésző letölti a .NET futtatókörnyezetet, és futtatja a komponenseket. Mindkettőben a komponens egy `.razor` fájl jelölőnyelvvel és egy `@code` blokkal. A szerkesztő a `.razor` fájlokat Razorként, a `.razor.css` fájlokat CSS-ként kezeli.

### gRPC {#grpc}

A szolgáltatást a `Protos/greet.proto` írja le, a `Services/GreeterService.cs` valósítja meg. A böngészőből a szolgáltatás címére küldött egyszerű kérés `400 Bad Request` választ kap, mert a cím gRPC-t beszél, nem hagyományos HTTP-t. A meghívásához gRPC-ügyfelet használjon. Ehhez a laphoz nem próbáltunk ki ügyfelet.

### Worker Service {#worker-service}

A worker service a háttérben futó, weboldal nélküli program. A `Worker.cs` egy ciklust tartalmaz, amely másodpercenként naplózza az időt, a `Program.cs` pedig elindítja. Futtassa a **Hibakeresés > Futtatás hibakereső nélkül** paranccsal; a naplósorok a program konzolkimenetében jelennek meg.

Az Új projekt ablak két **Worker Service** nevű sablont is felsorolhat. Az egyik a Microsoft identitássablon-csomagjából származik, ha az a csomag telepítve van a .NET SDK-ban, és egy régebbi, másik projekt. Azt a bejegyzést válassza, amelynek rövid neve `worker`; az ablak a rövid nevet a sablon leírása alatt mutatja.

## Webalkalmazás hibakeresése {#debug-a-web-app}

Tegyen töréspontot a kérést kezelő kódba, például egy Web API-projekt `/weatherforecast` kezelőjének egyik sorára, és válassza a **Hibakeresés > Futtatás** parancsot. Amikor az alkalmazás elindult, küldjön kérést böngészőből vagy a `.http` fájlból. A hibakereső megáll a soron, és a **Helyi változók** panel a kezelő változóit mutatja. Egy kipróbált Web API-projektben a panel az `index` és a `summaries` változót sorolta fel. Folytassa a [Hibakeresés](debugging.md) lapon leírt parancsokkal.

A lap saját kódjának hibakeresése Chrome-ban, Edge-ben vagy Chromiumban történik. Az Arc nem támogatott. Más Chromium-alapú böngésző használatához az OpenDevelop indítása előtt állítsa a `CHROME_PATH` változót a programjára. Ezt nem próbáltam ki.

A böngésző új, üres profillal indul, ezért ott egyetlen webhelyre sem jelentkezett be. Az Edge vendégként nyílik meg, mert egyébként a Windows munkahelyi fiókjával jelentkezik be, és szinkronizálja az adatait. Az OpenDevelop a hibakeresés végén törli a profilt. Ezt a kódban olvastam, és nem próbáltam ki.

## Hibakeresés Firefoxban {#debug-in-firefox}

Az [Extra kiegészítők](extra-addins.md) közé tartozó **Firefox-hibakereső** kiegészítő Firefoxban és a rá épülő böngészőkben keres hibát egy oldalon. [Node.js](https://nodejs.org/) szükséges hozzá. Olyan mappához való, amelyet Ön nyitott meg, a `.vscode/launch.json` fájljával. Adjon hozzá egy konfigurációt `"type": "firefox"` és `"request": "launch"` értékkel, a lemezen lévő oldalhoz `"file"`, a kiszolgálóról származó oldalhoz `"url"` és `"webRoot"` megadásával. Ezután válassza a **Hibakeresés > Futtatás** parancsot. Az `attach` konfiguráció nem támogatott. Az oldal betöltése közben futó kódban lévő töréspont először kimaradhat. Töltse be újra az oldalt.

Ubuntun a Firefox snap csomag, és nem tudja olvasni az ideiglenes profilt. A hibakeresés ekkor "connect ECONNREFUSED" üzenettel ér véget, és a Firefox nyitva marad. Állítsa a konfigurációban a `"tmpDir"` értékét a munkaterület egyik mappájára.

A fejlesztők egy korábbi összeállítással, macOS-en, a Zen böngészőben hibakerestek egy oldalon. Én nem próbáltam ki.

## Webprojekt fájljainak szerkesztése {#editing-the-files-of-a-web-project}

A szerkesztő a `.razor` fájlokat Razorként, a `.razor.css` fájlokat CSS-ként, a `.cs` fájlokat C#-ként színezi. A `.razor` és `.cshtml` fájlokon belüli kódkiegészítést és a futó webalkalmazás Hot Reloadját ehhez a laphoz nem próbáltuk ki.

## Közzététel {#publish}

A **Projektek** panelen kattintson a jobb gombbal a webprojektre, és válassza a **Közzététel mappába** parancsot. A parancs ASP.NET Core-projekteknél érhető el. A többi programnak inkább [**Közzététel**](publishing.md) parancsa van. A mögötte lévő kód szerint profilt, konfigurációt és kimeneti mappát kér (az alapértelmezés `bin/Release/publish`), lefuttatja a `dotnet publish` parancsot, és siker esetén megnyitja a mappát. Tud `.pubxml` profilokat olvasni. Ehhez a laphoz nem futtattunk közzétételt. Más célokhoz, például tárolókhoz vagy felhőszolgáltatásokhoz, futtassa a `dotnet publish` parancsot a célhoz szükséges beállításokkal a [Terminálban](terminal.md).

## Amit nem tárgyal {#not-covered}

Az Új projekt ablak többi websablonját, például a Microsoft identitást, Angulart vagy Reactot használókat, ehhez a laphoz nem futtattuk.
