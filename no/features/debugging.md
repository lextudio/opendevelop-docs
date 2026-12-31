---
title: 'Gratis feilsøker med åpen kildekode for C# og .NET i et utviklingsmiljø'
description: Feilsøk .NET-programmer på Windows, macOS og Linux med betingede stoppunkter, loggmeldinger, tilkobling til en prosess, dekompilert kildekode og flere programmer samtidig.
---

# Feilsøke .NET-programmer

OpenDevelop feilsøker .NET-programmer på Windows, macOS og Linux. Feilsøkeren er [SharpDbg](https://github.com/MattParkerDev/sharpdbg), et prosjekt med åpen kildekode av Matt Parker, skrevet i C#. OpenDevelop bruker [en fork](https://github.com/lextudio/sharpdbg) med egne endringer.

![Et program stoppet ved et stoppunkt, med variablene](../../manual/images/debugging.png)

## Hva du kan gjøre {#what-you-can-do}

- Stoppe på en linje, bare under en betingelse eller etter et antall treff. Et stoppunkt kan også skrive en melding uten å stoppe.
- Gå trinnvis, kjøre til markøren og angi neste linje som skal kjøres.
- Se på variabler, overvåkinger, kallstakken og tråder, og evaluere et uttrykk.
- Koble til et .NET-program som allerede kjører.
- Åpne dekompilert kildekode når et bibliotek ikke har symboler.
- Starte med profilene i `launchSettings.json`.

## Finne riktig verktøy {#jobs}

| Du vil | Bruk |
|---|---|
| Se verdiene mens du leser koden | Programmet står på pause: De vises etter linjene som bruker dem, og en endret verdi har en annen farge |
| Stoppe bare når det betyr noe | Et stoppunkt med en betingelse, et antall treff eller ett som venter på et annet stoppunkt |
| Se inn i et bibliotek uten kildekoden | [Dekompilert kode](decompiler.md), med stoppunkter |
| Følge et program som allerede kjører | **Feilsøking > Koble til prosess** |
| Feilsøke en klient og serveren til den | [Flere oppstartsprosjekter](../manual/several-projects.md) |
| Finne ut hvorfor et program krasjet | **Feilsøking > Feilsøk minnedump** |
| Feilsøke én fil | [C#-filer uten prosjekt](csharp-scripts.md) |
| Feilsøke på en telefon | [Android- og iOS-apper](mobile.md) |

De to første, minnedumpen og dekompilert kode krever 6.0.0 eller nyere.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Nytt i 6.0.0 {#new-in-6-0-0}

Jeg prøvde de fleste av disse på testversjoner av 6.0.0 på macOS. [Feilsøking](../manual/debugging.md#more-debugger-windows) sier hva som virket og hva som ikke gjorde det. På Linux er bare grunnleggende feilsøking kontrollert.

- Feilsøk flere programmer samtidig, for eksempel [flere oppstartsprosjekter](../manual/several-projects.md).
- Stopp i koden til en Blazor WebAssembly-side, i en Chromium-nettleser.
- Feilsøk tjenestene i en [Aspire](../manual/aspire.md)-app, med Aspire-tillegget.

- Flere feilsøkervinduer: Auto, Oppgaver, Parallelle stakker, Parallell overvåking, Minne, Registre, Disassemblering, Hurtigovervåking og Stakksporingsutforsker.
- Levende visuelt tre for et kjørende WPF-program.
- Endre en verdi mens du feilsøker, i variabelvinduene og i verktøytipset.
- Funksjonsstoppunkter, midlertidige og avhengige stoppunkter, stoppunktgrupper, øyeblikksbildepunkter, Gå inn i bestemt kall, Run to Click og Tving kjøring til markør.
- Koble til det siste programmet på nytt med Koble til prosess på nytt.
- Et unntakskort under linjen, PerfTips, festede datatips og visualiseringer for JSON og bilder.
- De opprinnelige symbolene og kildekoden til et bibliotek, før dekompilatoren.
- Åpne en minnedump fra **Feilsøking > Feilsøk minnedump**.
- [Feilsøk kode uten kildekode](../manual/debugging.md#decompiled-code): sett stoppunkter og gå trinnvis i et dekompilert bibliotek.

[Feilsøking](../manual/debugging.md) i brukerhåndboken har kommandoene og hurtigtastene.

## Ikke støttet {#not-supported}

Programmer for .NET Framework.
