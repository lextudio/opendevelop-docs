# Azure Functions

Tillägget Azure Functions skapar Azure Functions-projekt med Azure Functions Core Tools (`func`), lägger till funktioner, kör dem på din dator och startar lagringsemulatorn Azurite. Allt körs lokalt: du behöver inget Azure-konto och ingenting distribueras till Azure.

> **Nytt och i förhandsversion.** Tillägget finns i lagringsplatsen [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och ingår ännu inte i någon utgåva. Installera det från **Tilläggshanteraren** när det gör det, enligt beskrivningen i [Extra tillägg](extra-addins.md).

## Vad du behöver först {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), version 4. Tillägget skapar projekt för den isolerade arbetsprocessmodellen med .NET 8, .NET 9 eller .NET 10.
- Ett [.NET SDK](dotnet-sdks.md) för det ramverk du väljer.
- För att köra timer-, kö- och blob-funktioner, som behöver en lagringsanslutning, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), till exempel från `npm install -g azurite`. HTTP-funktioner behöver det inte.

## Tala om för OpenDevelop var verktygen finns {#tell-opendevelop-where-the-tools-are}

Om `func` eller Azurite är installerat någonstans där tillägget inte letar väljer du det under **Verktyg > Inställningar > Verktyg > Azure Functions**. Varje ruta visar vad den automatiska sökningen hittar; lämna den tom för att använda det. En fil som du väljer används ensam: om den inte finns säger fönstret Azure Functions det.

## Skapa ett projekt {#create-a-project}

1. Välj **Verktyg > Azure Functions...**. Statusraden visar vilka av `func`, .NET SDK och Azurite som hittades.
2. Välj **New Project...** och fyll i formuläret: mappen där projektet ska skapas (**Browse...** väljer den), projektnamnet, målramverket (`net8.0`, `net9.0` eller `net10.0`) och utlösarmallen för den första funktionen. Välj **OK**.
3. Vänta. Ett riktigt `func init` och `func new` tog vardera ungefär 30 sekunder på en Mac med Apple silicon. Raden längst ned i fönstret säger ”Created” med projektets mapp när det är klart.
4. Öppna den nya `.csproj`-filen med **Arkiv > Öppna > Lösning**.

**New Function...** lägger till en funktion i det projekt i den öppna lösningen som har en `host.json`.

## Kör det {#run-it}

Välj **Run (func start)**. Det startar `func start` i panelen **Terminal**, i projektets mapp, och kräver en betrodd mapp. Terminalen listar funktionerna och deras adresser; en HTTP-funktion svarar på `http://localhost:7071/api/<name>`.

**Start Azurite** kör Azurite i terminalen med dess data i OpenDevelops lokala programdatamapp. **Use Azurite Storage** sätter `AzureWebJobsStorage` till `UseDevelopmentStorage=true` i projektets `local.settings.json`. Ett projekt som skapats av `func init` har redan det värdet, så detta är för projekt som pekar någon annanstans.

## Vad som har provats {#what-was-tried}

Hela vägen följdes i OpenDevelop 6.0 på macOS med Core Tools 4.17.0 och .NET 11 SDK, av ett test som styr utvecklingsmiljön: **New Project...** skapade ett .NET 10-projekt med en HTTP-funktion, projektet öppnades, **New Function...** lade till en timerfunktion, **Use Azurite Storage** sparade inställningen och **Run (func start)** startade projektet i terminalen, där det svarade på `http://localhost:7071/api/Function1` med ”Welcome to Azure Functions!”. Det tog ungefär tre och en halv minut. En andra körning, med Azurite, skapade ett projekt med en timerfunktion, startade Azurite med **Start Azurite** och körde projektet; värden rapporterade att den kördes. En tredje körning skapade ett projekt med en köfunktion, lade ett meddelande i dess kö, körde projektet, och funktionen tog meddelandet ur kön. Utan Azurite stannar samma slags projekt vid start med ”Connection refused” på port 10000. Andra mallar har provats endast för hand utanför utvecklingsmiljön, och Windows och Linux har inte provats.
