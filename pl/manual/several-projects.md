# Kilka projektów w jednym rozwiązaniu

Prawdziwy program to często więcej niż jeden projekt: aplikacja i biblioteka klas, której używa. Ta strona buduje właśnie to i uruchamia. Inne polecenia panelu **Projekty** opisuje strona [Projekty i rozwiązania](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Pracuj z kilkoma projektami](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Zacznij od aplikacji {#start-with-the-app}

Utwórz **Console App** o nazwie `App` jak w [Twoim pierwszym projekcie](first-project.md). Jej rozwiązanie to `App.slnx`.

## Dodaj bibliotekę klas {#add-a-class-library}

Kliknij rozwiązanie w panelu **Projekty** prawym przyciskiem myszy i wybierz **Dodaj > Nowy projekt...**, aby dodać drugi projekt, na przykład **Class Library** o nazwie `Lib`. **Dodaj > Istniejący projekt...** dodaje projekt, który już jest na dysku. Na potrzeby tej strony bibliotekę utworzono poza środowiskiem IDE i dodano do `App.slnx`; kroku **Nowy projekt** nie wykonano.

Dodaj do biblioteki klasę:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Biblioteka musi być przeznaczona dla tej samej wersji .NET co aplikacja lub starszej. Jeśli jest przeznaczona dla nowszej, budowanie zatrzymuje się z `NU1201: Project Lib is not compatible with net10.0`. Zmień `TargetFramework` w pliku projektu biblioteki na wersję aplikacji. Szablon aplikacji konsoli oferuje .NET 10, jeśli zainstalowane jest jego środowisko uruchomieniowe, a szablon Class Library może oferować .NET 11, więc to sprawdź.

## Dodaj odwołanie {#add-the-reference}

1. Kliknij projekt `App` prawym przyciskiem myszy i wybierz **Dodaj odwołanie** albo zaznacz go i wybierz **Projekt > Dodaj odwołanie**.
2. W oknie **Dodaj odwołanie - App** karta **Projekty** wymienia inne projekty rozwiązania. Zaznacz pole wyboru `Lib`.
3. Wybierz **Dodaj**.

`App.csproj` ma teraz wiersz `<ProjectReference Include="../Lib/Lib.csproj" />`. Karta **Przeglądaj** dodaje zamiast tego zestaw z dysku. Jeśli rozwiązanie nie ma innego projektu, karta **Projekty** o tym informuje.

## Użyj jej i uruchom {#use-it-and-run}

Zastąp kod w `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Wybierz **Buduj > Buduj rozwiązanie**. Budowanie tworzy najpierw `Lib`, a potem `App`, ponieważ `App` się do niej odwołuje. Uruchom `App` poleceniem **Debugowanie > Uruchom bez debugera**. Program wypisuje `Hello, OpenDevelop!`.

## Który projekt się uruchamia {#which-project-starts}

Uruchamianie i debugowanie startują projekt startowy, tutaj `App`. Biblioteki nie można uruchomić. Aby zmienić projekt startowy lub uruchamiać kilka programów razem, zobacz [Projekt startowy](projects.md#the-startup-project).
