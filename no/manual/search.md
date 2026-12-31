# Søk

**Søk > Finn** (Ctrl+Shift+F) åpner vinduet **Finn i filer**. Det søker i teksten i filene i løsningen din og viser treffene i panelet **Søkeresultater**. For å gi et symbol nytt navn, se [Redigere kode](editor.md).

Disse trinnene ble prøvd på macOS med TipCalculator-eksemplet fra [Ditt første OpenAvalon-program](../ui-framework/first-program.md). Vinduet og alternativene ble prøvd på nytt i en testversjon av 6.0.0, som nevnt nedenfor; tidligere tester ble gjort i 5.9.8.

## Vinduet Finn i filer {#the-find-in-files-window}

![Vinduet Finn i filer](../../manual/images/find-in-files.png)

| Felt | Hva det gjør |
|---|---|
| **Søk etter** | Teksten det letes etter. Listen husker tidligere søk. |
| **Søk i** | Hvor det letes: **Gjeldende dokument**, **merket tekst**, **alle åpne dokumenter**, **hele prosjektet** eller **hele løsningen**. |
| **Filtyper** | Et mønster for filnavn, `*.*` i utgangspunktet. |
| **Skill mellom store og små bokstaver** | Skiller `Percent` fra `percent`. Uten det samsvarer begge. |
| **Samsvar med hele ord** | Finner teksten bare som et helt ord. |
| **Bruk regulære uttrykk** | Leser teksten som et regulært uttrykk. |

**Finn alle** kjører søket og lister opp hvert treff. **Finn neste** er ikke tilgjengelig før du har skrevet tekst. I 6.0 skrev jeg `Percent` og trykket på **Finn neste** tre ganger. Hver gang merket redigeringsprogrammet neste treff, uten å skille mellom store og små bokstaver: `percent` på linje 8, `Percent` på linje 18 og `percent` på linje 20 i `Tip.cs`. Vinduet forble åpent imens. Jeg sendte F3 én gang fra et testverktøy etter at vinduet var lukket; merkingen flyttet seg ikke, men verktøyet sender kanskje ikke tasten slik et tastatur gjør, så F3 og **Søk > Finn neste** er ikke bekreftet.

Navnene i **Søk i** kommer fra kildekoden til OpenDevelop; vinduet viste fem oppføringer, og søket i hele løsningen ble prøvd. Alternativene ble prøvd med en testkommando som kjører det samme søket i de åpne filene, med en kopi av eksemplet som hadde en fil `Words.cs` der første linje er `// Percent percent PERCENT PercentX xPercent`:

- Uten **Skill mellom store og små bokstaver** fant et søk etter `Percent` alle skrivemåter, også `PercentX` og `xPercent`. Med det bare den nøyaktige skrivemåten.
- **Samsvar med hele ord** utelot `PercentX` og `xPercent`. Med **Skill mellom store og små bokstaver** også på ble bare det nøyaktige hele ordet funnet.
- Med **Bruk regulære uttrykk** fant `a.b` både `a.b`, `a1b` og `a+b`. Uten det bare `a.b`. Et mønster med en manglende parentes, `(`, ga feilen «Invalid pattern '(' at offset 1. Not enough )'s.» og ingen resultater.
- **Filtyper**: i 5.9.8 hadde dette feltet ingen virkning i testen. I 6.0 fant den samme testkommandoen, kjørt for hele løsningen og for de åpne filene, treff i `.cs`- og `.xaml`-filer med `*.*` og med `*.cs;*.xaml`, bare i `.cs`-filer med `*.cs`, bare i `.xaml`-filer med `*.xaml`, og ingenting med `*.txt`. Deretter skrev jeg de samme mønstrene i feltet **Filtyper** i selve vinduet og trykket på **Finn alle**. Panelet Søkeresultater viste 6 treff for `*.cs`, 2 for `*.xaml`, 8 for `*.cs;*.xaml` og ingen for `*.txt`.


## Panelet Søkeresultater {#the-search-results-pad}

Trykk på **Finn alle**, så åpnes panelet **Søkeresultater** nederst i vinduet.

![Panelet Søkeresultater med treffene for Percent](../../manual/images/search-results.png)

Den øverste linjen sier hva det ble søkt etter, og hvor mange treff det er i hvor mange filer, for eksempel «Occurrences of 'Percent' (8 occurrences in 2 files)». Hvert treff er en linje med linje- og kolonnenummeret i klammer, teksten på linjen med treffet i fet skrift og filen. Uten **Skill mellom store og små bokstaver** fant søket etter `Percent` også `percent`.

Elementet **Verktøy** i Vindu-menyen lister opp panelet Søkeresultater (ikke prøvd i denne versjonen). De to knappene med en pil til slutt på verktøylinjen i panelet utvider og slår sammen alle gruppene. De to knappene med et søkeikon i starten ble ikke prøvd.

## Erstatte {#replace}

**Søk > Erstatt** (Ctrl+H) er det samme vinduet for å endre tekst. Jeg prøvde erstatningen med en testkommando, som gjør det samme arbeidet på teksten i det åpne redigeringsprogrammet og ikke lagrer filen:

- Et regulært uttrykk med en gruppe, `foo\((\d+)\)` erstattet med `bar[$1]`, endret `foo(1)` til `bar[1]` og `foo(22)` til `bar[22]`.
- Med **Skill mellom store og små bokstaver** og **Samsvar med hele ord** endret erstatningen av `Percent` med `Q` bare det ene frittstående `Percent`, ikke `percent`, `PERCENT`, `PercentX` eller `xPercent`.

Selve vinduet, med knappene **Erstatt** og **Erstatt alle**, ble ikke åpnet for denne siden.
