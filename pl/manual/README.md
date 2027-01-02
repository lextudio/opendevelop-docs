# Podręcznik użytkownika OpenDevelop

Ten podręcznik jest przeznaczony dla osób, które piszą programy w OpenDevelop. Opisuje wersję 6.0.2 w systemach Windows, macOS i Ubuntu, czyli w [obsługiwanych systemach](installation.md#supported-systems). Inne dystrybucje systemu Linux są obsługiwane w miarę możliwości.

## Zacznij tutaj {#start-here}

1. [Instalowanie OpenDevelop](installation.md): pobierz i uruchom program oraz wybierz zestaw .NET SDK.
2. [Twój pierwszy projekt](first-project.md): utwórz, zbuduj i uruchom aplikację konsolową.
3. [Projekty i rozwiązania](projects.md): otwórz rozwiązanie, dodaj pliki i odwołania i wybierz projekt startowy.

Poniższe strony są pogrupowane według potrzeb: samouczki uczą przez działanie, poradniki pomagają w konkretnym zadaniu, a strony informacyjne zawierają fakty do sprawdzenia.

## Samouczki {#tutorials}

- [Twój pierwszy projekt](first-project.md): utwórz, zbuduj i uruchom aplikację konsolową.
- [Kilka projektów w jednym rozwiązaniu](several-projects.md): dodaj bibliotekę klas, utwórz do niej odwołanie i uruchom program.
- [Przewodniki](walkthroughs.md): krótkie instrukcje dotyczące C#, programów klasycznych, internetowych i mobilnych, debugowania, Git, czatu i dodatków.

## Poradniki {#everyday-work}

### Konfigurowanie {#setting-up-the-ide}

- [Instalowanie OpenDevelop](installation.md): pobierz i uruchom program oraz wybierz zestaw .NET SDK.
- [OpenDevelop w przeglądarce](web.md): używaj środowiska IDE w przeglądarce Chrome lub Edge bez instalowania (wersja zapoznawcza) i sprawdź, gdzie są Twoje pliki.
- [Umieszczanie wersji przeglądarkowej na własnym serwerze](web-server.md): udostępniaj ją pod własnym adresem.
- [Czcionki, kolory i motywy](appearance.md): motyw środowiska IDE, czcionka edytora i kolory kodu.
- [Okna, panele i układy](windows.md): pokazuj i ukrywaj panele, zapisuj i stosuj układy i sprawdź, gdzie są przechowywane.
- [Dodatki](addins.md): instaluj, aktualizuj i usuwaj dodatki w oknie Menedżer dodatków.
- [Dodatki opcjonalne (wersja zapoznawcza)](extra-addins.md): dodatki z repozytorium opendevelop-addins.
- [HTML IntelliSense](html-intellisense.md): zainstaluj serwer języka dla plików HTML.
- [Wyróżnianie i uzupełnianie plików Dockerfile](dockerfile.md): koloruj pliki Dockerfile i zainstaluj ich serwer języka.

### Pisanie kodu {#write-code}

- [Projekty i rozwiązania](projects.md): otwórz rozwiązanie, dodaj pliki i odwołania i wybierz projekt startowy.
- [Edytowanie kodu](editor.md): uzupełnianie, nawigacja, wyszukiwanie, refaktoryzacja i formatowanie.
- [Zakładki](bookmarks.md): oznaczaj wiersze i przeskakuj między nimi.
- [Czat i uzupełnianie kodu przez sztuczną inteligencję](chat.md): pracuj z agentem kodowania, którego samodzielnie instalujesz.
- [Tłumaczenie plików .resx](translator.md): edytuj tłumaczenia i sprawdzaj je.
- [Wspólne tłumaczenie wielu plików](translation-projects.md): jedna lista, z tymi samymi terminami, dla wszystkich plików aplikacji.
- [Wyszukiwanie](search.md): znajdź tekst w plikach i korzystaj z panelu Wyniki wyszukiwania.
- [Pakiety NuGet](packages.md): dodawaj, usuwaj i przywracaj pakiety projektu.
- [Szablony tekstowe (T4)](text-templates.md): uruchamiaj szablony `.tt`, które tworzą kod lub tekst.
- [Projektanci wizualni](designers.md): widok projektanta dla plików XAML i formularzy.
- [Projekty F#](fsharp.md): co działa w F#, kolejność plików, skrypty, testy i debugowanie.
- [Visual Basic i F# z WPF i Windows Forms](vb-fsharp-desktop.md): szablony, projektant i ograniczenie budowania.
- [Projekty C++](cpp-projects.md): co zainstalować w systemie Windows i co oznaczają komunikaty o błędach.
- [Python](python.md): uzupełnianie, uruchamianie, debugowanie i testy dla Pythona (dodatek w wersji zapoznawczej).
- [PowerShell](powershell.md): pisanie, uruchamianie i debugowanie skryptów i testów Pester (dodatek w wersji zapoznawczej).
- [Projektant .NET MAUI](maui-designer.md): projektowanie stron MAUI w macOS, Windows i Linux (dodatek w wersji zapoznawczej).

### Budowanie, uruchamianie i testowanie {#build-run-and-test}

- [Budowanie](building.md): polecenia budowania, konfiguracje, błędy i pakiety.
- [Błędy i zadania](problems.md): panele Lista błędów i Lista zadań.
- [Debugowanie](debugging.md): punkty przerwania, krokowanie, zmienne i profile uruchamiania.
- [Testy jednostkowe](unit-testing.md): znajduj, uruchamiaj i debuguj testy w panelu Testy jednostkowe.
- [Projekty internetowe](web-projects.md): twórz i uruchamiaj projekty ASP.NET Core: internetowy interfejs API, Razor Pages, MVC, Blazor, gRPC.
- [Zestaw Android SDK i emulatory](android.md): okna Menedżer Android SDK i Device Manager.
- [Aplikacje dla Androida](android-apps.md): zbuduj aplikację dla Androida i uruchom ją w emulatorze, z wiersza polecenia i z debugowaniem.
- [Aplikacje dla systemu iOS](ios-apps.md): zbuduj aplikację dla systemu iOS i uruchom ją w symulatorze, z wiersza polecenia i z debugowaniem.
- [Publikowanie programu](publishing.md): utwórz obraz dysku, pakiet, aplikację dla Androida lub folder dla serwera internetowego.
- [Czytanie zestawu bez kodu źródłowego](assemblies.md): otwórz plik .dll lub .exe jako projekt tylko do odczytu złożony z plików C#.
- [OpenDevelop zamiast ILSpy](ilspy.md): wyszukiwanie, Analizuj, metadane, IL, porównywanie i pliki PDB.

### Inne narzędzia {#other-tools}

- [Git](git.md): zobacz zmienione pliki i wiersze, zatwierdzaj zmiany, porównuj i czytaj historię.
- [GitHub](github.md): zaloguj się, sklonuj repozytorium i otwórz je.
- [Terminal](terminal.md): wiersz polecenia wewnątrz środowiska IDE.
- [C# Interactive i F# Interactive](interactive.md): uruchamiaj kod zaraz po wpisaniu, bez projektu.
- [Google Cloud](google-cloud.md): zobacz usługi i dzienniki Cloud Run i wdrażaj do Cloud Run za pomocą `gcloud` (dodatek w wersji zapoznawczej).
- [AWS Lambda](aws-lambda.md): zobacz funkcje i dzienniki Lambda i wdrażaj do Lambda za pomocą `dotnet lambda` (dodatek w wersji zapoznawczej).
- [Azure Functions](azure-functions.md): twórz projekty Azure Functions i uruchamiaj je lokalnie za pomocą Core Tools (dodatek w wersji zapoznawczej).

### Rozwiązywanie problemów {#fix-problems}

- [Rozwiązywanie problemów](troubleshooting.md): co zrobić, gdy nie działa budowanie, projektant, testy lub edytor.

## Informacje {#reference}

- [Typy projektów i języki](templates.md): okno Nowy projekt i to, który szablon pasuje do którego zadania.
- [Skróty klawiszowe](shortcuts.md): skróty poleceń menu w jednym miejscu.
- [Okno Opcje](options.md): do czego służy każda strona okna Narzędzia > Opcje, z linkami do stron, które je objaśniają.
- [Strona startowa i menu Pomoc](start-page.md): ponownie otwieraj ostatnie rozwiązania, linki WWW i okno O programie.

## Wyjaśnienia {#explanation}

- [Środowisko uruchomieniowe .NET i zestaw .NET SDK](dotnet-sdks.md): w której wersji .NET działa środowisko IDE, a która buduje Twoje projekty.
- [Dlaczego OpenDevelop pyta, czy ufasz folderowi](workspace-trust.md): co blokuje tryb ograniczony i dlaczego.
- [Skąd biorą się kolory kodu](coloring.md): gramatyka, usługa języka i ustawienia każdej z nich.

## Pisanie strony {#write-a-page}

Jeśli jakiejś strony brakuje lub zawiera ona błędy, zobacz plik [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Uzyskiwanie pomocy {#getting-help}

Pytania, pomysły i zgłoszenia błędów są mile widziane jako [zgłoszenia w GitHubie](https://github.com/lextudio/OpenDevelop/issues). Podaj używaną wersję, którą pokazuje polecenie **Pomoc > O programie**, i system operacyjny.

## Konwencje {#conventions}

**Buduj > Buduj rozwiązanie** oznacza: otwórz menu **Buduj** i wybierz polecenie **Buduj rozwiązanie**. **Narzędzia > Opcje** otwiera okno opcji; następne nazwy to kategoria i strona w tym oknie.

Skróty są podane dla systemów Windows i Linux. W systemie macOS zamiast Ctrl działa klawisz Command, więc Ctrl+S to także Command+S. Niektóre skróty macOS zachowuje dla siebie, dlatego kilka poleceń ma tam inny klawisz: **Uruchom bez debugera** to Alt+F5. Każdy skrót możesz zmienić na stronie **Narzędzia > Opcje > Ogólne > Klawiatura**.

Od wersji 6.0.1 obowiązują klawisze programu Visual Studio, chyba że wybierzesz inny [schemat klawiszy](shortcuts.md).
