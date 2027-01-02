# Azure Functions

De invoegtoepassing Azure Functions maakt Azure Functions-projecten met de Azure Functions Core Tools (`func`), voegt functies toe, voert ze op uw computer uit en start de opslagemulator Azurite. Alles wordt lokaal uitgevoerd: u hebt geen Azure-account nodig en er wordt niets in Azure geïmplementeerd.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft.

## Wat u eerst nodig hebt {#what-you-need-first}

- De [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versie 4. De invoegtoepassing maakt projecten voor het geïsoleerde werkermodel met .NET 8, .NET 9 of .NET 10.
- Een [.NET SDK](dotnet-sdks.md) voor het framework dat u kiest.
- Om timer-, wachtrij- en blob-functies uit te voeren, die een opslagverbinding nodig hebben: [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), bijvoorbeeld via `npm install -g azurite`. HTTP-functies hebben dit niet nodig.

## OpenDevelop vertellen waar de hulpprogramma’s staan {#tell-opendevelop-where-the-tools-are}

Als `func` of Azurite is geïnstalleerd op een plek waar de invoegtoepassing niet zoekt, kiest u het onder **Extra > Opties > Hulpprogramma's > Azure Functions**. Elk vak toont wat de automatische zoekopdracht vindt; laat het leeg om dat te gebruiken. Een bestand dat u kiest, wordt als enige gebruikt: als het niet bestaat, zegt het venster Azure Functions dat.

## Een project maken {#create-a-project}

1. Kies **Extra > Azure Functions...**. De statusregel toont welke van `func`, de .NET SDK en Azurite zijn gevonden.
2. Kies **Nieuw project...** en vul het formulier in: de map waarin het project moet worden gemaakt (**Bladeren...** kiest deze), de projectnaam, het doelframework (`net8.0`, `net9.0` of `net10.0`) en de triggersjabloon van de eerste functie. Kies **OK**.
3. Wacht. Een echte `func init` en `func new` duurden elk ongeveer 30 seconden op een Mac met Apple silicon. De regel onderaan het venster zegt "Created" met de map van het project wanneer het klaar is.
4. Open de nieuwe `.csproj` met **Bestand > Openen > Oplossing**.

**New Function...** voegt een functie toe aan het project van de geopende oplossing dat een `host.json` heeft.

## Uitvoeren {#run-it}

Kies **Run (func start)**. Dit start `func start` in het venster **Terminal**, in de map van het project, en heeft een vertrouwde map nodig. De terminal toont de functies en hun adressen; een HTTP-functie antwoordt op `http://localhost:7071/api/<name>`.

**Start Azurite** voert Azurite uit in de terminal met de gegevens in de lokale map voor toepassingsgegevens van OpenDevelop. **Use Azurite Storage** stelt `AzureWebJobsStorage` in op `UseDevelopmentStorage=true` in `local.settings.json` van het project. Een project dat met `func init` is gemaakt, heeft die waarde al, dus dit is voor projecten die ergens anders naar verwijzen.

## Wat is uitgeprobeerd {#what-was-tried}

Het hele traject is in OpenDevelop 6.0 op macOS met Core Tools 4.17.0 en de .NET 11 SDK gevolgd, door een test die de IDE aanstuurt: **New Project...** maakte een .NET 10-project met een HTTP-functie, het project werd geopend, **New Function...** voegde een timerfunctie toe, **Use Azurite Storage** behield de instelling en **Run (func start)** startte het project in de terminal, waar het op `http://localhost:7071/api/Function1` antwoordde met "Welcome to Azure Functions!". Het duurde ongeveer drieënhalve minuut. Een tweede uitvoering, met Azurite, maakte een project met een timerfunctie, startte Azurite met **Start Azurite** en voerde het project uit; de host meldde dat het draaide. Een derde uitvoering maakte een project met een wachtrijfunctie, zette een bericht in de wachtrij, voerde het project uit, en de functie haalde het bericht uit de wachtrij. Zonder Azurite stopt hetzelfde soort project bij het opstarten met "Connection refused" op poort 10000. Andere sjablonen zijn alleen met de hand buiten de IDE uitgeprobeerd, en Windows en Linux zijn niet uitgeprobeerd.
