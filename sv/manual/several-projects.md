# Flera projekt i en lösning

Ett riktigt program består ofta av mer än ett projekt: en app och ett klassbibliotek som den använder. Den här sidan bygger precis det och kör det. För de andra kommandona i panelen **Projekt**, se [Projekt och lösningar](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Work with several projects](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Börja med appen {#start-with-the-app}

Skapa en **Console App** med namnet `App` som i [Ditt första projekt](first-project.md). Dess lösning är `App.slnx`.

## Lägg till ett klassbibliotek {#add-a-class-library}

Högerklicka på lösningen i panelen **Projekt** och välj **Lägg till > Nytt projekt...** för att lägga till ett andra projekt, till exempel ett **Class Library** med namnet `Lib`. **Lägg till > Befintligt projekt...** lägger till ett projekt som redan finns på disken. För den här sidan skapades biblioteket utanför utvecklingsmiljön och lades till i `App.slnx`; steget **Nytt projekt** kördes inte.

Ge biblioteket en klass:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Biblioteket måste ha samma .NET-version som mål som appen, eller en äldre. Om det har en nyare som mål stoppar bygget med `NU1201: Project Lib is not compatible with net10.0`. Ändra `TargetFramework` i bibliotekets projektfil till appens version. Mallen för konsolappar erbjuder .NET 10 om dess körmiljö är installerad, och mallen Class Library kan erbjuda .NET 11, så kontrollera det.

## Lägg till referensen {#add-the-reference}

1. Högerklicka på projektet `App` och välj **Lägg till referens**, eller markera det och välj **Projekt > Lägg till referens**.
2. I fönstret **Add Reference - App** listar fliken **Projekt** de andra projekten i lösningen. Markera kryssrutan för `Lib`.
3. Välj **Lägg till**.

`App.csproj` har nu en rad `<ProjectReference Include="../Lib/Lib.csproj" />`. Fliken **Bläddra** lägger i stället till en sammansättning från disken. Om lösningen inte har något annat projekt säger fliken **Projekt** det.

## Använd det och kör {#use-it-and-run}

Ersätt koden i `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Välj **Bygg > Bygg lösning**. Bygget skapar `Lib` först och sedan `App`, eftersom `App` refererar till det. Kör `App` med **Felsök > Kör utan felsökare**. Programmet skriver ut `Hello, OpenDevelop!`.

## Vilket projekt som startar {#which-project-starts}

Körning och felsökning startar uppstartsprojektet, här `App`. Ett bibliotek kan inte startas. För att byta uppstartsprojekt, eller starta flera program tillsammans, se [Uppstartsprojektet](projects.md#the-startup-project).
