# Mai multe proiecte într-o soluție

Un program real înseamnă adesea mai mult de un proiect: o aplicație și o bibliotecă de clase pe care o folosește. Această pagină construiește exact acest lucru și îl rulează. Pentru celelalte comenzi ale panoului **Proiecte**, consultați [Proiecte și soluții](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Lucrați cu mai multe proiecte](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Începeți cu aplicația {#start-with-the-app}

Creați o **Console App** numită `App` ca în [Primul dumneavoastră proiect](first-project.md). Soluția ei este `App.slnx`.

## Adăugați o bibliotecă de clase {#add-a-class-library}

Faceți clic dreapta pe soluție în panoul **Proiecte** și alegeți **Adaugă > Proiect Nou** pentru a adăuga un al doilea proiect, de exemplu o **Class Library** numită `Lib`. **Adaugă > Proiect existent** adaugă un proiect care există deja pe disc. Pentru această pagină, biblioteca a fost creată în afara IDE-ului și adăugată la `App.slnx`; pasul **Proiect Nou** nu a fost rulat.

Dați bibliotecii o clasă:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Biblioteca trebuie să vizeze aceeași versiune .NET ca aplicația sau una mai veche. Dacă vizează una mai nouă, compilarea se oprește cu `NU1201: Project Lib is not compatible with net10.0`. Schimbați `TargetFramework` în fișierul de proiect al bibliotecii la versiunea aplicației. Șablonul de aplicație consolă oferă .NET 10 dacă runtime-ul lui este instalat, iar șablonul Class Library poate oferi .NET 11, așa că verificați.

## Adăugați referința {#add-the-reference}

1. Faceți clic dreapta pe proiectul `App` și alegeți **Adaugă referință**, sau selectați-l și alegeți **Proiect > Adaugă referință**.
2. În fereastra **Adaugă referință - App**, fila **Proiecte** listează celelalte proiecte ale soluției. Selectați caseta de validare a lui `Lib`.
3. Alegeți **Adaugă**.

`App.csproj` are acum o linie `<ProjectReference Include="../Lib/Lib.csproj" />`. Fila **Răsfoire** adaugă în schimb un ansamblu de pe disc. Dacă soluția nu are alt proiect, fila **Proiecte** o spune.

## Folosiți-o și rulați {#use-it-and-run}

Înlocuiți codul din `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Alegeți **Compilare > Compilează soluția**. Compilarea creează mai întâi `Lib` și apoi `App`, deoarece `App` face referire la ea. Rulați `App` cu **Depanare > Rulează fără depanator**. Programul afișează `Hello, OpenDevelop!`.

## Care proiect pornește {#which-project-starts}

Rularea și depanarea pornesc proiectul de pornire, aici `App`. O bibliotecă nu poate porni. Pentru a schimba proiectul de pornire sau pentru a porni mai multe programe împreună, consultați [Proiectul de pornire](projects.md#the-startup-project).
