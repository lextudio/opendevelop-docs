# Extra tillägg (förhandsversion)

Lagringsplatsen [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publicerar tillägg som inte följer med i OpenDevelop-paketet. Installera dem från **Tilläggshanteraren** när du behöver dem.

> **Mindre stabila, mindre stöd.** Dessa tillägg är mindre stabila än de tillägg som följer med OpenDevelop. De får också mindre stöd. Räkna med saknade delar, oöversatta etiketter och funktioner som inte fungerar på alla plattformar. Rapportera problem i [OpenDevelops ärenden](https://github.com/lextudio/OpenDevelop/issues).

## Installera dem {#install-them}

OpenDevelop 6.0 litar från början på `lextudio/opendevelop-addins`. Dess tillägg listas under **Tillgängliga** i **Verktyg > Tilläggshanteraren**. De kommer från lagringsplatsens GitHub-utgåvor som `.odaddin`-filer.

1. Öppna **Verktyg > Tilläggshanteraren**.
2. Markera ett tillägg i **Tillgängliga** och välj **Installera**. Ingen bekräftelsedialog visas.
3. Starta om OpenDevelop. Tillägget läses in efter omstarten.

Hanteraren erbjuder lagringsplatsens nyaste utgåva. Om den fortfarande visar en äldre, eller inte visar ett nytt tillägg, väljer du **Uppdatera**: listan kan komma från ett tidigare besök.

Den aktuella utgåvan är `v6.0.2` och den fungerar med OpenDevelop 6.0.0 och senare. Den lägger till nio tillägg: Python, PowerShell, Firefox-felsökaren, .NET MAUI-designern, Aspire, Azure Functions, AWS Lambda, Google Cloud och Copilot CLI for Chat. De andra tilläggen är desamma som i `v6.0.1`. Versionsinformationen för [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) och [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) listar ändringarna och de kända problemen.

Ett tillägg som inte stöder ditt system installeras inte. På macOS visar **C++ Binding** ”Cpp Binding cannot be installed here: it supports only windows, and this is macos.” **File Type Registerer** installeras inte heller på macOS.

De 29 tilläggen i `v6.0.2` är tillsammans en nedladdning på cirka 330 MB. Designern för Uno och WinUI är 117 MB av det, .NET MAUI-designern 87 MB och Stride Game Studio 70 MB.

## Tilläggen {#the-addins}

Jag installerade 14 tillägg från `v6.0.1` i OpenDevelop 6.0.1 på macOS (Apple silicon): alla utom Profilerare, Kodtäckning, Container Manager, File Type Registerer, Stride Game Studio och C++ Binding. Alla lästes in. Där den sista kolumnen nämner `v6.0.1` har jag sett det där. Resten kommer från tidigare testbyggen och utgåvekandidater, på macOS om inget annat system anges. På Windows installerade utvecklarna tre tillägg från utgåva `v6.0.0-rc12` med Tilläggshanteraren, i en sen testversion av 6.0.0: C++ Binding, Reporting och Workflow Designer. Alla tre lästes in. Något äldre byggen av de andra lästes också in där. På Ubuntu installerade utvecklarna Workflow Designer och Code Coverage med Tilläggshanteraren: Workflow Designer användes, med dess dialogrutor ovanför ett flytande fönster, och Code Coverage lästes bara in.

| Tillägg | Vad det gör | Var det finns | Vad som iakttogs |
|---|---|---|---|
| [Python](python.md) | Komplettering, körning, felsökning och tester för Python | Öppna en `.py`-fil | Färger och meddelandet om ty |
| [PowerShell](powershell.md) | Komplettering, körning och felsökning av skript | Öppna en `.ps1`-fil | Komplettering fungerar |
| [Firefox-felsökaren](web-projects.md#debug-in-firefox) | Felsöker sidor i Firefox | En `launch.json`-konfiguration av typen `firefox` | Erbjuds för en mapp |
| [.NET MAUI-designern](maui-designer.md) | Designar MAUI-sidor | Öppna en MAUI-`.xaml`-fil | Fungerar, med luckor |
| [Copilot CLI for Chat](chat.md#github-copilot) | Lägger till GitHub Copilot i Chatt | **Visa > Chatt** | Listas som agent |
| HTTP Client | Skickar förfrågningar från `.http`-filer | **Verktyg > HTTP Client** | Fungerar |
| Resource Editor | Redigerar `.resx`-filer | Öppna en `.resx`-fil | Fungerar |
| Verktygslåda för reguljära uttryck | Testar reguljära uttryck | **Verktyg > Verktygslåda för reguljära uttryck** | Fungerar |
| [Hex Editor](#hex-editor) | Visar binärfiler som hex | **Öppna med...** på en fil i **Projekt** | Fungerar |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Designar aktiviteter för Windows Workflow Foundation (CoreWF) | Öppna en `.xaml`-fil för ett arbetsflöde | Fungerar |
| MewUI Designer | Designar fönster för Aprillz.MewUI | Öppna en `.mxaml`-fil | Fungerar |
| [GTK Designer](#gtk-designer) | Designar fönster för GTK 4 | Öppna en `.ui`-fil för GTK 4 | Fungerar på Windows; `v6.0.1` även på macOS |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Designar XAML för Uno Platform och WinUI | Öppna en `.xaml`-fil i ett sådant projekt | Nytt i `v6.0.1` |
| Klassdiagram | Ritar typerna i ett projekt | **Klassdiagram** på projektets snabbmeny | Fungerar, med luckor |
| Profilerare | Registrerar CPU- och allokeringsprofiler | **Analys > Profilerare** | Fungerar, med luckor |
| Kodtäckning | Visar vilken kod testerna körde | **Analys > Test > Kör alla tester med kodtäckning** | Fungerar, med luckor |
| Container Manager | Listar behållare och avbildningar | **Visa > Behållare** | Delvis |
| [Google Cloud](google-cloud.md) | Visar `gcloud`, Cloud Run-tjänster och loggar, och distribuerar till Cloud Run | **Verktyg > Google Cloud...** | Öppnas |
| [AWS Lambda](aws-lambda.md) | Visar `aws`, Lambda-funktioner och loggar, och distribuerar till Lambda | **Verktyg > AWS Lambda...** | Öppnas |
| [Azure Functions](azure-functions.md) | Skapar och kör Azure Functions-projekt lokalt | **Verktyg > Azure Functions...** | Öppnas |
| [Aspire](aspire.md) | Skapar Aspire-appar, kör AppHost och ansluter felsökaren | **Verktyg > Aspire...** | Fungerar, med luckor |
| Databasutforskaren | Bläddrar bland databasanslutningar | **Visa > Databasutforskaren** | Panelen öppnas |
| Code Quality | Visar beroendematriser för sammansättningar | **Analys > Analysera kodkvalitet** | Öppnas |
| Icon Editor | Redigerar `.ico`-filer | Öppna en `.ico`-fil | Fungerar på Windows; `v6.0.1` visar en ikon även på macOS |
| AddIn Scout | Bläddrar i det inlästa tilläggsträdet | **Verktyg > AddIn Scout** | Fungerar i `v6.0.1` |
| File Type Registerer | Registrerar OpenDevelops filtyper | **Verktyg > Inställningar > Allmänt > Filassociationer** | Endast Windows |
| [Reporting](#report-designer) | Designar rapporter | Öppna en `.srd`-fil | Fungerar på Windows, med luckor; `v6.0.1` öppnar en på macOS |
| [Stride Game Studio](#stride-game-studio) | Är värd för Strides resurs- och scenredigerare | Öppna `.sdpkg`-filen för ett Stride-spel | Fungerar, med luckor |
| [C++ Binding](cpp-projects.md) | Öppnar och bygger C++-projekt | Öppna en `.vcxproj`-fil | Fungerar på Windows, med luckor. Endast Windows |

Av de nio tillägg som är nya i `v6.0.2` installerade utvecklarna alla nio med Tilläggshanteraren i OpenDevelop 6.0.2 på Ubuntu (ARM64). Alla listades och lästes in. Den sista kolumnen säger vad som iakttogs där. Tilläggens sidor berättar mer.

## Anmärkningar per tillägg {#notes-per-addin}

### HTTP Client {#http-client}

`.http`-filer får syntaxfärgning. Sätt insättningspunkten på en förfrågan och välj **Verktyg > HTTP Client > Send HTTP Request**, eller samma kommando på högerklicksmenyn. Svaret öppnas i ett nytt dokument med statusraden, rubrikerna och brödtexten.

Alla kommandon i det här tillägget finns under **Verktyg > HTTP Client**.

Detta fungerar bra med ett ASP.NET Core-projekt. Mallen `webapi` skapar `Api.http` med en förfrågan `GET {{Api_HostAddress}}/weatherforecast/`:

1. Kör projektet med **Kör projekt utan felsökare**. Fönstret Utdata visar adressen, till exempel `Now listening on: http://localhost:5104`. `@Api_HostAddress` överst i `Api.http` har samma adress.
2. Sätt insättningspunkten på `GET`-raden och skicka den. Svaret visar `HTTP/1.1 200 OK` och JSON-prognosen.

Svarsdokumentet öppnas oförändrat, så **Spara alla** och byggen ber dig inte att spara det.

En förfrågan som misslyckas visar ett felfönster med orsaken, till exempel ”Request failed: Connection refused (127.0.0.1:18766)”. Välj **Fortsätt** för att stänga det.

### Resource Editor {#resource-editor}

Den visar **Namn**, **Typ**, **Innehåll** och **Kommentar** för varje resurs, med en ruta **Filter**.

### Hex Editor {#hex-editor}

En binärfil öppnas i textredigeraren. Om du vill se den som hex högerklickar du på den i panelen **Projekt**, väljer **Öppna med...** och sedan **Hex editor**.

Hexredigeraren visar förskjutningen, byten och texten, 16 byte per rad, med kolumnrubrikerna `0` till `F`. När redigeraren är smal flyttar en vågrät rullningslist byten och texten, och förskjutningskolumnen står kvar.

Textkolumnen visar ett tecken för varje byte: skrivbara ASCII-tecken som de är, och en punkt för alla andra byte.

Dra över byte i någon av kolumnerna för att markera dem. Markeringen framhävs i den kolumnen och kantlinjeras i den andra. Ett klick på en byte sätter insättningspunkten på den, och en prickad ruta markerar samma byte i den andra kolumnen. Båda fungerar när vyn är rullad. Att kopiera byte har inte provats.

### Workflow Designer och MewUI Designer {#workflow-designer-and-mewui-designer}

Båda öppnas med en **Design**-vy och en källkodsvy sida vid sida, och en verktygslåda.

- **Workflow Designer:** Skapa ett arbetsflöde från en av dess mallar, eller öppna en `.xaml`-fil som har ett. I ett konsolprojekt listar verktygslådan i `v6.0.1` 43 aktiviteter, och statusraden anger antalet aktiviteter i arbetsflödet.
- **MewUI Designer:** förhandsgranskningen ritar fönstret.

Med `v6.0.1` på macOS lade jag till ett arbetsflöde från mallen i ett konsolprojekt, lade till en **WriteLine**-aktivitet och körde det till slut. Jag öppnade också en `.mxaml`-fil.

**Hitta ett fel i ett arbetsflöde.** Markera en aktivitet, välj knappen **Brytpunkt** ovanför designen (Ctrl+E, B) och sedan **Kör**. Knapparna bredvid fortsätter:

| Knapp | Vad den gör | Tangenter |
|---|---|---|
| **Fortsätt** | Kör vidare till nästa brytpunkt | Ctrl+E, D |
| **Step** | Går till nästa aktivitet, även en inre | Ctrl+E, S |
| **Stega över** | Går till nästa aktivitet på samma nivå och kör de inre utan att stanna | |
| **Stega ut** | Kör tills aktiviteten runt den här lämnas | |

En brytpunkt stannar innan dess aktivitet körs, och den följer med aktiviteten när du ändrar arbetsflödet. Även steg i ett flödesschema som inte är anslutna visas. Utvecklarna provade en brytpunkt och **Stega över** med utgåva `v6.0.0-rc12` på Windows. De andra knapparna och resten av detta stycke följer utgåvans versionsinformation och källkoden.

Designen visar den aktivitet där en körning stannar.

Motorn som kör arbetsflödet kommer från [Rehosted Workflow Designer](/sv/openavalon/showcase#rehosted-workflow-designer) av Andrei Oros.

### GTK Designer {#gtk-designer}

Den lägger till fliken **Design** för `.ui`-filer som är gjorda för GTK 4. Filer för GTK 3 öppnas endast i textredigeraren. GTK 4 måste vara installerat på din dator.

Ett objekt som du byter namn på i designern får det nya namnet även i koden, och **Ångra** tar tillbaka båda. Utvecklarna öppnade ett fönster med designern på Windows. Jag har inte provat det.

Medan du drar en kontroll inuti en box visar en linje var den hamnar. Detta kräver OpenDevelop 6.0.1.

### Designern för Uno och WinUI {#uno-and-winui-designer}

Det är XAML-designern för Uno Platform-projekt på Windows, macOS och Linux, och för WinUI-projekt på Windows, med Hot Reload. Bygg projektet innan du öppnar dess XAML. Förhandsvisningen av ett WinUI-projekt är alltid ljus. Under **Verktyg > Inställningar**, behåll Surface-värden, som är standard: Microsoft WinUI-värden ingår inte i tillägget. Jag installerade detta tillägg men öppnade inget projekt med det.

### Rapportdesigner {#report-designer}

Tillägget **Reporting** designar rapporter, som är `.srd`-filer. Välj **Arkiv > Nytt > Fil** och sök efter `report` för att skapa en tom. En rapport har tre flikar: designen, dess XML i **XmlView** och en förhandsgranskning i **WpfPreview**.

Du arbetar med musen:

- **Lägg till ett objekt:** dra det från panelen **Verktygslåda** till en sektion, eller markera det där och rita det. Det finns `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` och `Image`.
- **Ändra det:** flytta det, även till en annan sektion, eller dra i dess handtag. Rita en ram runt flera objekt för att markera dem. Panelen **Egenskaper** visar det de har gemensamt.
- **Fler kommandon:** högerklicka på ett objekt för **Klipp ut**, **Kopiera**, **Klistra in**, **Ta bort** och **Visa kod**. På en tom plats i en sektion finns bara **Klistra in**. Själva sektionerna kan inte tas bort.

En rapport från SharpDevelop 4 behåller det som designern inte känner till när du sparar den.

**Grupper och sortering** redigeras i **Egenskaper** eller i en dialogruta. Förhandsvisningen visar exempelrader, inte data från din databas, och den exporterar till PDF.

Vad som inte fungerar som du kanske förväntar dig:

- `sum()` i sidfoten summerar alla rader i rapporten, inte sidans rader, precis som i SharpDevelop 4.
- Ett objekt med en text på mer än 200 tecken kan vara omöjligt att ta bort.
- **Arkiv > Öppna** med dess tangenter, Ctrl+O, gör ingenting medan designen har fokus. Klicka först i en annan panel.

Med `v6.0.1` på macOS öppnade jag en rapport skapad från mallen i designern. Jag redigerade den inte.

Utvecklarna provade resten på Windows med egna byggen av OpenDevelop och tillägget. Med utgåva `v6.0.0-rc12` flyttade de ett objekt, sparade rapporten och öppnade högerklicksmenyn. De två sista punkterna i listan sågs med den utgåvan.

### Stride Game Studio {#stride-game-studio}

OpenDevelops utvecklare öppnade scener med utgåva `v6.0.0-rc9` på macOS. Bara ett Stride-spel kan vara öppet åt gången.

Ett spel som har gjorts med en äldre version av Stride behöver uppgraderas, till exempel från 4.3 till 4.4. OpenDevelop frågar först och listar vad som ändras:

- **Hoppa över** ändrar ingenting. Spelet öppnas inte.
- **Upgrade** ändrar projektet och öppnar spelet. Den ursprungliga projektfilen sparas i en mapp `.stride-backup-` med tidpunkten, bredvid spelet.

En uppgradering kan förstöra resurser, så committa eller kopiera spelet först. Starta om OpenDevelop efter **Hoppa över**: i utgåva `v6.0.0-rc9` öppnas inget Stride-spel förrän dess, trots att meddelandet säger att du kan stänga filen och öppna den igen.

Jag provade båda svaren med ett litet spel utan resurser, i en testversion av OpenDevelop 6.0.0 på macOS med Apple silicon.

### Klassdiagram {#class-diagram}

Välj **Klassdiagram** på ett projekts snabbmeny i panelen **Projekt**. Det skapar `<project>.cd` och ritar projektets typer. Statusraden räknar typerna och deras relationer.

Egenskaper som en `record` deklarerar i sin primära konstruktor visas inte. Endast egenskaperna i postens brödtext visas.

### Profilerare {#profiler}

**Analys > Profilerare > Profilera aktuellt projekt (CPU)** startar uppstartsprojektet och visar ett litet fönster, ”Collecting samples...”. Använd programmet och välj sedan **Stoppa och visa rapport**. Rapporten öppnas som `cpu.nettrace`, med en tidslinje och ett **Anropsträd**. Dess filer sparas i lösningens mapp `.od/profiling`.

För ett ASP.NET Core-projekt var det mesta av anropsträdet processen `dotnet run` (`Microsoft.DotNet.Cli...`), inte webbprogrammet. Profileraren har inte provats med ett konsol- eller skrivbordsprojekt.

### Kodtäckning {#code-coverage}

**Analys > Test > Kör alla tester med kodtäckning** bygger testerna, kör dem med AltCover och öppnar panelen **Kodtäckning**.

Med ett xUnit-projekt skapat från mallen `xunit` listade panelen testramverkets sammansättningar (`xunit.core`, `Microsoft.TestPlatform...`) och rapporterade att ingen av deras kod hade besökts. Mallen har inget projekt under test. Täckning av ett separat projekt under test har inte provats.

### Container Manager {#container-manager}

Panelen **Behållare** hittade Apples kommandoradsverktyg `container` och visade dess version och ett antal, till exempel ”1 containers (1 running), 8 images”. Själva listan förblev tom. **Verktyg > Container Manager...** har inte provats.

Tillägget färgar även Dockerfile-filer. Se [Syntaxfärgning och komplettering för Dockerfile](dockerfile.md).

**Felsök ett .NET-projekt i en behållare.** Jag har inte provat detta. Projektet måste ha .NET 10 eller nyare som mål.

- **Add Container Launch Profile** på ett projekts snabbmeny skriver en startprofil med `"commandName": "Docker"`. Med den profilen felsöker F5 projektet i en ny Linux-behållare, och Ctrl+F5 kör det där. Behållaren tas bort när programmet avslutas.
- **Attach Debugger** i listan över behållare ansluter felsökaren till ett .NET-program i en behållare som körs.
- [Hot Reload](debugging.md#change-code-while-it-runs) för C# fungerar i en behållare. Med F5 behövs inget extra. Med **Attach Debugger** måste behållaren ha startats med `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`, och den måste köra samma bygge som finns i projektets utdatamapp. Om inte har utdatan för **Felsök** en rad som börjar med ”No Hot Reload:” och anger orsaken, och du kan felsöka utan det.
- Direkt efter att du har öppnat ett projekt läses dess referenser fortfarande in. OpenDevelop kan då be dig tillämpa ändringen igen om en liten stund.

Hot Reload har testats med en .NET 10-konsolapp i Apples `container` på macOS med Apple silicon. Webbprojekt, Docker, Podman, Windows och Linux har inte testats.

### Databasutforskaren {#database-explorer-and-chat}

Panelen visar **Lägg till anslutning...** och en nod **Databaser**. Utvecklarna gjorde en anslutning till SQLite på Linux och macOS. Jag har inte provat någon.

[Chatt](chat.md) ingår i OpenDevelop och är inget tillägg som du installerar.

### Code Quality {#code-quality}

Det öppnar **Code Quality Analyzer** med fliken **Beroendematris**, knapparna **Lägg till sammansättning** och **Lägg till aktuellt projekts sammansättning** och texten ”Please select an assembly”. Att läsa in en sammansättning har inte provats.

### Verktygslåda för reguljära uttryck {#regular-expressions-toolkit}

Den öppnas som en dokumentflik. Skriv ett mönster i **Regex** och lite text i rutan nedanför och välj sedan **Sök**. Träffarna listas med **Värde**, **Index**, **Slut**, **Längd** och **Grupper**. Endast **Sök** har provats.

### AddIn Scout {#addin-scout}

Fliken öppnas med listan över tillägg och deras sökvägar till vänster och detaljer till höger.

### Icon Editor {#addins-that-did-not-work}

Den visar bilderna i en ikon i alla storlekar och färgdjup. Utvecklarna har provat den på Windows, och jag öppnade en ikon med `v6.0.1` på macOS.

### StyleCop-regler {#stylecop}

Tillägget Source Analysis, som kontrollerade kod med StyleCop, ges inte längre ut. Om du har det tar du bort det i **Tilläggshanteraren**. Det behövs inte: [lägg till NuGet-paketet](packages.md#add-a-package) `StyleCop.Analyzers` i ditt C#-projekt. När du bygger rapporterar kompilatorn reglerna som varningar med nummer som SA1300. Jag provade version 1.2.0-beta.556 av paketet med ett litet konsolprojekt på macOS och `dotnet build`, inte i utvecklingsmiljön.

## Ta bort ett tillägg {#remove-an-addin}

Markera det i **Installerade**, välj **Avinstallera** eller **Inaktivera** och starta sedan om. Se [Tillägg](addins.md).
