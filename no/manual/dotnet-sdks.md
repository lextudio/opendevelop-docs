# .NET-kjøretiden og .NET SDK

OpenDevelop bruker .NET i to adskilte roller. Denne siden forklarer dem, slik at du vet hvilken installasjon et problem kommer fra. For å velge en SDK, se [Installere OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Åpne et prosjekt du allerede har](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Kjøretiden kjører IDE-en {#the-runtime-runs-the-ide}

OpenDevelop er selv et .NET-program. Det trenger .NET 11-kjøretiden, og det velger den når det starter. Dette valget bestemmer bare hvordan IDE-en kjører. Det bestemmer ikke hvordan prosjektene dine bygges.

## SDK-en bygger prosjektene dine {#the-sdk-builds-your-projects}

Gjenoppretting, bygging, kjøring, feilsøking og testing bruker SDK-en som er valgt i **Verktøy > Alternativer > Generelt > .NET SDK**. Hvis du ikke har valgt noen, bruker OpenDevelop SDK-en fra .NET-installasjonen det startet med.

OpenDevelop leter ikke etter en annen SDK når en bygging mislykkes. Hvis et prosjekt trenger en nyere SDK, velger du en i alternativene; det er det eneste stedet valget gjøres. Miljøvariabler som `DOTNET_ROOT` overstyrer det heller ikke.

## Hvorfor de to holdes adskilt {#why-the-two-are-kept-apart}

Én bygging bruker én SDK fra start til slutt. Når deler av to installasjoner blandes i én bygging, kan MSBuild mislykkes med feil som ikke peker i nærheten av årsaken, for eksempel `MSB4018` eller `MSB4216`. Å holde byggingen til den valgte SDK-en unngår det, og gjør at en bygging i OpenDevelop oppfører seg som `dotnet build` med den samme SDK-en.
