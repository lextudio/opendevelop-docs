# Feil og oppgaver

To paneler lister opp problemene og det gjenstående arbeidet i koden din: **Feilliste** for det kompilatoren fant, og **Oppgaveliste** for kommentarer som `TODO`. For selve byggingen, se [Bygging](building.md).

Disse trinnene ble prøvd på macOS i OpenDevelop 5.9.8 med TipCalculator-eksemplet fra [Ditt første OpenAvalon-program](../ui-framework/first-program.md). Der teksten sier 6.0, prøvde jeg det på nytt i en testversjon av 6.0.0.

## Feilliste {#error-list}

![Panelet Feilliste med de tre knappene](../../manual/images/error-list-pad.png)

Panelet har tre knapper øverst. Hver viser hvor mange oppføringer det er: **Feil**, **Advarsler** og **Meldinger**. Tabellen under dem har kolonnene `!` (typen oppføring), **Linje**, **Beskrivelse**, **Fil** og **Bane**.

To rullegardinlister begrenser listen:

| Rullegardinliste | Valg |
|---|---|
| **Omfang** | Hele løsningen, Åpne dokumenter, Gjeldende prosjekt, Gjeldende dokument |
| **Kilde** | Bygg + direkteanalyse, Bare bygg, Bare direkteanalyse |

Byggeoppføringene kommer fra siste bygging. Oppføringene fra direkteanalysen kommer fra språktjenesten mens du skriver. En feil som begge rapporterer, listes opp én gang. I 6.0 kontrollerte jeg filteret gjennom automatiseringen i IDE-en med én byggefeil, ikke ved å velge fra rullegardinlistene.

Jeg satte inn en gal linje i `Tip.cs`:

```csharp
int broken = "text";
```

Redigeringsprogrammet streker den under i rødt mens du skriver. Etter en bygging viste panelet i 6.0 «1 Errors, 0 Warnings, 0 Messages» og én rad: «Cannot implicitly convert type 'string' to 'int' (CS0029)» med linje og kolonne. I 5.9.8 ble den samme feilen listet to ganger, fordi `dotnet build` skriver ut hver diagnose på nytt i sammendraget til slutt, og IDE-en leste begge linjene; 6.0 lister den én gang. Det første forsøket brukte et prosjekt rettet mot Windows på macOS; der stoppet byggingen tidlig med advarselen NETSDK1100, og jeg la til `<EnableWindowsTargeting>true</EnableWindowsTargeting>` i prosjektet for å komme fram til kompilatoren.

Åpne panelet med **Vis > Feilliste**. Dobbeltklikk på en oppføring går til koden, som i [Bygging](building.md#errors-and-output). I 6.0 åpnet et dobbeltklikk på feilen ovenfor `Tip.cs` med markøren på linje 7, kolonne 18; det første klikket merket bare raden. I oppgavelisten virket det også, som vist nedenfor.

## Oppgaveliste {#task-list}

![Panelet Oppgaveliste med en TODO og en HACK](../../manual/images/task-list.png)

Panelet **Oppgaveliste** samler kommentarer som begynner med en tagg. Jeg satte disse to linjene inn i `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Panelet listet opp begge med linjen (7 og 8), teksten og filen. Kolonnene er `!`, **Linje**, **Beskrivelse**, **Fil** og **Bane**. Et dobbeltklikk på `TODO`-raden satte markøren på linje 7, kolonne 5, i redigeringsprogrammet.

### Tagger {#tags}

Det er én knapp for hver tagg øverst i panelet: `TODO`, `HACK`, `FIXME`, `UNDONE` og `NOTE`. En nedtrykt knapp viser kommentarene med den taggen. Med `TODO` slått av beholdt listen bare `HACK`-oppføringen. **Verktøy > Alternativer** har en side **Oppgaveliste** for selve taggene; se [Alternativer](options.md). Den siden lister opp de fem taggene i **Tokenliste**, med boksen **Navn** og knappene **Legg til**, **Endre** og **Fjern**. For å legge til en egen tagg skriver du den i boksen og trykker på **Legg til**. I 6.0 la jeg til `MYTAG`, og en kommentar `// MYTAG: three` dukket opp i panelet. Jeg la den til gjennom automatiseringen i IDE-en og startet ikke IDE-en på nytt for å se at den blir værende.

### Hvilke kommentarer som blir funnet {#which-comments-are-found}

I 6.0 prøvde jeg disse kommentarene i en C#-fil, i en fil med endelsen `.vb`, i en fil med endelsen `.txt` og i en XAML-fil. Panelet var satt til den gjeldende filen:

| Kommentar | Listet opp |
|---|---|
| `// TODO: text` og `//TODO no space` | Ja |
| `int a; // TODO: text` etter kode | Ja |
| `//   TODO: text` med flere mellomrom | Ja |
| `// TODO` uten tekst | Ja, med teksten `TODO` |
| `var u = "http://x"; // TODO: y` | Ja |
| `// todo: text` med små bokstaver | Nei |
| `/* TODO: text */` | Nei |
| `/// <summary>TODO: text</summary>` | Nei |
| `// not a TODO: text`, med taggen midt i | Nei |
| `"TODO: text"` i en streng | Nei |
| `<!-- TODO: text -->` i XAML | Nei |
| `' TODO: text` og `REM TODO: text` i Visual Basic | Ja |
| `' HACK: text` i Visual Basic | Ja |
| `// TODO: text` i en `.txt`-fil | Ja |

Taggen må altså stå først i kommentaren, med store bokstaver. I 5.9.8 ble kommentarene i Visual Basic ikke funnet, og en linje med `//` i en streng foran kommentaren ble ikke listet opp; begge virker i 6.0. En tabulator foran taggen ble ikke prøvd på nytt.

### Listen følger ikke hver redigering {#the-list-does-not-follow-every-edit}

Da jeg skrev `// TODO: live` og et avsluttende Enter inn i en fil, dukket oppføringen opp med en gang. Da jeg deretter angret skrivingen, ble oppføringen stående i listen, og teksten var gal: Den viste `TODO: liveusing System.ComponentModel;`, som slår sammen den gamle kommentaren med linjen etter den. Den forsvant da filene ble skannet på nytt, noe jeg gjorde med en testkommando. I 5.9.8 ble en fil skannet på nytt når du åpnet den, trykket på Enter i den og i noen få andre tilfeller; jeg kontrollerte ikke hvilke andre tilfeller som fortsatt teller i 6.0. Lagring av filen ble ikke prøvd denne gangen. Hvis en oppføring er utdatert, åpner du filen på nytt. I 5.9.8 virket det også å trykke på Enter i filen.

### Omfang {#scope}

Boksen til venstre for knappene sier hvor panelet leter. Den viste **Løsning**. Panelet kjenner disse omfangene: løsning, prosjekt, alle åpne filer, den gjeldende filen, navneområdet og den gjeldende klassen. Å sette omfanget til den gjeldende filen beholdt begge oppføringene, siden begge kommentarene er i filen som var åpen. Jeg satte det med en testkommando. Å åpne listen med et klikk og velge en oppføring endret ikke omfanget i testen min, så jeg kan ikke si hvordan det oppfører seg med musen.
