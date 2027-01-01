# Prosjekttyper og språk

**Fil > Ny > Løsning** åpner vinduet for nytt prosjekt. Malene i det kommer fra .NET SDK-en som er valgt i **Verktøy > Alternativer > Generelt > .NET SDK**, så listen er den `dotnet new list` viser for den SDK-en. Maler du legger til med `dotnet new install`, vises også.

Vinduet har to trinn: Først velger du en mal, deretter gir du prosjektet navn og setter det opp. Denne siden beskriver vinduet i OpenDevelop 6.0 på macOS. Eldre versjoner hadde én enkelt side.

## Trinn 1: velg en mal {#step-1-choose-a-template}

![Det første trinnet i vinduet for nytt prosjekt, med søket begrenset til Console App](../../manual/images/new-project.png)

Hver mal listes opp med ikonet, beskrivelsen og en linje med språkene og taggene, for eksempel `C# · F# · VB · Common · Console`. Linjen under listen sier hvor mange maler som vises.

- **Søkeboksen.** Skriv en del av et navn, et kortnavn, en beskrivelse eller en tagg, for eksempel `console` eller `blazor`. Boksen viser hurtigtasten Ctrl+E, som jeg ikke prøvde. Med `console` sto det på linjen «1 of 238 template(s) match.» Når IDE-en kjører på et annet språk, har malene i SDK-en navn på det språket hvis SDK-en har dem. Boksen finner da ikke det engelske navnet, men fortsatt kortnavnet, for eksempel `console`, `classlib`, `xunit` eller `webapi`.
- **Venstre side.** **Prosjekttype** begrenser listen til én gruppe: **Konsoll**, **Skrivebord**, **Web**, **Mobil**, **Bibliotek**, **Test**, **Sky og tjenester**, **AI** eller **Annet**. **Plattform** begrenser den til malene for **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** eller **Tizen**. **Alle prosjekttyper** viser alt; på bygget som ble brukt for denne siden, var det 55 oppføringer. Etter at du har opprettet et prosjekt, lister en oppføring **Nylig brukt** øverst opp malene du har brukt. Vinduet husker også gruppen du valgte sist.
- **Språkboksen.** Boksen ved siden av søkefeltet filtrerer etter språk. Den står i utgangspunktet på **Alle språk**. Jeg kunne ikke kontrollere hvilke valg den tilbyr, fordi testverktøyet ikke kan lese den åpne listen.

Velg en mal og velg **Neste**.

## Trinn 2: sett opp prosjektet {#step-2-set-up-the-project}

![Det andre trinnet i vinduet for nytt prosjekt for Console App](../../manual/images/new-project-configure.png)

Tittelen navngir malen og språket, for eksempel «Configure your new project: Console App (C#)».

1. Skriv inn **Prosjektnavn** og kontroller **Plassering**, særlig første gang. **Løsningsnavn** følger prosjektnavnet med mindre du endrer det. Linjen nederst, **Create in**, viser mappen som blir opprettet.
2. La **Lag katalog for løsning** være avmerket for å legge løsningsfilen i en egen mappe.
3. **Språk** viser språket til malen, med .NET-versjonen, for eksempel `C# (.NET 10)`.
4. Angi **Malalternativer** hvis du trenger det. Det er alternativene til selve malen. Console App tilbyr for eksempel **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** og **Enable native AOT publish**. **Additional template options (advanced)** tar imot alle andre alternativer slik du ville skrevet dem etter `dotnet new`.
5. Velg **Opprett**. Med et tomt prosjektnavn er knappen deaktivert. **Tilbake** går til det første trinnet.

Da jeg valgte **Opprett**, skrev OpenDevelop `HelloWorld.slnx` og prosjektmappen. Før det åpnet løsningen, spurte det om jeg stoler på mappen; se [Ditt første prosjekt](first-project.md#open-a-project-you-already-have).

## Prosjekter som ikke er .NET-prosjekter {#folder-projects}

Fra 6.0.1 kan Nytt prosjekt også lage et prosjekt som en løsning ikke kan inneholde, for eksempel et Lazarus-prosjekt. OpenDevelop har selv ingen slik mal; den kommer fra en utvidelse, eller du har lagt den til med `dotnet new install`.

For en slik mal skriver OpenDevelop ingen løsning og skjuler feltene for løsningen. Det nye prosjektet åpnes som en mappe, slik som med [Åpne en mappe](projects.md#open-a-folder). La **Lag katalog for prosjekt** være valgt for å legge prosjektet i en mappe med prosjektets navn; uten dette havner filene direkte på plasseringen. Disse malene vises ikke når du legger til et prosjekt i en åpen løsning.

Hvis du skriver en slik mal, gir du den taggen `"opens": "folder"` i `template.json`.

## Hvilken mal til hvilken oppgave {#which-template-for-which-job}

| Du vil ha | Se etter |
|---|---|
| Et kommandolinjeprogram | **Console App** |
| Et bibliotek for å dele kode | **Class Library** |
| En skrivebordsapp for Windows | **WPF Application** eller **Windows Forms App**; se [UI-rammeverk](../ui-framework/README.md) |
| En WPF-app for Windows, macOS og Linux | **WPF Application (OpenAvalon)**. Prøvd på macOS: Den bygger, starter med F5 og åpnes i designeren |
| Et nettsted eller en tjeneste | **ASP.NET Core**-maler, **Blazor Web App**, **Web API**, **Worker Service** |
| Tester | Testprosjekter for **xUnit**, **MSTest** eller **NUnit**; se [Enhetstesting](unit-testing.md) |
| En telefonapp eller en app for flere plattformer | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Fra 6.0.1 står malene for Microsofts WPF og Windows Forms sist i listen på macOS og Linux, er merket **Bare Windows** og oppgir OpenAvalon-malen som kjører overalt. Når du oppretter et slikt prosjekt der, spør OpenDevelop om `EnableWindowsTargeting` skal legges til, noe prosjektet trenger for å bygges utenfor Windows. **Avbryt** går tilbake til vinduet.

Designerne for WPF og Windows Forms er beskrevet i [Visuelle designere](designers.md).
