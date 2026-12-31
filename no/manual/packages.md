# NuGet-pakker

En NuGet-pakke er et bibliotek du legger til i et prosjekt. OpenDevelop legger til, oppdaterer og fjerner pakker i vinduet **Administrer pakker** og skriver resultatet inn i prosjektfilen.

Disse trinnene ble prøvd på macOS med et Windows Forms-prosjekt og pakkekilden nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Bruk en NuGet-pakke](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Legge til en pakke {#add-a-package}

1. Merk prosjektet i panelet **Prosjekter**.
2. Velg **Prosjekt > Administrer pakker**. Vinduet åpnes på fanen **Tilgjengelige** med en liste over populære pakker.
3. Skriv et navn i søkeboksen og trykk på Enter, eller velg en pakke fra listen. Ruten til høyre viser detaljer om den merkede pakken, for eksempel forfatteren, versjonen, lisensen og avhengighetene.
4. Trykk på **Legg til** på raden til pakken.

![Vinduet Administrer pakker på fanen Tilgjengelige](../../manual/images/manage-packages.png)

OpenDevelop legger til en linje i prosjektfilen, for eksempel:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Pakken gjenopprettes neste gang du bygger. **Prosjekt > Gjenopprett pakker** laster ned pakkene et prosjekt refererer til, uten å bygge. Inntil da sier fanen **Installerte** «Not restored yet» for pakken.

**Gjenopprett pakker** bruker SDK-en du valgte i **Verktøy > Alternativer > Generelt > .NET SDK**. Det kjører ikke i [begrenset modus](workspace-trust.md). Jeg prøvde begge deler på macOS.

## Fjerne eller oppdatere en pakke {#remove-or-update-a-package}

Fanen **Installerte** lister opp pakkene i prosjektet. Trykk på **Fjern** på en rad for å ta ut en pakke; linjen fjernes fra prosjektfilen. Fanen **Oppdateringer** lister opp pakkene som har en nyere versjon. Den var tom i testen, så oppdatering ble ikke prøvd.

Vinduet har flere faner: **Nylig brukt**, **Avhengigheter**, **Konsolider** og **Sentrale pakker**. De ble ikke prøvd.

## Pakker i hele løsningen {#solution-packages}

Fra 6.0.1 virker **Administrer pakker** også på alle prosjektene samlet. Merk løsningen i panelet **Prosjekter**, høyreklikk på den og velg **Administrer pakker...**. Det virker på prosjekter i SDK-stil. En løsning med ett prosjekt regnes som det prosjektet.

- **Installerte** har én rad for hver pakke, med den høyeste versjonen som et prosjekt bruker. Detaljene lister opp prosjektene og versjonene deres.
- **Oppdateringer** lister opp en pakke så snart ett prosjekt henger etter. **Oppdater alle** oppdaterer alle prosjekter som henger etter.
- **Administrer** på en rad lister opp prosjektene, hvert med en avmerkingsboks. I **Installerte** og **Tilgjengelige** betyr et merke at prosjektet har pakken: sett merket for å installere pakken, fjern det for å avinstallere den. Et prosjekt som har pakken, beholder versjonen sin. Bruk **Oppdateringer** eller **Konsolider** for å endre versjonen. I **Oppdateringer** kan du bare merke av prosjekter som har en eldre versjon.

Hvis løsningen holder versjonene sine i `Directory.Packages.props`, endrer en oppdatering den felles versjonen. Den gjelder da også for prosjekter du ikke merket av, og de gjenopprettes ved neste bygging. Et prosjekt med `VersionOverride` endrer bare sin egen versjon. Disse versjonene vises også i pakkebehandleren, i panelet **Prosjekter** og i panelet **Egenskaper**.

Et prosjekt med flere `PackageReference`-oppføringer for én pakke, for eksempel én for hvert målrammeverk, blir ikke oppdatert. Meldingen ber deg redigere prosjektfilen. `packages.config` støttes ikke her.

## Mens en operasjon pågår {#package-operations}

Fra 6.0.1 sier linjen nederst i vinduet hva som skjer, med en fremdriftslinje over. Den nevner hver endring og nummeret på den, for eksempel **Oppdaterer Serilog til 4.4.2 i Lib (2 av 4)**. Alle prosjektene endres først og gjenopprettes deretter samlet. Under gjenopprettingen viser linjen tiden og den siste linjen av utdataene.

Trykk på **Avbryt** ved siden av linjen, eller på Escape, for å stoppe. Det som er gjenopprettet til da, blir stående, og resten settes tilbake. Å lukke vinduet avbryter ikke.

Hvis et prosjekt ikke kan gjenopprettes, settes filen tilbake til slik den var før, som i Visual Studio. De andre prosjektene forblir endret. I `Directory.Packages.props` settes versjonene som det mislykkede prosjektet bruker, tilbake, for alle prosjekter. OpenDevelop overskriver ikke en fil som har andre endringer, og meldingen sier fra om det.

## Pakkekilder {#package-sources}

Rullegardinlisten over søkeboksen velger hvor det søkes. Listen er den i **Verktøy > Alternativer > Pakkehåndtering > Pakkekilder**. Merk av for **Ta med forhåndsutgivelser** for å se forhåndsversjoner; dette ble ikke prøvd.

## Kontrollen av signaturer {#signatures}

NuGet kontrollerer signaturen til en pakke før den installeres. Når denne kontrollen mislykkes på datamaskinen din selv om pakken er god, kan du slå den av, på macOS og Linux: Merk av for **Ikke kontroller signaturene til NuGet-pakker** i **Verktøy > Alternativer > Pakkehåndtering > Generelt**. Uten kontrollen merker ingen en forfalsket eller endret pakke, så la den være på med mindre du trenger dette. På Windows kontrollerer NuGet alltid. Jeg prøvde ikke dette alternativet.

## Package Manager Console {#the-package-manager-console}

**Vis > Pakkehåndteringskonsoll** åpner en fane i panelet **Terminal** med navnet «Package Manager Console» og navnet på prosjektet. Den åpnet seg og viste en tom ledetekst. Hva den godtar, ble ikke prøvd.
