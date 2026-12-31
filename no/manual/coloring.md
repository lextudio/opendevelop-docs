# Slik får koden farger

Denne siden forklarer hvor fargene i redigeringsprogrammet kommer fra. For å endre dem, se [Skrifter, farger og temaer](appearance.md#colors-of-the-code).

## To lag {#two-layers}

Fargene i en fil kommer fra to lag, det ene oppå det andre.

**Grammatikken.** Alle språk som har farger, også C#, farges av en TextMate-grammatikk: samme type grammatikk som VS Code bruker. Grammatikken leser teksten og gir nøkkelord, strenger, kommentarer og andre deler hver sin type. Det valgte syntakstemaet gjør hver type om til en farge. Redigeringsprogrammet velger grammatikken etter filtypen, så en fil med ukjent filtype har ingen farger.

**Språktjenesten.** For C# og noen andre språk vet språktjenesten mer enn grammatikken: Den vet hvilket navn som er en klasse, en struct, en metode eller et felt. Den maler disse navnene oppå fargene fra grammatikken.

Språktjenesten trenger prosjektet og referansene i det. I en løsning i begrenset modus kjører den ikke, så bare fargene fra grammatikken blir igjen; se [Hvorfor OpenDevelop spør om du klarerer en mappe](workspace-trust.md).

## Hva hver innstilling endrer {#what-each-setting-changes}

| Innstilling | Endrer |
|---|---|
| **Tekstredigeringsprogram > Syntakstema** | Fargene i begge lagene |
| **Tekstredigeringsprogram > Utheving** | Fargene rundt koden: bakgrunn, vanlig tekst, merking, linjenumre, markører |
| **Tekstredigeringsprogram > Egendefinerte syntakstemaer** | Dine egne temaer for begge lagene, laget fra en kopi eller en import |

Begge lagene henter fargene fra syntakstemaet. For et navn som en klasse eller en parameter bruker redigeringsprogrammet den første fargen det finner: fargen som er satt i et egendefinert tema for den typen navn, deretter temaets farge for den tilsvarende typen kode og deretter en fast farge.

## Kommer du fra SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop farget kode med sine egne `.xshd`-definisjoner. OpenDevelop bruker dem ikke lenger og leser ikke `.xshd`-filer. Et språk uten TextMate-grammatikk har ingen farger.
