# Bruke OpenDevelop som erstatning for ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) er dekompilatoren med åpen kildekode for .NET. OpenDevelop har motoren og de fleste funksjonene i selve IDE-en, så du kan studere et kompilert bibliotek uten et annet program.

Begynn med [Lese en assembly uten kildekoden](assemblies.md): Den sier hvordan du åpner en assembly, leser koden og lagrer den. Denne siden handler om funksjonene du kjenner fra ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Se inn i kode uten kildekoden](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Hva som ble flyttet i 6.0 {#moved}

Før 6.0 hadde dekompilatoren i OpenDevelop sitt eget panel **Samlinger**. Nå:

| I ILSpy og før 6.0 | Fra 6.0.0 |
|---|---|
| Treet av assemblyer | Panelet **Prosjekter**. Hver assembly er et skrivebeskyttet prosjekt |
| Navneområder, typer og medlemmer i treet | [Under assemblyen](assemblies.md#find-a-type) i panelet **Prosjekter** |
| Basistyper og avledede typer i treet | Under hver type. Også **Finn basissymboler** og **Finn avledede symboler** i menyen til redigeringsprogrammet |
| **Metadata**, **Referanser** og **Ressurser** | Under assemblyen i panelet **Prosjekter** |
| Menyen til en assembly | Menyen til assemblyen i panelet **Prosjekter** |
| Panelene **Søk** og **Analyser** | De samme panelene |

Dekompilatorverktøylinjen har søket, samlingslistene, språket, C#-versjonen og **Alternativer**. **Vindu > Bruk vindusoppsett > Dekompilatoroppsett** setter panelet **Søk** over koden og panelet **Analyser** under den.

## Søke {#search}

Velg søkeknappen på dekompilatorverktøylinjen og skriv et navn. Et prefiks begrenser søket:

| Prefiks | Finner |
|---|---|
| `t:` | typer, for eksempel `t:JsonConvert` |
| `m:` | medlemmer |
| `n:` | navneområder |
| `a:` | assemblyer |
| `c:` | konstanter |
| `/.../` | navn som samsvarer med et regulært uttrykk |
| `inassembly:` og `innamespace:` | bare i den assemblyen eller det navneområdet |

For den siste raden trenger du ikke å skrive: Høyreklikk i koden og velg **Begrens søket til denne samlingen** eller **Begrens søket til dette navneområdet**. Et dobbeltklikk på et resultat åpner filen i prosjektet på riktig sted.

Søket dekker assemblyene som er åpne. For å ta med bibliotekene en assembly bruker, høyreklikker du på assemblyen og velger **Last inn avhengigheter**.

## Lese IL {#read-il}

Høyreklikk på en type eller metode i koden og velg **Vis IL**. For en metode setter **Vis IL med C#** også C#-setningene inn mellom instruksjonene.

Språklisten på dekompilatorverktøylinjen har også **C#**, **IL** og **IL med C#**. Den gjelder det dekompilatoren viser selv; filene i et prosjekt forblir C#.

## Finne hvor noe brukes {#find-where-something-is-used}

Høyreklikk på en type eller et medlem i koden og velg **Analyser**. Panelet **Analyser** viser grupper som **Brukt av**, **Bruker**, **Implementerer** og **Implementert av**; hvilke avhenger av hva du valgte. Åpne en gruppe for å kjøre søket i den. Gruppen viser da antall resultater og tiden, for eksempel **Brukt av (3 på 57 ms)**. En gruppe som ikke finner noe, forblir tom og viser ikke noe tall.

Et dobbeltklikk på et resultat åpner koden. For å fjerne et symbol fra panelet høyreklikker du på det og velger **Fjern**.

## Metadata og ressurser {#metadata}

Åpne assemblyen i panelet **Prosjekter**. **Metadata** har headerne og tabellene i filen, og hver åpnes som et rutenett. **Referanser** sier hvilken fil hvert bibliotek ble lastet inn fra. **Ressurser** har de innebygde filene.

En kompilert XAML-ressurs (`.baml`) åpnes som XAML, også på macOS og Linux. Der leverer .NET SDK Microsofts referanseassemblyer for WPF, og den kan laste dem ned fra NuGet første gang. Du trenger .NET SDK, men ikke noe nettverk: Uten referanseassemblyene åpnes XAML-koden likevel, bare med flere ord enn originalen.

For å lagre det ett element viser, høyreklikker du på det og velger **Lagre kode**. For flere merkede referanser viser **Dekompiler til ny fane** dem i ett dokument.

**Lagre kode** i menyen til en `.baml`-ressurs lagrer den kompilerte filen, ikke XAML-koden. Lagre assemblyen som et prosjekt for å få `.xaml`-filer.

## Mer i menyen til en assembly {#assembly-menu}

| Menyelement | Hva det gjør |
|---|---|
| **Sammenlign med** | Sammenligner assemblyen med en annen fil. For to åpne assemblyer merker du begge og velger **Sammenlign** |
| **Opprett diagram** | Skriver et diagram over typene som en webside |
| **Generer bærbar PDB** | Skriver symboler for en assembly som ikke har noen |
| **Velg PDB** | Bruker PDB-filen du velger, og lokale variabler får navnene fra den |
| **Angi målrammeverk** og **Tilbakestill målrammeverk** | Sier for hvilket rammeverk referansene til assemblyen slås opp |
| **Pakk ut alle pakkeoppføringer** | Skriver filene i et program publisert som én fil til en mappe. **Pakk ut pakkeoppføring** skriver én |
| **Åpne filens mappe i Utforsker** og **Åpne i terminal** | Gå til mappen til filen |
| **Last inn på nytt** | Leser filen på nytt, for eksempel etter en bygging |

## Samlingslister og alternativer {#toolbar}

En samlingsliste er et navngitt sett med åpne assemblyer. Velg en på dekompilatorverktøylinjen, så lukker OpenDevelop assemblyene som ikke er i den. **Administrer samlingslister** legger til og fjerner lister.

**Alternativer** åpner **Verktøy > Alternativer** på siden **Dekompilator**.

## Alternativene for dekompilatoren {#options}

**Verktøy > Alternativer > Dekompilator** har C#-versjonen og alle brytere i dekompilatoren, i grupper etter C#-versjonen som brakte funksjonen, fulgt av flere grupper. Skriv i boksen **Filter** for å finne en bryter. **Tilbakestill til standardverdier** setter dekompilatorens standarder inn på siden, og **OK** lagrer dem. Etter **OK** dekompileres åpne assemblyer på nytt.

**Verktøy > Alternativer > Dekompilator > Visning** har:

- **Innrykk**: tabulatorer eller mellomrom, tabulatorstørrelsen og innrykksstørrelsen;
- **Alternativer for dekompileringsvisningen**: informasjon fra feilsøkingssymboler, rå forskyvninger og byte foran hver instruksjon og dekodede blober for egendefinerte attributter;
- **Alternativer for trevisningen**: metadatatokener, tomme metadatatabeller og nestede navneområder;
- **Andre alternativer**: sortering av søkeresultater etter hvor godt de passer.

Linjenumre, tekstbryting og lignende innstillinger fra ILSpy finnes ikke der. Dekompilert kode åpnes i redigeringsprogrammet i IDE-en, som har sine egne alternativer.

## Velge språket i grensesnittet {#language}

OpenDevelop henter språket fra systemet ditt; du kan også velge det i **Verktøy > Alternativer**. Dekompilatorens funksjoner følger det. Oversettelsene er maskinlaget, og ingen med språket som morsmål har gjennomgått dem.

## Ikke prøvd {#not-tried}

Jeg prøvde funksjonene på macOS og Linux, for det meste gjennom automatiseringen i IDE-en. Ikke prøvd: knappene for samlingslister og metadatatabellene på Windows.

## Se også {#see-also}

- [Lese en assembly uten kildekoden](assemblies.md)
- [Feilsøk kode uten kildekode](debugging.md#decompiled-code)
