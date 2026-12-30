# Strona startowa i menu Pomoc

**Strona Startowa** otwiera się, gdy OpenDevelop uruchamia się bez rozwiązania lub pliku do otwarcia. Zawiera listę wcześniej otwieranych rozwiązań. Menu **Pomoc** zawiera linki do stron internetowych projektu, sprawdzanie aktualizacji i okno O programie.

Te części wypróbowano w testowych wersjach 6.0.0 w systemach Windows i macOS (procesor Apple).

## Strona startowa {#the-start-page}

![Strona startowa z czterema ostatnimi rozwiązaniami](../../manual/images/start-page.png)

Strona jest kartą w obszarze dokumentów i składa się z następujących części:

- Baner z logo, nazwą produktu, słowami **The .NET Workbench** i, po prawej stronie, wersją.
- Pole **Wybierz Projekt**. Zawiera listę ostatnich rozwiązań. Każda pozycja pokazuje nazwę, datę ostatniej zmiany i ścieżkę. Rozwiązania, których nie ma już na dysku, są pomijane.
- Przyciski **Otwórz rozwiązanie**, **Nowe rozwiązanie** i **Otwórz repozytorium GitHub...** pod listą. Po zalogowaniu się w [GitHubie](../../manual/github.md) obok nich widać Twoją nazwę.
- Sekcja **Nauka**. Pokazuje pierwsze nieukończone [przewodniki](walkthroughs.md), tyle, ile zmieści się w oknie. Wybierz przewodnik, aby otworzyć jego kroki w panelu **Przewodniki**, albo **Wszystkie przewodniki**, aby zobaczyć całą listę. Polecenie **Ukryj** usuwa tę sekcję. Aby ją przywrócić, wybierz polecenie **Pomoc > Przewodniki** i zaznacz opcję **Pokaż na stronie startowej** u dołu panelu.
- U dołu informacja o prawach autorskich i o tym, że OpenDevelop jest udostępniany na licencji MIT.

### Ponowne otwieranie strony {#open-the-page-again}

Wybierz polecenie **Widok > Pokaż stronę startową**. Przy uruchamianiu strona otwiera się tylko wtedy, gdy nic innego nie jest załadowane. Zgodnie z kodem programu rozwiązanie lub plik przekazany w wierszu polecenia liczy się jako załadowany i wtedy strona startowa się nie pojawia; nie wypróbowano tego. Nie znaleziono ustawienia, które wyłącza tę stronę.

### Otwieranie ostatniego rozwiązania {#open-a-recent-solution}

Kliknij nazwę rozwiązania albo zaznacz jego pozycję i naciśnij Enter. Rozwiązanie się otworzy, a strona startowa sama się zamknie. Jeśli folder nie jest jeszcze zaufany, OpenDevelop najpierw zapyta, czy [ufasz jego autorom](../../manual/workspace-trust.md).

Kliknięcie pozycji prawym przyciskiem myszy otwiera menu z dwoma poleceniami:

- **Otwórz folder zawierający w Eksploratorze** pokazuje folder rozwiązania w menedżerze plików Twojego systemu.
- **Usuń z listy ostatnich projektów** usuwa pozycję z listy. Pliki rozwiązania pozostają.

### Czego nie wypróbowano {#not-tried}

Polecenia **Otwórz folder zawierający w Eksploratorze**, strony po zalogowaniu się w GitHubie oraz strony w systemie Linux.

## Menu Pomoc {#the-help-menu}

Menu zawiera następujące pozycje:

| Pozycja | Działanie |
|---|---|
| Pomoc kontekstowa (F1) | Wyszarzona podczas testu, w którym nic nie było otwarte. W innych sytuacjach nie wypróbowano. |
| Tematy Pomocy (Alt+F1) | Zgodnie z definicją menu otwiera w przeglądarce adres `https://github.com/lextudio/OpenDevelop/blob/master/README.md`. Tej pozycji nie kliknięto. |
| Przewodniki | Otwiera panel ze wszystkimi [przewodnikami](walkthroughs.md). |
| WWW | Lista linków, zobacz poniżej. |
| Sprawdź aktualizacje… | Szuka nowszego wydania. Zobacz stronę [Instalacja](installation.md#updates). |
| O programie... | Otwiera okno O programie. |

OpenDevelop nie ma własnej przeglądarki pomocy: pozycja **Tematy Pomocy** otwiera stronę internetową.

### Podmenu WWW {#the-web-submenu}

Linki to OpenDevelop na GitHubie, Dokumentacja, Pobrania, Zgłoś problem, Współtworzenie, Informacje o oprogramowaniu innych firm i Wesprzyj OpenDevelop, a dalej projekty, na których opiera się OpenDevelop: AvalonEdit, AvalonDock, ILSpy, LibreWPF i SharpDbg. Pozycje i ich adresy internetowe pochodzą z definicji menu. Nie otwierano ich.

### Okno O programie {#the-about-window}

Polecenie **Pomoc > O programie...** otwiera okno **O programie OpenDevelop**. Karta **O programie** wyjaśnia, czym jest OpenDevelop, i podaje wersję, wersję .NET, system operacyjny, kulturę, informację, czy proces jest 32-bitowy czy 64-bitowy, oraz ilość używanej pamięci. Karty **Informacje o wersji** nie otwierano. Pod kartami okno pokazuje wersję i prawa autorskie. Podaj dane z tego okna, gdy zgłaszasz problem; zobacz stronę [Rozwiązywanie problemów](troubleshooting.md).
