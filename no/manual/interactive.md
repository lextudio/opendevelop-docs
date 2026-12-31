# C# og F# Interactive

Et interaktivt vindu kjører kode etter hvert som du skriver den inn, uten et prosjekt. Bruk det til å prøve et uttrykk eller noen linjer fra en fil. OpenDevelop har **C# Interactive** og **F# Interactive**, begge i panelet [**Terminal**](terminal.md).

Begge er en del av OpenDevelop fra 6.0.0. Eldre versjoner har ikke C# Interactive, og F# Interactive i dem trenger `fsi.exe` fra .NET Framework, så det virker ikke på macOS og Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Prøv C# med en gang](walkthroughs/csharp-interactive.md), [Lær F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Åpne et {#open}

Velg **Vis > C# Interactive** eller **Vis > F# Interactive**. Det kjører med .NET SDK-en som er valgt i **Verktøy > Alternativer > .NET SDK**, se [.NET SDK-er](dotnet-sdks.md). Det arbeider i mappen til den åpne løsningen, eller i den åpne mappen.

Dette kjører kode, så det starter ikke så lenge mappen er i begrenset modus. Se [Arbeidsområdetillit](workspace-trust.md).

## Skrive inn kode {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- I C# utelater du det siste semikolonet for å se verdien til et uttrykk. En linje med semikolon viser ingenting.
- Det du definerer, forblir tilgjengelig for de neste oppføringene.
- En oppføring som ikke er fullstendig, fortsetter på neste linje, som begynner med et punktum. Den kjører når den er fullstendig.
- C# Interactive kjenner navneområdene i et nytt konsollprosjekt, så `List<int>` eller `File` trenger ingen `using`.
- I F# avslutter du en oppføring med `;;`.

## Sende kode fra redigeringsprogrammet {#send-code}

Merk kode i en C#- eller F#-fil og trykk på **Alt+Enter**, eller velg **Send til C# Interactive** eller **Send til F# Interactive** i hurtigmenyen i redigeringsprogrammet eller på **Rediger**-menyen. På en Mac er Alt Option-tasten.

Uten en merking sender OpenDevelop linjen med markøren og flytter markøren til neste linje, så du kan trykke på tasten gjentatte ganger for å gå gjennom en fil. Vinduet åpnes hvis det ikke er åpent ennå, og tastaturet blir i redigeringsprogrammet. For F# legger OpenDevelop til `;;`.

C# Interactive kjenner ikke prosjektet ditt: Det har ingen referanser til typene i prosjektet eller pakkene i det.

## Kommandoer i C# Interactive {#commands}

| Kommando eller tast | Hva den gjør |
|---|---|
| `#help` | Lister opp kommandoene og viser mappen og .NET-versjonen |
| `#reset` | Glemmer alt og starter på nytt |
| `#clear` | Tømmer skjermen |
| `#r "path.dll"` | Legger til en referanse |
| `#load "file.csx"` | Kjører en fil i vinduet |
| `#exit` | Avslutter det |
| Tab | Fullfører et navn |
| Alt+pil opp, Alt+pil ned | Tidligere og senere oppføringer |
| Ctrl+C | Stopper koden som kjører |

Hvis koden ikke stopper innen to sekunder etter Ctrl+C, starter C# Interactive på nytt, og variablene går tapt. En evig løkke gjør dette.

F# Interactive er `dotnet fsi` fra SDK-en. `#help;;` lister opp kommandoene, og `#quit;;` avslutter det. Send kode på nytt for å starte et nytt.

For å stoppe ved stoppunkter feilsøker du filen i stedet: se [filbaserte C#-apper](projects.md#file-based-apps).

## Hva jeg prøvde {#what-i-tried}

På macOS med Apple silicon og .NET SDK 11, med en testversjon av 6.0.0: begge vinduene, Alt+Enter linje for linje i begge språkene, en C#-feil og et unntak, `#help`, Ctrl+C i en evig løkke og ny start av F# Interactive etter `#quit;;`. Jeg prøvde ikke `#r`, `#load`, `#reset`, fullføring eller Windows og Linux.
