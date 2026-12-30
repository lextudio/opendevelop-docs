# Podręcznik użytkownika OpenDevelop

Ten podręcznik jest przeznaczony dla osób, które piszą programy w OpenDevelop. Opisuje wersję 6.0.0 w systemach Windows, macOS i Ubuntu, czyli w [obsługiwanych systemach](installation.md#supported-systems). Inne dystrybucje systemu Linux są obsługiwane w miarę możliwości.

## Zacznij tutaj {#start-here}

1. [Instalowanie OpenDevelop](installation.md): pobierz i uruchom program oraz wybierz zestaw .NET SDK.
2. [Twój pierwszy projekt](first-project.md): utwórz, zbuduj i uruchom aplikację konsolową.
3. [Projekty i rozwiązania](projects.md): otwórz rozwiązanie, dodaj pliki i odwołania i wybierz projekt startowy.

Poniższe strony są pogrupowane według potrzeb: samouczki uczą przez działanie, poradniki pomagają w konkretnym zadaniu, a strony informacyjne zawierają fakty do sprawdzenia.

## Samouczki {#tutorials}

- [Twój pierwszy projekt](first-project.md): utwórz, zbuduj i uruchom aplikację konsolową.
- [Kilka projektów w jednym rozwiązaniu](../../manual/several-projects.md): dodaj bibliotekę klas, utwórz do niej odwołanie i uruchom program.
- [Przewodniki](walkthroughs.md): krótkie instrukcje dotyczące C#, programów klasycznych, internetowych i mobilnych, debugowania, Git, czatu i dodatków.

## Poradniki {#everyday-work}

### Konfigurowanie {#setting-up-the-ide}

- [Instalowanie OpenDevelop](installation.md): pobierz i uruchom program oraz wybierz zestaw .NET SDK.
- [OpenDevelop w przeglądarce](../../manual/web.md): używaj środowiska IDE w przeglądarce Chrome lub Edge bez instalowania (wersja zapoznawcza) i sprawdź, gdzie są Twoje pliki.
- [Umieszczanie wersji przeglądarkowej na własnym serwerze](../../manual/web-server.md): udostępniaj ją pod własnym adresem.
- [Czcionki, kolory i motywy](../../manual/appearance.md): motyw środowiska IDE, czcionka edytora i kolory kodu.
- [Okna, panele i układy](../../manual/windows.md): pokazuj i ukrywaj panele, zapisuj i stosuj układy i sprawdź, gdzie są przechowywane.
- [Dodatki](../../manual/addins.md): instaluj, aktualizuj i usuwaj dodatki w oknie Menedżer dodatków.
- [Dodatki opcjonalne (wersja zapoznawcza)](../../manual/extra-addins.md): dodatki z repozytorium opendevelop-addins.
- [HTML IntelliSense](../../manual/html-intellisense.md): zainstaluj serwer języka dla plików HTML.
- [Wyróżnianie i uzupełnianie plików Dockerfile](../../manual/dockerfile.md): koloruj pliki Dockerfile i zainstaluj ich serwer języka.

### Pisanie kodu {#write-code}

- [Projekty i rozwiązania](projects.md): otwórz rozwiązanie, dodaj pliki i odwołania i wybierz projekt startowy.
- [Edytowanie kodu](../../manual/editor.md): uzupełnianie, nawigacja, wyszukiwanie, refaktoryzacja i formatowanie.
- [Zakładki](../../manual/bookmarks.md): oznaczaj wiersze i przeskakuj między nimi.
- [Czat i uzupełnianie kodu przez sztuczną inteligencję](../../manual/chat.md): pracuj z agentem kodowania, którego samodzielnie instalujesz.
- [Tłumaczenie plików .resx](../../manual/translator.md): edytuj tłumaczenia i sprawdzaj je.
- [Wspólne tłumaczenie wielu plików](../../manual/translation-projects.md): jedna lista, z tymi samymi terminami, dla wszystkich plików aplikacji.
- [Wyszukiwanie](../../manual/search.md): znajdź tekst w plikach i korzystaj z panelu Wyniki wyszukiwania.
- [Pakiety NuGet](../../manual/packages.md): dodawaj, usuwaj i przywracaj pakiety projektu.
- [Szablony tekstowe (T4)](../../manual/text-templates.md): uruchamiaj szablony `.tt`, które tworzą kod lub tekst.
- [Projektanci wizualni](../../manual/designers.md): widok projektanta dla plików XAML i formularzy.
- [Projekty F#](../../manual/fsharp.md): co działa w F#, kolejność plików, skrypty, testy i debugowanie.
- [Visual Basic i F# z WPF i Windows Forms](../../manual/vb-fsharp-desktop.md): szablony, projektant i ograniczenie budowania.
- [Projekty C++](../../manual/cpp-projects.md): co zainstalować w systemie Windows i co oznaczają komunikaty o błędach.

### Budowanie, uruchamianie i testowanie {#build-run-and-test}

- [Budowanie](../../manual/building.md): polecenia budowania, konfiguracje, błędy i pakiety.
- [Błędy i zadania](../../manual/problems.md): panele Lista błędów i Lista zadań.
- [Debugowanie](debugging.md): punkty przerwania, krokowanie, zmienne i profile uruchamiania.
- [Testy jednostkowe](../../manual/unit-testing.md): znajduj, uruchamiaj i debuguj testy w panelu Testy jednostkowe.
- [Projekty internetowe](../../manual/web-projects.md): twórz i uruchamiaj projekty ASP.NET Core: internetowy interfejs API, Razor Pages, MVC, Blazor, gRPC.
- [Zestaw Android SDK i emulatory](../../manual/android.md): okna Menedżer Android SDK i Device Manager.
- [Aplikacje dla Androida](../../manual/android-apps.md): zbuduj aplikację dla Androida i uruchom ją w emulatorze, z wiersza polecenia i z debugowaniem.
- [Aplikacje dla systemu iOS](../../manual/ios-apps.md): zbuduj aplikację dla systemu iOS i uruchom ją w symulatorze, z wiersza polecenia i z debugowaniem.
- [Publikowanie programu](../../manual/publishing.md): utwórz obraz dysku, pakiet, aplikację dla Androida lub folder dla serwera internetowego.
- [Czytanie zestawu bez kodu źródłowego](../../manual/assemblies.md): otwórz plik .dll lub .exe jako projekt tylko do odczytu złożony z plików C#.
- [OpenDevelop zamiast ILSpy](../../manual/ilspy.md): wyszukiwanie, Analizuj, metadane, IL, porównywanie i pliki PDB.

### Inne narzędzia {#other-tools}

- [Git](../../manual/git.md): zobacz zmienione pliki i wiersze, zatwierdzaj zmiany, porównuj i czytaj historię.
- [GitHub](../../manual/github.md): zaloguj się, sklonuj repozytorium i otwórz je.
- [Terminal](../../manual/terminal.md): wiersz polecenia wewnątrz środowiska IDE.
- [C# Interactive i F# Interactive](../../manual/interactive.md): uruchamiaj kod zaraz po wpisaniu, bez projektu.
- [Google Cloud](../../manual/google-cloud.md): zobacz usługi i dzienniki Cloud Run i wdrażaj do Cloud Run za pomocą `gcloud` (dodatek w wersji zapoznawczej).
- [AWS Lambda](../../manual/aws-lambda.md): zobacz funkcje i dzienniki Lambda i wdrażaj do Lambda za pomocą `dotnet lambda` (dodatek w wersji zapoznawczej).
- [Azure Functions](../../manual/azure-functions.md): twórz projekty Azure Functions i uruchamiaj je lokalnie za pomocą Core Tools (dodatek w wersji zapoznawczej).

### Rozwiązywanie problemów {#fix-problems}

- [Rozwiązywanie problemów](troubleshooting.md): co zrobić, gdy nie działa budowanie, projektant, testy lub edytor.

## Informacje {#reference}

- [Typy projektów i języki](../../manual/templates.md): okno Nowy projekt i to, który szablon pasuje do którego zadania.
- [Skróty klawiszowe](../../manual/shortcuts.md): skróty poleceń menu w jednym miejscu.
- [Okno Opcje](../../manual/options.md): do czego służy każda strona okna Narzędzia > Opcje, z linkami do stron, które je objaśniają.
- [Strona startowa i menu Pomoc](start-page.md): ponownie otwieraj ostatnie rozwiązania, linki WWW i okno O programie.

## Wyjaśnienia {#explanation}

- [Środowisko uruchomieniowe .NET i zestaw .NET SDK](../../manual/dotnet-sdks.md): w której wersji .NET działa środowisko IDE, a która buduje Twoje projekty.
- [Dlaczego OpenDevelop pyta, czy ufasz folderowi](../../manual/workspace-trust.md): co blokuje tryb ograniczony i dlaczego.
- [Skąd biorą się kolory kodu](../../manual/coloring.md): gramatyka, usługa języka i ustawienia każdej z nich.

## Pisanie strony {#write-a-page}

Jeśli jakiejś strony brakuje lub zawiera ona błędy, zobacz plik [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Uzyskiwanie pomocy {#getting-help}

Pytania, pomysły i zgłoszenia błędów są mile widziane jako [zgłoszenia w GitHubie](https://github.com/lextudio/OpenDevelop/issues). Podaj używaną wersję, którą pokazuje polecenie **Pomoc > O programie**, i system operacyjny.

## Konwencje {#conventions}

**Buduj > Buduj rozwiązanie** oznacza: otwórz menu **Buduj** i wybierz polecenie **Buduj rozwiązanie**. **Narzędzia > Opcje** otwiera okno opcji; następne nazwy to kategoria i strona w tym oknie.

Skróty są podane dla systemów Windows i Linux. W systemie macOS zamiast Ctrl działa klawisz Command, więc Ctrl+S to także Command+S. Niektóre skróty macOS zachowuje dla siebie. Każdy skrót możesz zmienić na stronie **Narzędzia > Opcje > Ogólne > Klawiatura**.
