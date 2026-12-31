---
description: Opprett, bygg og kjør din første konsollapp i C# i OpenDevelop, og åpne et prosjekt som du allerede har.
---

# Ditt første prosjekt

På denne siden oppretter du en konsollapp, bygger den og kjører den.

Den handler om versjonen som du installerer. [Nettversjonen](web.md) kjører færre prosjekttyper og har [egne trinn](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Åpne et prosjekt du allerede har](walkthroughs/open-existing-project.md), [Lær C#](walkthroughs/learn-csharp.md), [Ditt første konsollprogram](walkthroughs/first-console-program.md), [Lær Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Opprette prosjektet {#create-the-project}

1. Velg **Fil > Ny > Løsning**. Vinduet Nytt prosjekt åpnes. Det kan ta et øyeblikk før listen over maler er fylt.
2. Skriv `console` i søkefeltet, velg **Console App** og deretter **Neste**. Malene kommer fra .NET SDK, så maler som du har installert med `dotnet new install`, er også i listen.
3. Skriv inn prosjektnavnet `HelloWorld` og velg en plassering. Løsningen får samme navn hvis du ikke endrer det.
4. La **Lag katalog for løsning** være merket, og velg **Opprett**.

OpenDevelop oppretter en løsningsfil, `HelloWorld.slnx`, og en mappe for prosjektet, og åpner løsningen. Panelet **Prosjekter** viser innholdet, og `Program.cs` åpnes i redigeringsprogrammet. Hvis den ikke gjør det, dobbeltklikker du på den der; jeg har ikke prøvd dette trinnet i den endelige versjonen.

![Den nye løsningen i panelet Prosjekter, og Program.cs i redigeringsprogrammet](../../manual/images/first-project.png)

En mal kan ha egne alternativer, for eksempel hvilket målrammeverk som skal brukes. De er i det andre trinnet i vinduet, ved siden av navnet. [Prosjekttyper og språk](templates.md) beskriver begge trinnene.

## Bygge og kjøre {#build-and-run}

1. Velg **Bygg > Bygg løsning**, eller trykk på Ctrl+Shift+B (Cmd+Shift+B på macOS). Panelet **Utdata** viser hva byggingen gjør. Hvis den finner feil i koden, vises de i panelet **Feilliste**; dobbeltklikk på en feil for å gå til den.
2. Velg **Feilsøking > Kjør uten feilsøker**, eller trykk på Ctrl+F5 (Alt+F5 på macOS). Programmet starter.
3. Trykk på F5 for å kjøre det i feilsøkeren i stedet. [Feilsøking](debugging.md) viser hva du kan gjøre der.

## Åpne et prosjekt som du allerede har {#open-a-project-you-already-have}

Velg **Fil > Åpne > Prosjekt/løsning** og velg en løsning eller en prosjektfil. Prosjektene må være i [SDK-stil](projects.md#sdk-style); konverter eldre prosjekter først.

Hvis mappen er ny for OpenDevelop, får du først spørsmål om du stoler på den. Når du bygger et prosjekt, åpner en designer eller kjører en analysator, kan kode fra mappen bli kjørt. Velg derfor **Stol på mappen** bare hvis du vet hvor den kommer fra. Ellers velger du **Begrenset modus**: Du kan lese og redigere filene, med enkel fargelegging, men ikke bygge, kjøre, feilsøke eller teste.

**Verktøy > Arbeidsområdetillit** viser mappene du stoler på, og lar deg stole på den åpne mappen eller trekke tilliten tilbake.

En løsning som du oppretter i OpenDevelop, er klarert: Jeg opprettet et konsollprosjekt og bygde det med en gang.

## Legge til i løsningen {#add-to-the-solution}

- En ny fil eller mappe: Høyreklikk på prosjektet i panelet **Prosjekter** og bruk menyen **Legg til**.
- Et annet prosjekt: Høyreklikk på løsningen og velg **Legg til**.
- En NuGet-pakke: Velg **Prosjekt > Administrer pakker**.

Hvis løsningen har flere prosjekter som kan kjøres, merker du det som skal startes, i panelet **Prosjekter** og velger **Prosjekt > Sett som oppstartsprosjekt**.
