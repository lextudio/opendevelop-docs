# NuGet-pakker

En NuGet-pakke er et bibliotek du legger til i et prosjekt. OpenDevelop legger til, oppdaterer og fjerner pakker i vinduet **Administrer pakker** og skriver resultatet inn i prosjektfilen.

Disse trinnene ble prøvd på macOS med et Windows Forms-prosjekt og pakkekilden nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Use a NuGet package](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Legge til en pakke {#add-a-package}

1. Merk prosjektet i panelet **Prosjekter**.
2. Velg **Prosjekt > Administrer pakker**. Vinduet åpnes på fanen **Tilgjengelige** med en liste over populære pakker.
3. Skriv et navn i søkeboksen og trykk på Enter, eller velg en pakke fra listen. Ruten til høyre viser detaljer om den merkede pakken, for eksempel forfatteren, versjonen, lisensen og avhengighetene.
4. Trykk på **Legg til** på raden til pakken.

![Vinduet Administrer pakker på fanen Tilgjengelige](../../manual/images/manage-packages.png)

OpenDevelop legger til en linje i prosjektfilen, for eksempel:

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Pakken gjenopprettes neste gang du bygger. **Prosjekt > Gjenopprett pakker** laster ned pakkene et prosjekt refererer til, uten å bygge. Inntil da sier fanen **Installerte** «Not restored yet» for pakken.

**Gjenopprett pakker** bruker SDK-en du valgte i **Verktøy > Alternativer > Generelt > .NET SDK**. Det kjører ikke i [begrenset modus](workspace-trust.md). Jeg prøvde begge deler på macOS.

## Fjerne eller oppdatere en pakke {#remove-or-update-a-package}

Fanen **Installerte** lister opp pakkene i prosjektet. Trykk på **Fjern** på en rad for å ta ut en pakke; linjen fjernes fra prosjektfilen. Fanen **Oppdateringer** lister opp pakkene som har en nyere versjon. Den var tom i testen, så oppdatering ble ikke prøvd.

Vinduet har flere faner: **Nylig brukt**, **Avhengigheter**, **Konsolider** og **Sentrale pakker**. De ble ikke prøvd.

## Pakkekilder {#package-sources}

Rullegardinlisten over søkeboksen velger hvor det søkes. Listen er den i **Verktøy > Alternativer > Pakkehåndtering > Pakkekilder**. Merk av for **Ta med forhåndsutgivelser** for å se forhåndsversjoner; dette ble ikke prøvd.

## Kontrollen av signaturer {#signatures}

NuGet kontrollerer signaturen til en pakke før den installeres. Når denne kontrollen mislykkes på datamaskinen din selv om pakken er god, kan du slå den av, på macOS og Linux: Merk av for **Ikke kontroller signaturene til NuGet-pakker** i **Verktøy > Alternativer > Pakkehåndtering > Generelt**. Uten kontrollen merker ingen en forfalsket eller endret pakke, så la den være på med mindre du trenger dette. På Windows kontrollerer NuGet alltid. Jeg prøvde ikke dette alternativet.

## Package Manager Console {#the-package-manager-console}

**Vis > Pakkehåndteringskonsoll** åpner en fane i panelet **Terminal** med navnet «Package Manager Console» og navnet på prosjektet. Den åpnet seg og viste en tom ledetekst. Hva den godtar, ble ikke prøvd.
