# UI-rammeverk

OpenAvalon bringer en velkjent WPF-programmeringsmodell til mål på skrivebord, mobil og nettleser. OpenDevelop selv bruker OpenAvalon til å kjøre den WPF-baserte IDE-en på Windows, macOS og Linux. OpenAvalon-pakkene er forhåndsutgivelser; test programmet ditt på hvert mål før du planlegger en utgivelse.

[Utforsk OpenAvalon](/no/openavalon/) for å se hva det tilbyr på hver plattform.

## Begynn her {#start-here}

1. [Ditt første OpenAvalon-program](first-program.md): lag et lite program og kjør det på systemet ditt.
2. [Migrere et WPF- eller Windows Forms-program](migrating.md): endre et eksisterende prosjekt trinn for trinn.
3. [OpenAvalon](openavalon.md): hva det tilbyr, inkludert XAML-kompilering, verter for mobil og nettleser, tilgjengelighet og utskrift.
4. [Bruke OpenAvalon-pakkene](use-openavalon.md): legg til pakkekilden og slå på XAML-kildegeneratoren.

## Hva det består av {#what-it-is-made-of}

OpenAvalon kjører WPF-programmer og Windows Forms-programmer på Windows, macOS og Linux, og WPF-programmer på iOS, Android og i nettleseren, i WebAssembly. Et program kan bruke WPF, Windows Forms eller begge. Grafikkmotoren under dem tegner med Metal, Vulkan eller Direct3D 12, og i nettleseren med WebGPU. Vanligvis velger du ikke delene selv: `OpenAvalon.Sdk` har dem med seg.

OpenAvalon vedlikeholdes av LeXtudio, som OpenDevelop. Den egne koden bruker [MIT-lisensen](https://github.com/lextudio/openavalon/blob/main/LICENSE); [merknadene om tredjeparter](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) lister opp prosjektene den inneholder, og lisensene deres.

## Hvor det kommer fra {#where-it-comes-from}

OpenAvalon samler koden fra tre prosjekter med åpen kildekode av Wiesław Šoltés: LibreWPF, LibreWinForms og ProGPU. De har MIT-lisens, og vi er takknemlige for dem. LeXtudio legger til eget designarbeid og egne patcher, tar inn nytt arbeid fra disse prosjektene, tilbyr endringene sine tilbake til dem og publiserer pakker som passer til hverandre.

## Sammenlignet med Microsofts WPF og Windows Forms {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systemer | Windows | Windows, macOS og Linux |
| Tilstand | Støttet produkt | Forhåndsversjon |
| Del av .NET SDK | Ja | Nei, prosjektfilen navngir pakken `OpenAvalon.Sdk` |
| Utskrift og tilgjengelighet | Ja | Varierer etter distribusjon og plattform; se [OpenAvalon](openavalon.md) |

OpenDevelop virker med begge. For et nytt prosjekt bør du vurdere å begynne med `OpenAvalon.Sdk`, også når programmet først og fremst er for Windows: Det virker best med OpenDevelop. Prosjektmalene følger med, designvisningen virker på Windows, macOS og Linux, og programmet kan kjøre på de andre systemene senere. [Ditt første OpenAvalon-program](first-program.md) viser hvordan du begynner.

Velg Microsofts versjon hvis du trenger et støttet produkt framfor en forhåndsversjon. Designvisningen for et prosjekt som bruker den, er bare tilgjengelig på Windows.

## Få hjelp {#getting-help}

Spørsmål, ideer og feilrapporter er alle velkomne som [saker på GitHub i OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), enten de handler om IDE-en eller om OpenAvalon. Ta med pakkeversjonen, operativsystemet og arkitekturen og et lite program som gjenskaper problemet.
