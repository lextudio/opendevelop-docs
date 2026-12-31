---
title: OpenAvalon-utstillingen
description: Virkelige programmer bygget med OpenAvalon, distribusjonen av WPF og Windows Forms med åpen kildekode, for eksempel en IDE og en arbeidsflytdesigner.
---

# OpenAvalon-utstillingen

Disse programmene bruker OpenAvalon. Begge begynte som WPF-programmer for Windows, og begge har åpen kildekode, så du kan lese hvordan de gjorde det.

| Program | Hva det er | Før | Med OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | En IDE for C# og .NET | SharpDevelop, for Windows | Windows, macOS og Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | En designer for arbeidsflyter | .NET Framework 4.5.2, for Windows | .NET 10, for Linux, macOS og Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/no/) er IDE-en som viderefører SharpDevelop, utviklet av LeXtudio. SharpDevelop kjørte bare på Windows. Med OpenAvalon kjører den samme typen WPF-grensesnitt på Windows, macOS og Linux: dokking, koderedigering, designere, feilsøker, terminal og mange verktøyvinduer.

![OpenDevelop med WPF-designeren](../../manual/images/designer.png)

Det er også den største testen av OpenAvalon: [dets egne tester starter den virkelige IDE-en og styrer den](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funksjoner](../features/README.md) · [Kildekode](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) av Andrei Oros viser hvordan du legger en designer for Windows Workflow Foundation inn i ditt eget program. Originalen fra 2014 krever .NET Framework og Windows. I desember 2026 flyttet forfatteren den til .NET 10 og OpenAvalon, med [CoreWF](https://github.com/UiPath/CoreWF) som kjøretid for arbeidsflyter.

![Rehosted Workflow Designer, stoppet ved et stoppunkt i et flytskjema](/openavalon/showcase/rehosted-workflow-designer.png)

*Bilde: Andrei Oros, fra prosjektets repositorium, [MIT-lisensen](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Mer enn før:** den nye versjonen kan feilsøke en arbeidsflyt, med stoppunkter, enkelttrinn og en kallstakk. Originalen kunne ikke det.
- **Åpen kildekode hjelper:** Microsofts egen arbeidsflytdesigner ble aldri portert. Denne er basert på designeren i [tilleggene til OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Hvor den kjører:** Linux, macOS og Windows, slik forfatteren sier i beskrivelsen av prosjektet.

[Kildekode](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Hva som er endret fra Windows-versjonen](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Vis programmet ditt {#show-your-application}

Bruker du OpenAvalon, eller holder du på å flytte et program dit? Pull requests som legger til flere programmer på denne siden, er velkomne, også for arbeid som ikke er ferdig ennå.

Rediger [denne siden](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) i [dokumentasjonsrepositoriet](https://github.com/lextudio/opendevelop-docs) og oppgi:

- hva programmet er, med en lenke til det
- hva det kjørte på før, og på hvilke systemer du har prøvd det med OpenAvalon
- hva som ikke virker ennå, hvis du vet om noe

Du kan legge til et bilde vi kan vise, i `public/openavalon/showcase/`. Engelsk er nok; vi oversetter teksten til kinesisk.

Hvis du helst ikke vil lage en pull request, kan du [opprette en sak](https://github.com/lextudio/openavalon/issues) med den samme informasjonen.

For å ta med et eget WPF-program begynner du med [Migrere et WPF- eller Windows Forms-program](../ui-framework/migrating.md).
