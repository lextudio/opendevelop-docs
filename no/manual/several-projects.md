# Flere prosjekter i én løsning

Et virkelig program er ofte mer enn ett prosjekt: en app og et klassebibliotek den bruker. Denne siden bygger akkurat det og kjører det. For de andre kommandoene i panelet **Prosjekter**, se [Prosjekter og løsninger](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Arbeid med flere prosjekter](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Begynne med appen {#start-with-the-app}

Opprett en **Console App** med navnet `App` som i [Ditt første prosjekt](first-project.md). Løsningen til den er `App.slnx`.

## Legge til et klassebibliotek {#add-a-class-library}

Høyreklikk på løsningen i panelet **Prosjekter** og velg **Legg til > Nytt prosjekt** for å legge til enda et prosjekt, for eksempel et **Class Library** med navnet `Lib`. **Legg til > Eksisterende prosjekt** legger til et prosjekt som allerede ligger på disken. For denne siden ble biblioteket laget utenfor IDE-en og lagt til i `App.slnx`; trinnet **Nytt prosjekt** ble ikke kjørt.

Gi biblioteket en klasse:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Biblioteket må være rettet mot samme .NET-versjon som appen eller en eldre. Hvis det er rettet mot en nyere, stopper byggingen med `NU1201: Project Lib is not compatible with net10.0`. Endre `TargetFramework` i prosjektfilen til biblioteket til versjonen til appen. Malen for konsollapper tilbyr .NET 10 hvis kjøretiden for den er installert, og malen Class Library kan tilby .NET 11, så kontroller det.

## Legge til referansen {#add-the-reference}

1. Høyreklikk på prosjektet `App` og velg **Legg til referanse**, eller merk det og velg **Prosjekt > Legg til referanse**.
2. I vinduet **Add Reference - App** lister fanen **Prosjekter** opp de andre prosjektene i løsningen. Merk av i avmerkingsboksen for `Lib`.
3. Velg **Legg til**.

`App.csproj` har nå en linje `<ProjectReference Include="../Lib/Lib.csproj" />`. Fanen **Bla gjennom** legger til en assembly fra disken i stedet. Hvis løsningen ikke har noe annet prosjekt, sier fanen **Prosjekter** det.

## Bruke det og kjøre {#use-it-and-run}

Erstatt koden i `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Velg **Bygg > Bygg løsning**. Byggingen lager `Lib` først og deretter `App`, fordi `App` refererer til det. Kjør `App` med **Feilsøking > Kjør uten feilsøker**. Programmet skriver ut `Hello, OpenDevelop!`.

## Hvilket prosjekt som starter {#which-project-starts}

Kjøring og feilsøking starter oppstartsprosjektet, her `App`. Et bibliotek kan ikke starte. For å bytte oppstartsprosjekt, eller for å starte flere programmer sammen, se [Oppstartsprosjektet](projects.md#the-startup-project).
