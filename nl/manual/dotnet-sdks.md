# De .NET-runtime en de .NET SDK

OpenDevelop gebruikt .NET in twee afzonderlijke rollen. Deze pagina legt ze uit, zodat u weet uit welke installatie een probleem komt. Zie [OpenDevelop installeren](installation.md#choose-the-net-sdk) om een SDK te kiezen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een project openen dat u al hebt](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## De runtime voert de IDE uit {#the-runtime-runs-the-ide}

OpenDevelop is zelf een .NET-programma. Het heeft de .NET 11-runtime nodig en kiest die runtime bij het starten. Deze keuze bepaalt alleen hoe de IDE draait. Ze bepaalt niet hoe uw projecten worden gebouwd.

## De SDK bouwt uw projecten {#the-sdk-builds-your-projects}

Herstellen, bouwen, uitvoeren, debuggen en testen gebruiken de SDK die is geselecteerd in **Extra > Opties > Algemeen > .NET SDK**. Als u er geen hebt geselecteerd, gebruikt OpenDevelop de SDK van de .NET-installatie waarmee het is gestart.

OpenDevelop gaat niet op zoek naar een andere SDK wanneer een build mislukt. Als een project een nieuwere SDK nodig heeft, selecteert u er een in de opties; dat is de enige plek waar de keuze wordt gemaakt. Omgevingsvariabelen zoals `DOTNET_ROOT` overschrijven dat ook niet.

## Waarom de twee gescheiden blijven {#why-the-two-are-kept-apart}

Eén build gebruikt van begin tot eind één SDK. Wanneer delen van twee installaties in één build worden gemengd, kan MSBuild mislukken met fouten die nergens in de buurt van de oorzaak wijzen, zoals `MSB4018` of `MSB4216`. Door de build bij de geselecteerde SDK te houden, wordt dat voorkomen en gedraagt een build in OpenDevelop zich als `dotnet build` met dezelfde SDK.
