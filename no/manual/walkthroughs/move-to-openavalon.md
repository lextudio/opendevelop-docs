<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Kjør et WPF- eller Windows Forms-program på alle systemer

Flytt et program fra Microsofts WPF eller Windows Forms til OpenAvalon. For mange programmer er det én linje.

Dette er gjennomgangen **Kjør et WPF- eller Windows Forms-program på alle systemer** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Gjør programmet klart {#prepare}

Commit arbeidet ditt, slik at du kan gå tilbake. Prosjektet må være i SDK-stil og ha .NET 10 eller .NET 11 som mål. Oppgrader et eldre program på Windows først, og kontroller at det fortsatt virker. Merk deretter trinnet som fullført.

## 2. Endre én linje {#line}

Åpne løsningen. Høyreklikk på prosjektet i panelet "Prosjekter" og velg "Rediger prosjektfil". Erstatt den første linjen med denne, ikke endre noe annet, og lagre filen:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. Bygg prosjektet {#build}

Trykk på Ctrl+Shift+B. Den første byggingen laster ned OpenAvalon. XAML-en og koden din blir som de er. Hvis byggingen melder om en feil, kan du slå den opp i veiledningen i det siste trinnet. Merk deretter trinnet som fullført.

## 4. Se på designet {#design}

Åpne et vindu eller et skjema. Designvisningen viser det, også på macOS og Linux. Merk deretter trinnet som fullført.

## 5. Kjør programmet {#run}

Trykk på F5 og prøv hvert vindu. Prøv også programmet på et annet system hvis du kan.

Knapp i IDE-en: **Start feilsøking**

## 6. Gå videre {#more}

Veiledningen viser hva som krever mer arbeid, for eksempel kall til selve Windows og kontroller fra andre firmaer.

[Åpne veiledningen](../../ui-framework/migrating.md)

## Les mer {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
