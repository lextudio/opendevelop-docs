# Azure Functions

Azure Functions-tillegget oppretter Azure Functions-prosjekter med Azure Functions Core Tools (`func`), legger til funksjoner, kjører dem på datamaskinen din og starter lagringsemulatoren Azurite. Alt kjører lokalt: Du trenger ingen Azure-konto, og ingenting distribueres til Azure.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver.

## Hva du trenger først {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versjon 4. Tillegget oppretter prosjekter for den isolerte arbeidermodellen med .NET 8, .NET 9 eller .NET 10.
- En [.NET SDK](dotnet-sdks.md) for rammeverket du velger.
- For å kjøre funksjoner med tidtaker, kø og blob, som trenger en lagringstilkobling, trenger du [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), for eksempel fra `npm install -g azurite`. HTTP-funksjoner trenger det ikke.

## Fortelle OpenDevelop hvor verktøyene ligger {#tell-opendevelop-where-the-tools-are}

Hvis `func` eller Azurite er installert et sted tillegget ikke leter, velger du det under **Verktøy > Alternativer > Verktøy > Azure Functions**. Hver boks viser hva det automatiske søket finner; la den stå tom for å bruke det. En fil du velger, brukes alene: Hvis den ikke finnes, sier Azure Functions-vinduet fra.

## Opprette et prosjekt {#create-a-project}

1. Velg **Verktøy > Azure Functions**. Statuslinjen viser hvilke av `func`, .NET SDK og Azurite som ble funnet.
2. Velg **Nytt prosjekt** og fyll ut skjemaet: mappen prosjektet skal opprettes i (**Bla gjennom** velger den), prosjektnavnet, målplattformen (`net8.0`, `net9.0` eller `net10.0`) og utløsermalen for den første funksjonen. Velg **OK**.
3. Vent. Et virkelig `func init` og `func new` tok omtrent 30 sekunder hver på en Mac med Apple silicon. Linjen nederst i vinduet sier «Created» med mappen til prosjektet når det er ferdig.
4. Åpne den nye `.csproj`-filen med **Fil > Åpne > Løsning**.

**Ny funksjon** legger til en funksjon i det prosjektet i den åpne løsningen som har en `host.json`.

## Kjøre det {#run-it}

Velg **Kjør (func start)**. Det starter `func start` i panelet **Terminal**, i mappen til prosjektet, og krever en klarert mappe. Terminalen lister opp funksjonene og adressene deres; en HTTP-funksjon svarer på `http://localhost:7071/api/<name>`.

**Start Azurite** kjører Azurite i terminalen med dataene i den lokale programdatamappen til OpenDevelop. **Bruk Azurite-lagring** setter `AzureWebJobsStorage` til `UseDevelopmentStorage=true` i `local.settings.json` for prosjektet. Et prosjekt laget av `func init` har allerede den verdien, så dette er for prosjekter som peker et annet sted.

## Hva som ble prøvd {#what-was-tried}

Hele veien ble fulgt i OpenDevelop 6.0 på macOS med Core Tools 4.17.0 og .NET 11 SDK, av en test som styrer IDE-en: **Nytt prosjekt** laget et .NET 10-prosjekt med en HTTP-funksjon, prosjektet ble åpnet, **Ny funksjon** la til en tidtakerfunksjon, **Bruk Azurite-lagring** beholdt innstillingen, og **Kjør (func start)** startet prosjektet i terminalen, der det svarte på `http://localhost:7071/api/Function1` med «Welcome to Azure Functions!». Det tok omtrent tre og et halvt minutt. En andre kjøring, med Azurite, laget et prosjekt med en tidtakerfunksjon, startet Azurite med **Start Azurite** og kjørte prosjektet; verten meldte at den kjørte. En tredje kjøring laget et prosjekt med en køfunksjon, la en melding i køen, kjørte prosjektet, og funksjonen tok meldingen fra køen. Uten Azurite stopper samme type prosjekt ved oppstart med «Connection refused» på port 10000. Andre maler ble bare prøvd for hånd utenfor IDE-en, og Windows og Linux ble ikke prøvd.
