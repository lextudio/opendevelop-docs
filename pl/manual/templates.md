# Typy projektów i języki

**Plik > Nowy > Rozwiązanie** otwiera okno Nowy projekt. Jego szablony pochodzą z zestawu .NET SDK wybranego w **Narzędzia > Opcje > Ogólne > .NET SDK**, więc lista jest taka, jaką pokazuje `dotnet new list` dla tego SDK. Szablony dodane przez `dotnet new install` też się pojawiają.

Okno ma dwa kroki: najpierw wybierasz szablon, potem nazywasz i konfigurujesz projekt. Ta strona opisuje okno OpenDevelop 6.0 w macOS. Starsze wersje miały jedną stronę.

## Krok 1: wybór szablonu {#step-1-choose-a-template}

![Pierwszy krok okna Nowy projekt z wyszukiwaniem zawężonym do Console App](../../manual/images/new-project.png)

Każdy szablon jest wymieniony z ikoną, opisem i wierszem z językami i znacznikami, takim jak `C# · F# · VB · Common · Console`. Wiersz pod listą mówi, ile szablonów jest pokazanych.

- **Pole wyszukiwania.** Wpisz część nazwy, krótką nazwę, opis lub znacznik, na przykład `console` lub `blazor`. Pole pokazuje skrót Ctrl+E, którego nie wypróbowałem. Dla `console` wiersz pokazywał „1 of 238 template(s) match.” Gdy środowisko IDE działa w innym języku, szablony SDK mają nazwy w tym języku, jeśli SDK je ma. Pole nie znajduje wtedy angielskiej nazwy, ale nadal krótką, taką jak `console`, `classlib`, `xunit` lub `webapi`.
- **Lewa strona.** **Typ projektu** zawęża listę do jednej grupy: **Konsola**, **Pulpit**, **Sieć Web**, **Urządzenia przenośne**, **Biblioteka**, **Test**, **Chmura i usługi**, **AI** lub **Inne**. **Platforma** zawęża ją do szablonów dla **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **przeglądarki** lub **Tizen**. **Wszystkie typy projektów** pokazuje wszystko; w kompilacji użytej na potrzeby tej strony było to 55 pozycji. Po utworzeniu projektu pozycja **Ostatnie** u góry wymienia używane szablony. Okno pamięta też ostatnio wybraną grupę.
- **Pole języka.** Pole obok pola wyszukiwania filtruje według języka. Zaczyna od **Wszystkie języki**. Nie mogłem sprawdzić, jakie ma opcje, ponieważ narzędzie testowe nie potrafi odczytać otwartej listy.

Wybierz szablon i kliknij **Dalej**.

## Krok 2: konfiguracja projektu {#step-2-set-up-the-project}

![Drugi krok okna Nowy projekt dla Console App](../../manual/images/new-project-configure.png)

Tytuł podaje szablon i jego język, na przykład „Configure your new project: Console App (C#)”.

1. Wpisz **Project name** i sprawdź **Lokalizacja**, zwłaszcza za pierwszym razem. **Solution name** podąża za nazwą projektu, chyba że ją zmienisz. Wiersz na dole, **Create in**, pokazuje folder, który zostanie utworzony.
2. Pozostaw zaznaczone **Utwórz katalog dla rozwiązania**, aby umieścić plik rozwiązania w osobnym folderze.
3. **Język** pokazuje język szablonu wraz z wersją .NET, na przykład `C# (.NET 10)`.
4. W razie potrzeby ustaw **Template options**. To opcje samego szablonu. Console App oferuje na przykład **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** i **Enable native AOT publish**. **Additional template options (advanced)** przyjmuje wszelkie inne opcje w takiej postaci, w jakiej wpisałbyś je po `dotnet new`.
5. Wybierz **Utwórz**. Przy pustej nazwie projektu przycisk jest wyłączony. **Wstecz** wraca do pierwszego kroku.

Gdy wybrałem **Utwórz**, OpenDevelop zapisał `HelloWorld.slnx` i folder projektu. Przed otwarciem rozwiązania zapytał, czy ufam folderowi; zobacz [Twój pierwszy projekt](first-project.md#open-a-project-you-already-have).

## Projekty inne niż .NET {#folder-projects}

Od wersji 6.0.1 okno Nowy projekt może też utworzyć projekt, którego rozwiązanie nie może zawierać, na przykład projekt Lazarusa. Sam OpenDevelop nie ma takiego szablonu; pochodzi on z rozszerzenia albo został dodany przez Ciebie poleceniem `dotnet new install`.

Dla takiego szablonu OpenDevelop nie zapisuje rozwiązania i ukrywa pola rozwiązania. Nowy projekt otwiera się jako folder, tak jak przy [otwieraniu folderu](projects.md#open-a-folder). Pozostaw zaznaczone pole **Utwórz katalog dla projektu**, aby projekt trafił do folderu o swojej nazwie; bez tego pliki trafiają bezpośrednio do wybranej lokalizacji. Szablony te nie są wyświetlane podczas dodawania projektu do otwartego rozwiązania.

Jeśli piszesz taki szablon, dodaj w jego pliku `template.json` tag `"opens": "folder"`.

## Który szablon do jakiego zadania {#which-template-for-which-job}

| Chcesz | Szukaj |
|---|---|
| Program wiersza polecenia | **Console App** |
| Bibliotekę do współdzielenia kodu | **Class Library** |
| Aplikację komputerową Windows | **WPF Application** lub **Windows Forms App**; zobacz [Platformy interfejsu użytkownika](../ui-framework/README.md) |
| Aplikację WPF dla Windows, macOS i Linux | **WPF Application (OpenAvalon)**. Wypróbowano w macOS: buduje się, uruchamia klawiszem F5 i otwiera w projektancie |
| Witrynę lub usługę internetową | Szablony **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Testy | Projekty testowe **xUnit**, **MSTest** lub **NUnit**; zobacz [Testy jednostkowe](unit-testing.md) |
| Aplikację na telefon lub wieloplatformową | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Od wersji 6.0.1 w systemach macOS i Linux szablony WPF i Windows Forms firmy Microsoft stoją na końcu listy, są oznaczone jako **Tylko Windows** i podają nazwę szablonu OpenAvalon, który działa wszędzie. Gdy tworzysz tam taki projekt, OpenDevelop pyta, czy dodać `EnableWindowsTargeting`, którego projekt potrzebuje, aby budować się poza systemem Windows. **Anuluj** wraca do okna.

Projektantów dla WPF i Windows Forms opisuje strona [Projektanci wizualni](designers.md).
