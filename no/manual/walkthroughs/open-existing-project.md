<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Åpne et prosjekt du allerede har

Ta med en løsning eller en mappe fra et annet redigeringsprogram, og bygg og kjør den.

Dette er gjennomgangen **Åpne et prosjekt du allerede har** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Åpne prosjektet {#open}

Velg en løsning (.sln eller .slnx) eller en prosjektfil. OpenDevelop arbeider med prosjekter i SDK-stil: den første linjen deres oppgir en Sdk. Eldre prosjekter må konverteres først.

Knapp i IDE-en: **Åpne prosjekt/løsning**

## 2. Avgjør om du stoler på det {#trust}

Når du bygger et prosjekt, kan det kjøre kode fra mappen, derfor spør OpenDevelop først. Velg "Stol på mappen" hvis du vet hvor koden kommer fra. I "Begrenset modus" kan du lese og redigere, men ikke bygge eller kjøre. Med "Verktøy > Arbeidsområdetillit" endrer du avgjørelsen. Merk deretter trinnet som fullført.

## 3. Bygg prosjektet {#build}

Trykk på F8. Hvis noe er galt, står det i panelet "Feilliste". Dobbeltklikk på en oppføring for å gå til stedet. Hvis .NET SDK mangler eller er feil, velger du en annen i "Verktøy > Alternativer > .NET SDK". Merk deretter trinnet som fullført.

## 4. Kjør det {#run}

Hvis løsningen har flere programmer, høyreklikker du på det som skal startes, i panelet "Prosjekter" og velger "Sett som oppstartsprosjekt". Trykk deretter på F5.

Knapp i IDE-en: **Start feilsøking**

## 5. Eller åpne en mappe {#folder}

"Fil > Åpne > Åpne mappe" åpner en mappe uten løsning, slik andre redigeringsprogrammer gjør. Panelet "Prosjekter" viser filene, og et Node.js-program eller en nettside i .vscode/launch.json kan startes. Merk deretter trinnet som fullført.

## 6. Gå videre {#more}

Håndboken forteller mer om løsninger, mapper og eldre prosjekter.

[Åpne håndboken](../projects.md)

## Les mer {#read-more}

- [Ditt første prosjekt](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
