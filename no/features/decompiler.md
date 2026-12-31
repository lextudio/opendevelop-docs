---
title: 'Gratis .NET-dekompilator og -feilsøker for Windows, macOS og Linux'
description: Åpne en DLL eller en NuGet-pakke som et skrivebeskyttet C#-prosjekt, finn frem blant typene og feilsøk den dekompilerte koden med stoppunkter. Gratis og med åpen kildekode.
---

# Dekompilere og feilsøke et .NET-bibliotek

Åpne et kompilert bibliotek i OpenDevelop, så blir det et skrivebeskyttet C#-prosjekt ved siden av ditt eget. Du leser det i det samme redigeringsprogrammet, søker i det med de samme kommandoene og stopper i det med den samme feilsøkeren. Dekompilatoren er motoren fra [ILSpy](https://github.com/icsharpcode/ILSpy).

![Programmet er stoppet ved et stoppunkt i den dekompilerte koden til Newtonsoft.Json, med typene til venstre og variablene nedenfor](../../features/images/decompiled-debugging.jpg)

Denne siden gjelder 6.0.0 og nyere.

## Åpne en DLL som et prosjekt {#open}

Velg **Fil > Åpne > Samling** og velg en `.dll`, en `.exe` eller en NuGet-pakke. Du trenger ingen løsning, og det er ingenting å eksportere eller sette opp. Assemblyen vises i panelet **Prosjekter**.

Der ser du navneområdene, typene og medlemmene, med basistypene og de avledede typene til hver type. Dobbeltklikk på en for å åpne koden.

[Lese en assembly uten kildekoden](../manual/assemblies.md) har trinnene.

## Feilsøke kode du ikke har kildekoden til {#debug}

Når programmet ditt stopper, åpner du en ramme fra et bibliotek i vinduet **Kallstakk**. OpenDevelop dekompilerer biblioteket og viser setningen som kjører. Derfra virker det som i din egen kode:

- Sett stoppunkter i den dekompilerte filen. De treffes igjen neste gang du starter programmet.
- Gå trinnvis gjennom setningene.
- Se på de lokale variablene.

Hvis feilsøkeren finner de opprinnelige symbolene og kildekoden til biblioteket, viser den dem i stedet. [Feilsøk kode uten kildekode](../manual/debugging.md#decompiled-code) sier hvordan, og hva du gjør når ingen kode åpnes.

## Bruke resten av IDE-en {#in-the-ide}

- **Gå til definisjon** på en type i et bibliotek åpner koden til den.
- **Finn referanser** går fra koden din inn i en åpen assembly, og tilbake.
- **Analyser** viser hvor en type eller et medlem brukes.
- **Vis IL** åpner IL-koden, også med C#-setningene mellom instruksjonene.
- **Lagre som C#-prosjekt** skriver koden til en mappe.

Dekompilatorens søk, metadatatabeller, ressurser og sammenligning av to assemblyer finnes også. Hvis du kjenner ILSpy, se [Bruke OpenDevelop som erstatning for ILSpy](../manual/ilspy.md).

## Greit å vite {#good-to-know}

- Koden lages fra den kompilerte filen. Den kan se annerledes ut enn den opprinnelige kildekoden, og det er ikke sikkert at et lagret prosjekt kan bygges uten endringer.
- Et stort bibliotek tar tid første gang du feilsøker det. Kjernebiblioteket i .NET tok 20 til 25 sekunder på min datamaskin.
- Programmer for .NET Framework kan leses, men ikke feilsøkes.

Jeg prøvde dette på macOS og Linux, for det meste gjennom automatiseringen i IDE-en, og utviklerne prøvde feilsøkingen på Windows. Sidene i brukerhåndboken sier hva som ikke er prøvd.

Neste: [installer OpenDevelop](../manual/installation.md).
