# .NET-körmiljön och .NET SDK

OpenDevelop använder .NET i två skilda roller. Den här sidan förklarar dem, så att du vet vilken installation ett problem kommer från. För att välja ett SDK, se [Installera OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Öppna ett projekt som du redan har](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Körmiljön kör utvecklingsmiljön {#the-runtime-runs-the-ide}

OpenDevelop är självt ett .NET-program. Det behöver .NET 11-körmiljön och väljer den när det startar. Det valet avgör bara hur utvecklingsmiljön körs. Det avgör inte hur dina projekt byggs.

## SDK:t bygger dina projekt {#the-sdk-builds-your-projects}

Återställning, bygge, körning, felsökning och testning använder det SDK som är valt under **Verktyg > Inställningar > Allmänt > .NET SDK**. Om du inte har valt något använder OpenDevelop SDK:t i den .NET-installation som det startade med.

OpenDevelop letar inte efter ett annat SDK när ett bygge misslyckas. Om ett projekt kräver ett nyare SDK väljer du ett i inställningarna; det är den enda plats där valet görs. Inte heller miljövariabler som `DOTNET_ROOT` åsidosätter det.

## Varför de två hålls isär {#why-the-two-are-kept-apart}

Ett bygge använder ett SDK från början till slut. När delar från två installationer blandas i ett bygge kan MSBuild misslyckas med fel som inte pekar i närheten av orsaken, till exempel `MSB4018` eller `MSB4216`. Att hålla bygget till det valda SDK:t undviker det och gör att ett bygge i OpenDevelop beter sig som `dotnet build` med samma SDK.
