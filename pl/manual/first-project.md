---
description: Utwórz, zbuduj i uruchom swoją pierwszą aplikację konsolową C# w OpenDevelop i otwórz projekt, który już masz.
---

# Twój pierwszy projekt

Ta strona pokazuje, jak utworzyć, zbudować i uruchomić aplikację konsolową.

Dotyczy wersji instalowanej na komputerze. [Wersja przeglądarkowa](web.md) uruchamia mniej typów projektów i ma [własne kroki](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Otwórz projekt, który już masz](walkthroughs/open-existing-project.md), [Naucz się C#](walkthroughs/learn-csharp.md), [Twój pierwszy program konsolowy](walkthroughs/first-console-program.md), [Naucz się Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Tworzenie projektu {#create-the-project}

1. Wybierz polecenie **Plik > Nowy > Rozwiązanie**. Otworzy się okno Nowy projekt. Wypełnienie listy szablonów może chwilę potrwać.
2. Wpisz `console` w polu wyszukiwania, zaznacz szablon **Aplikacja konsoli** (Console App) i wybierz przycisk **Dalej**. Szablony pochodzą z zestawu .NET SDK, więc na liście są także szablony zainstalowane poleceniem `dotnet new install`.
3. Wprowadź nazwę projektu `HelloWorld` i wybierz lokalizację. Rozwiązanie otrzyma tę samą nazwę, chyba że ją zmienisz.
4. Pozostaw zaznaczoną opcję **Utwórz katalog dla rozwiązania** i wybierz przycisk **Utwórz**.

OpenDevelop utworzy plik rozwiązania `HelloWorld.slnx` i folder projektu, a następnie otworzy rozwiązanie. Panel **Projekty** pokaże jego zawartość, a w edytorze otworzy się plik `Program.cs`. Jeśli się nie otworzy, kliknij go dwukrotnie w tym panelu; tego kroku nie wypróbowano w wersji ostatecznej.

![Nowe rozwiązanie w panelu Projekty i plik Program.cs w edytorze](../../manual/images/first-project.png)

Szablon może mieć własne opcje, na przykład platformę docelową. Znajdują się one w drugim kroku okna, obok nazwy. Oba kroki opisuje strona [Typy projektów i języki](templates.md).

## Budowanie i uruchamianie {#build-and-run}

1. Wybierz polecenie **Buduj > Buduj rozwiązanie** albo naciśnij Ctrl+Shift+B (Cmd+Shift+B w systemie macOS). Panel **Dane wyjściowe** pokazuje przebieg budowania. Jeśli w kodzie są błędy, zawiera je panel **Lista błędów**; kliknij błąd dwukrotnie, aby do niego przejść.
2. Wybierz polecenie **Debugowanie > Uruchom bez debugera** albo naciśnij Ctrl+F5 (Alt+F5 w systemie macOS). Program się uruchomi.
3. Aby uruchomić go w debugerze, naciśnij zamiast tego F5. Strona [Debugowanie](debugging.md) pokazuje, co możesz tam zrobić.

## Otwieranie projektu, który już masz {#open-a-project-you-already-have}

Wybierz polecenie **Plik > Otwórz > Projekt/Rozwiązanie** i wskaż plik rozwiązania lub projektu. Projekty muszą być [w stylu SDK](projects.md#sdk-style); starsze najpierw przekonwertuj.

Jeśli folder jest nowy dla OpenDevelop, program najpierw zapyta, czy mu ufasz. Budowanie projektu, otwieranie projektanta lub działanie analizatora może wykonać kod z tego folderu, dlatego wybierz **Zaufaj folderowi** tylko wtedy, gdy wiesz, skąd pochodzi. W przeciwnym razie wybierz **Tryb ograniczony**: możesz czytać i edytować pliki z podstawowym kolorowaniem, ale nie możesz budować, uruchamiać, debugować ani testować.

Polecenie **Narzędzia > Zaufanie obszaru roboczego** pokazuje foldery, którym ufasz, i pozwala zaufać otwartemu folderowi lub cofnąć zaufanie.

Rozwiązanie utworzone w OpenDevelop jest zaufane: utworzony projekt konsolowy udało się od razu zbudować.

## Dodawanie do rozwiązania {#add-to-the-solution}

- Nowy plik lub folder: kliknij projekt prawym przyciskiem myszy w panelu **Projekty** i użyj menu **Dodaj**.
- Kolejny projekt: kliknij rozwiązanie prawym przyciskiem myszy i wybierz menu **Dodaj**.
- Pakiet NuGet: wybierz polecenie **Projekt > Zarządzaj pakietami**.

Jeśli rozwiązanie zawiera kilka projektów, które można uruchomić, zaznacz w panelu **Projekty** ten, który ma być uruchamiany, i wybierz polecenie **Projekt > Ustaw jako projekt startowy**.
