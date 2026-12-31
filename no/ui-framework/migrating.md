# Migrere et WPF- eller Windows Forms-program

For mange programmer er migreringen til [OpenAvalon](openavalon.md) én linje i prosjektfilen. Denne siden gjør det i OpenDevelop med to små eksempler. Bildene er fra macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Kjør et WPF- eller Windows Forms-program på alle systemer](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Før du begynner {#before-you-start}

- Bruk OpenDevelop 6.0.0 eller nyere.
- Commit arbeidet ditt, slik at du kan gå tilbake.
- Prosjektfilen må være i SDK-stil: Den første linjen navngir en `Sdk`. [Konverter et gammelt prosjekt](../manual/projects.md#sdk-style) på Windows først.
- Prosjektet må være rettet mot .NET 10 eller .NET 11. Hvis det er rettet mot .NET Framework eller en eldre .NET, oppgraderer du det på Windows først og kontrollerer at det fortsatt virker.
- Se etter delene i [Hva som krever mer arbeid](#what-needs-more-work).

## WPF {#wpf}

Eksemplet er [TipCalculator](../../ui-framework/samples/TipCalculator), et vindu med en tekstboks, en glidebryter og databinding.

### 1. Åpne prosjektet {#1-open-the-project}

Velg **Fil > Åpne > Prosjekt/løsning** og velg `TipCalculator.csproj`. På macOS og Linux sier designvisningen av `MainWindow.xaml` at den ikke kan vise et prosjekt for Microsofts WPF:

![Designvisningen sier at prosjektet bruker Microsoft WPF, som bare kjører på Windows](../../ui-framework/images/wpf-before.png)

**Bygg > Bygg løsning** mislykkes der også. Panelet **Feilliste** sier at et prosjekt rettet mot Windows ikke kan bygges på dette operativsystemet. På Windows virker begge deler.

### 2. Endre SDK-en {#2-change-the-sdk}

Høyreklikk på prosjektet i panelet **Prosjekter** og velg **Rediger prosjektfil**. Endre den første linjen og ingenting annet:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Lagre filen. OpenDevelop laster inn prosjektet på nytt.

![Prosjektfilen med den nye første linjen, og feilene fra siste bygg under den](../../ui-framework/images/wpf-project-file.png)

Målrammeverket forblir `net10.0-windows`, og `UseWPF` blir også. Programmet kjører likevel på alle systemer.

### 3. Bygge og se på vinduet {#3-build-and-look-at-the-window}

Velg **Bygg > Bygg løsning**. Den første byggingen laster ned OpenAvalon. Designvisningen av `MainWindow.xaml` viser da vinduet, og linjen under navngir OpenAvalon:

![Designvisningen viser vinduet til tipskalkulatoren](../../ui-framework/images/wpf-after.png)

### 4. Kjøre det {#4-run-it}

Velg **Feilsøking > Kjør uten feilsøker**. XAML- og C#-filene er fortsatt de samme som før.

## Windows Forms {#windows-forms}

Eksemplet er [Notes](../../ui-framework/samples/Notes), et skjema med en tekstboks, en knapp og en liste. Trinnene er de samme, og det er den samme linjen:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` og målrammeverket blir som de er.

Etter byggingen viser designvisningen skjemaet:

![Designvisningen viser skjemaet til notatprogrammet](../../ui-framework/images/winforms-after.png)

## Løsninger med flere prosjekter {#solutions-with-several-projects}

Skriv versjonen én gang, i en `global.json`-fil i mappen til løsningen:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Prosjektene bruker da `Sdk="OpenAvalon.Sdk"` uten en versjon. Hvis du allerede har en `global.json`, legger du `msbuild-sdks`-delen til i den. Endre hvert prosjekt som bruker WPF eller Windows Forms. Prosjekter som ikke bruker noen av dem, forblir som de er.

## Hvis redigeringsprogrammet fortsatt viser feil {#if-the-editor-still-shows-errors}

Bygg løsningen. Redigeringsprogrammet kan merke typene i den nye SDK-en, og andre navn, som feil til en bygging har lastet ned pakkene og laget den manglende koden.

## Hva som krever mer arbeid {#what-needs-more-work}

Et program som bygger, er ikke ferdig. Disse delene er avhengige av Windows, så se på dem én etter én:

| Programmet ditt bruker | Hva du kan vente deg |
|---|---|
| Windows-funksjoner gjennom `DllImport`, vindushåndtak (`HWND`) eller COM | De finnes ikke på macOS og Linux. Erstatt dem, eller kall dem bare på Windows. |
| `D3DImage`, Direct3D eller innebygde kontroller inne i et vindu | Ikke portabelt. Planlegg en erstatning. |
| Utskrift i et WPF-program | Bruker CUPS på macOS og Linux. Test det med dine egne dokumenter. |
| Utskrift i et Windows Forms-program | Virker bare på Windows. Fra 12.0.0-preview.225 åpnes forhåndsvisningen av utskriften på macOS og Linux også, men knappen **Print** mislykkes der. |
| `NotifyIcon`, et ikon i varslingsområdet | Programmet kjører på macOS og Linux, men det vises ikke noe ikon der. Ikke gjør det til den eneste måten å åpne eller lukke et vindu på. |
| `RenderTargetBitmap`, for eksempel for å lagre et vindu som et bilde | Virket i et lite program på macOS. Test det på de andre systemene. |
| Skjermlesere og andre tilgjengelighetsverktøy | Delvis på Windows og macOS, og ingenting på Linux ennå. |
| Biblioteker fra andre selskaper | Mange virker uten endringer. Test hvert av dem, fremfor alt hvis det kaller Windows selv. |
| Filbaner | Bruk `Path.Combine`. Filnavn skiller mellom store og små bokstaver på de fleste Linux-systemer. |

[Hva OpenAvalon tilbyr](openavalon.md#what-openavalon-provides) har tilstanden til hver del.

Test deretter programmet på hvert system du vil støtte.

Hvis noe virker med Microsofts versjon, men ikke her, må du gjerne [opprette en sak](README.md#getting-help) med et lite program som viser det.

Jeg prøvde begge eksemplene i en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i IDE-en: Med .NET 11 bygget de, åpnet seg i designeren og startet. Med .NET 10 bygget de og startet. Det var med 12.0.0-preview.220. Med 12.0.0-preview.242 bare bygget jeg dem. Jeg prøvde ikke Windows og Linux.
