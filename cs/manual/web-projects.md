# Webové projekty

OpenDevelop vytváří, sestavuje a spouští typy projektů ASP.NET Core ze sady .NET SDK. Tato stránka ukazuje, co vám každý z nich dá a jak ho spustit. Kroky jsou pro všechny stejné, proto jsou na začátku.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Vaše první webová stránka](walkthroughs/first-web-page.md), [Napište webovou aplikaci s Blazorem](walkthroughs/first-blazor-app.md), [Napište webové API](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Vytvoření, spuštění a zastavení {#create-run-and-stop}

1. Zvolte **Soubor > Nový > Řešení**, vyhledejte šablonu (viz [Typy projektů a jazyky](templates.md)), zadejte název, zkontrolujte umístění a zvolte **Vytvořit**.
2. Zkontrolujte porty v `Properties/launchSettings.json`. Viz [Nastavení portů](#set-the-ports).
3. Zvolte **Sestavení > Sestavit řešení**.
4. Zvolte **Ladění > Spustit bez ladění**. Aplikace se spustí pomocí `dotnet`. Server vypíše adresu, na které naslouchá, například `Now listening on: http://localhost:5101`. Kde se tento text v IDE zobrazuje, pro tuto stránku ověřeno nebylo.
5. Otevřete tuto adresu v prohlížeči. Pokud má profil spuštění v `launchSettings.json` hodnotu `"launchBrowser": true`, stránka se otevře sama, jakmile server odpoví. **Ladění > Spustit** to udělá také. Vyzkoušeli to vývojáři OpenDevelopu; já jsem to nezkoušel. Prohlížeč se otevře také tehdy, když program při spouštění nic nevypíše. Chcete-li, aby server nejdřív spustil úvodní stránku, takže se na zarážce v ní zastaví dřív, než se otevře prohlížeč, vyberte **Vyžádat úvodní stránku před otevřením prohlížeče** na stránce **Spuštění ASP.NET Core** v možnostech projektu. Ve výchozím nastavení je to vypnuto.

Chcete-li se zastavit na zarážce, spusťte místo toho pomocí **Ladění > Spustit**. Viz [Ladění webové aplikace](#debug-a-web-app).

## Nastavení portů {#set-the-ports}

`Properties/launchSettings.json` obsahuje adresy, na kterých aplikace naslouchá, jeden seznam pro každý profil (`http` a `https`). Ve verzi použité pro tuto stránku může projekt vytvořený v OpenDevelopu dostat v každé adrese port `0`:

```json
"applicationUrl": "http://localhost:0"
```

Aplikace se pak při spuštění zastaví se zprávou „Dynamic port binding is not supported when binding to localhost“. To bylo pozorováno u **ASP.NET Core Web API**. Podívejte se na tento soubor v každém webovém projektu, který vytvoříte, a nahraďte `0` pevným číslem, například:

```json
"applicationUrl": "http://localhost:5100"
```

V profilu `https` má hodnota dvě adresy, například `"https://localhost:7100;http://localhost:5100"`. Před spuštěním projektu soubor uložte. Ostatní projekty na této stránce byly spuštěny s porty takto nastavenými na pevná čísla.

## Typy projektů {#the-project-types}

| Šablona | Co dostanete | Spusťte ji a potom |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs`, který na každý požadavek odpovídá textem | `GET /` vrátí `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` s koncovým bodem `/weatherforecast`, soubor `.http`, dokument OpenAPI | `GET /weatherforecast` vrátí JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` se stránkami `.cshtml` a jejich třídami `.cshtml.cs` | `GET /` vrátí domovskou stránku |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` a `Views/` | `GET /` vrátí domovskou stránku |
| **Blazor Web App** | `Components/` s `App.razor`, rozložením a stránkami, například `Counter.razor` | `GET /` vrátí stránku aplikace |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; běží v prohlížeči | `GET /` vrátí stránku, která aplikaci načte |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` a `Services/GreeterService.cs` | odpovídá klientům gRPC |
| **Worker Service** | `Program.cs` a `Worker.cs`; žádná webová stránka | každou sekundu zapíše řádek do protokolu |

Každý z nich se z OpenDevelopu sestaví a spustí. Následuje oddíl pro každý a potom funkce, které mají všechny společné.

### Web API {#web-api}

`Program.cs` mapuje `GET /weatherforecast`, který vrací seznam pěti předpovědí jako JSON. V prostředí Development šablona také poskytuje dokument OpenAPI na `/openapi/v1.json`. Projekt má soubor `.http` s ukázkovým požadavkem.

### Razor Pages a MVC {#razor-pages-and-mvc}

Obojí vytváří stránky na serveru. Projekt Razor Pages uchovává každou stránku jako soubor `.cshtml` s třídou `.cshtml.cs` vedle a sdílené rozložení v `Pages/Shared`. Projekt MVC má `HomeController` v `Controllers/` a jedno zobrazení pro každou akci v `Views/Home`.

### Blazor {#blazor}

**Blazor Web App** vykresluje své komponenty, například `Counter.razor`, na serveru. **Blazor WebAssembly Standalone App** nemá vlastní serverový kód: prohlížeč stáhne modul runtime .NET a komponenty spustí. V obou je komponenta soubor `.razor` se značkami a blokem `@code`. Editor zachází se soubory `.razor` jako s Razor a se soubory `.razor.css` jako s CSS.

### gRPC {#grpc}

Služba je popsána v `Protos/greet.proto` a `Services/GreeterService.cs` ji implementuje. Obyčejný požadavek z prohlížeče na adresu služby dostane odpověď `400 Bad Request`, protože adresa mluví gRPC, ne běžným HTTP. K jejímu volání použijte klienta gRPC. Žádný klient pro tuto stránku vyzkoušen nebyl.

### Worker Service {#worker-service}

Služba typu worker je program, který běží na pozadí a nemá webovou stránku. `Worker.cs` obsahuje smyčku, která jednou za sekundu zapíše do protokolu čas, a `Program.cs` ji spouští. Spusťte ji pomocí **Ladění > Spustit bez ladění**; řádky protokolu se objeví ve výstupu konzoly programu.

Okno Nový projekt může uvádět dvě šablony s názvem **Worker Service**. Jedna pochází z balíčku šablon Microsoft identity, pokud je tento balíček nainstalován ve vaší sadě .NET SDK, a je to starší, odlišný projekt. Vyberte položku s krátkým názvem `worker`; okno zobrazuje krátký název pod popisem šablony.

## Ladění webové aplikace {#debug-a-web-app}

Umístěte zarážku do kódu, který zpracovává požadavek, například na řádek v obslužné rutině `/weatherforecast` projektu Web API, a zvolte **Ladění > Spustit**. Když je aplikace spuštěná, pošlete požadavek z prohlížeče nebo ze souboru `.http`. Ladicí program se na řádku zastaví a panel **Lokální proměnné** zobrazí proměnné obslužné rutiny. Ve vyzkoušeném projektu Web API panel uváděl `index` a `summaries`. Pokračujte příkazy popsanými na stránce [Ladění](debugging.md).

Vlastní kód stránky se ladí v prohlížeči Chrome, Edge nebo Chromium. Arc podporován není. Chcete-li použít jiný prohlížeč založený na Chromiu, před spuštěním OpenDevelopu nastavte proměnnou `CHROME_PATH` na jeho program. Nezkoušel jsem to.

Prohlížeč se spustí s novým, prázdným profilem, takže v něm nejste přihlášeni na žádné weby. Edge se otevře jako host, protože by se jinak přihlásil pracovním účtem Windows a synchronizoval by vaše data. Po skončení ladění OpenDevelop profil odstraní. Přečetl jsem to v kódu a nevyzkoušel jsem to.

## Ladění ve Firefoxu {#debug-in-firefox}

Doplněk **Ladicí program pro Firefox** z [dalších doplňků](extra-addins.md) ladí stránku ve Firefoxu a v prohlížečích na něm postavených. Potřebuje [Node.js](https://nodejs.org/). Je určen pro složku, kterou jste otevřeli, s jejím souborem `.vscode/launch.json`. Přidejte konfiguraci s `"type": "firefox"` a `"request": "launch"`, s `"file"` pro stránku na disku, nebo `"url"` a `"webRoot"` pro stránku ze serveru. Pak zvolte **Ladění > Spustit**. Konfigurace `attach` podporována není. Zarážka v kódu, který běží při načítání stránky, může být napoprvé přeskočena. Načtěte stránku znovu.

V Ubuntu je Firefox balíčkem snap a nemůže číst dočasný profil. Ladění pak skončí hlášením „connect ECONNREFUSED“ a Firefox zůstane otevřený. Nastavte v konfiguraci `"tmpDir"` na složku ve svém pracovním prostoru.

Vývojáři ladili stránku v prohlížeči Zen s dřívějším sestavením v macOS. Sám jsem to nezkoušel.

## Úpravy souborů webového projektu {#editing-the-files-of-a-web-project}

Editor obarvuje soubory `.razor` jako Razor, `.razor.css` jako CSS a `.cs` jako C#. Doplňování kódu v souborech `.razor` a `.cshtml` a Hot Reload běžící webové aplikace pro tuto stránku vyzkoušeny nebyly.

## Publikování {#publish}

V panelu **Projekty** klikněte pravým tlačítkem na webový projekt a zvolte **Publikovat do složky...**. Příkaz je k dispozici pro projekty ASP.NET Core. Ostatní programy mají místo toho [**Publikovat…**](publishing.md). Podle kódu se zeptá na profil, konfiguraci a výstupní složku (výchozí je `bin/Release/publish`), spustí `dotnet publish` a po úspěchu složku otevře. Umí číst profily `.pubxml`. Publikování pro tuto stránku spuštěno nebylo. Pro jiné cíle, například kontejnery nebo cloudové služby, spusťte `dotnet publish` s volbami, které cíl potřebuje, v [Terminálu](terminal.md).

## Co není popsáno {#not-covered}

Ostatní webové šablony v okně Nový projekt, například ty s Microsoft identity, Angular nebo React, pro tuto stránku spuštěny nebyly.
