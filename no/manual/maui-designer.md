# .NET MAUI-designer

.NET MAUI-designeren viser en MAUI-side som et bilde du kan endre, på macOS, Windows og Linux.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver. Programmene som tegner sidene, er egne programmer under GPL 3.0; pakken oppgir kildekoden deres.

## Dette trenger du {#what-you-need}

- **macOS:** ingenting mer.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 eller nyere.

Uten Windows App Runtime eller GTK kan du redigere XAML-koden for en side, men den tegnes ikke.

## Designe en side {#design-a-page}

Åpne `.xaml`-filen til en MAUI-side og velg visningen **Design**.

- Klikk på et element for å velge det. Panelet **Egenskaper** og **Document Outline** følger med.
- Dra et element fra **Verktøykasse** inn på siden.
- Dra et element for å flytte det. Dra et håndtak for å endre størrelsen. I et stablet oppsett endrer flytting rekkefølgen.
- Slett, klipp ut, kopier, lim inn og angre virker med tastene og hurtigmenyen.
- Dobbeltklikk på en tekst for å endre den på stedet.
- Listen over bildet har størrelsene for en telefon, et nettbrett og en datamaskin, og det lyse og mørke temaet.

Hver endring skrives til XAML-koden til siden.

## Kjente problemer {#known-issues}

- Med bildet og XAML side om side viser XAML en endring først etter at du klikker inn i den. Endringen går ikke tapt.
- MAUI XAML har ingen fullføring.
- Forhåndsvisninger i Android-emulatoren og iOS Simulator er ikke inkludert.
- På to skjermer med ulik skalering kan bildet se uskarpt ut på én av dem.

## Hva som ble prøvd {#what-was-tried}

Utviklerne installerte tillegget med Tilleggsadministrasjon i OpenDevelop 6.0.2 på Ubuntu (ARM64). Siden ble tegnet med GTK, en knapp ble valgt, teksten endret og filen lagret. På Windows brukte de musen til å velge, flytte og endre størrelsen på en knapp og til å angre, med et bygg fra like før utgivelsen. På macOS prøvde de et tidligere bygg i OpenDevelop 6.0.1. Jeg har ikke prøvd dette tillegget.
