# Meerdere projecten in één oplossing

Een echt programma is vaak meer dan één project: een app en een klassenbibliotheek die de app gebruikt. Deze pagina bouwt precies dat en voert het uit. Zie [Projecten en oplossingen](projects.md) voor de andere opdrachten van het venster **Projecten**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Werken met meerdere projecten](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Begin met de app {#start-with-the-app}

Maak een **Console App** met de naam `App` zoals in [Uw eerste project](first-project.md). De oplossing is `App.slnx`.

## Een klassenbibliotheek toevoegen {#add-a-class-library}

Klik met de rechtermuisknop op de oplossing in het venster **Projecten** en kies **Toevoegen > Nieuw project...** om een tweede project toe te voegen, bijvoorbeeld een **Class Library** met de naam `Lib`. **Toevoegen > Bestaand project...** voegt een project toe dat al op schijf staat. Voor deze pagina is de bibliotheek buiten de IDE gemaakt en aan `App.slnx` toegevoegd; de stap **Nieuw project** is niet uitgevoerd.

Geef de bibliotheek een klasse:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

De bibliotheek moet op dezelfde .NET-versie als de app of een oudere zijn gericht. Als ze op een nieuwere is gericht, stopt de build met `NU1201: Project Lib is not compatible with net10.0`. Wijzig `TargetFramework` in het projectbestand van de bibliotheek in de versie van de app. Het sjabloon voor de console-app biedt .NET 10 als de runtime ervan is geïnstalleerd, en het sjabloon Class Library kan .NET 11 bieden, dus controleer dat.

## De verwijzing toevoegen {#add-the-reference}

1. Klik met de rechtermuisknop op het project `App` en kies **Verwijzing toevoegen**, of selecteer het en kies **Project > Verwijzing toevoegen**.
2. In het venster **Add Reference - App** toont het tabblad **Projecten** de andere projecten van de oplossing. Selecteer het selectievakje van `Lib`.
3. Kies **Toevoegen**.

`App.csproj` heeft nu een regel `<ProjectReference Include="../Lib/Lib.csproj" />`. Het tabblad **Bladeren** voegt in plaats daarvan een assembly van schijf toe. Als de oplossing geen ander project heeft, zegt het tabblad **Projecten** dat.

## Gebruiken en uitvoeren {#use-it-and-run}

Vervang de code van `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Kies **Bouwen > Oplossing bouwen**. De build maakt eerst `Lib` en daarna `App`, omdat `App` ernaar verwijst. Voer `App` uit met **Foutopsporing > Uitvoeren zonder foutopsporing**. Het programma drukt `Hello, OpenDevelop!` af.

## Welk project start {#which-project-starts}

Uitvoeren en foutopsporing starten het opstartproject, hier `App`. Een bibliotheek kan niet starten. Zie [Het opstartproject](projects.md#the-startup-project) om het opstartproject te wijzigen of meerdere programma’s samen te starten.
