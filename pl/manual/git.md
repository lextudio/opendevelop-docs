# Git

OpenDevelop pokazuje stan Git Twoich plików. Ma też dwa widoki repozytorium:

- **[Zmiany Git](#stage-and-commit)** dodaje zmiany do indeksu i tworzy commity.
- **[Git Workbench](#git-workbench)** pokazuje graf wszystkich commitów i pracuje z gałęziami, tagami i wpisami stash.

Używają programu `git` z Twojego komputera, z Twoimi ustawieniami, logowaniem i hookami. Jeśli OpenDevelop go nie znajdzie, [ustaw jego ścieżkę](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Przechowuj wersje w Git](walkthroughs/use-git.md), [Scalaj gałęzie w Git](walkthroughs/git-branches.md), [Pracuj z GitHubem](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Co pokazuje panel Projekty {#what-the-projects-pad-shows}

Gdy folder rozwiązania jest repozytorium Git, zmieniony plik ma na ikonie w panelu **Projekty** mały znacznik.

![Zmieniony plik oznaczony w panelu Projekty](../../manual/images/git.png)

## Zmienione wiersze w edytorze {#changed-lines-in-the-editor}

W pliku śledzonym przez Git pasek na marginesie po lewej stronie kodu oznacza wiersze, które różnią się od ostatniego commita:

| Kolor | Znaczenie |
|---|---|
| Zielony | Wiersze dodane |
| Niebieski | Wiersze zmienione oraz wiersz powyżej usuniętych wierszy |
| Żółty | Wiersze zmienione od ostatniego zapisania pliku |

Dodany wiersz obok zmienionego jest oznaczony na niebiesko, jako część zmiany. Paski pojawiają się także w pliku, który nie należy do otwartego rozwiązania.

Najechanie na pasek ma pokazywać w okienku zatwierdzoną wersję tych wierszy; tego nie wypróbowano.

## Polecenia {#commands}

Kliknij prawym przyciskiem myszy rozwiązanie, projekt, folder lub plik w panelu **Projekty**. Te polecenia są na końcu menu:

| Aby to zrobić | Polecenie | Co się otwiera |
|---|---|---|
| Zatwierdzić zmiany | **Git Commit** | **Zmiany Git** |
| Zobaczyć, co się zmieniło | **Git Diff** | [Porównanie](#compare-a-file) pliku albo **Zmiany Git** dla folderu |
| Przeczytać historię | **Git Show Log** | Dziennik w panelu **Dane wyjściowe** |
| Zobaczyć graf repozytorium | **Pokaż w Git Workbench** | **Git Workbench** |

## Dodawanie do indeksu i tworzenie commita {#stage-and-commit}

Otwórz **Widok > Zmiany Git**. Panel jest po prawej.

Od wersji 6.0.1, jeśli rozwiązanie lub otwarty folder nie znajduje się w repozytorium Git, wybierz w panelu **Utwórz repozytorium Git**. Polecenie tworzy repozytorium w tym folderze, dodaje `.gitignore` dla .NET, jeśli go nie ma, i niczego nie zatwierdza. Pierwsza gałąź ma nazwę zgodną z ustawieniem Git `init.defaultBranch`. Obszar roboczy musi być [zaufany](first-project.md#open-a-project-you-already-have).

1. Wskaż plik w **Not staged** i wybierz **Dodaj do indeksu** albo **Dodaj wszystko do indeksu** nad listą.
2. Napisz komunikat commita.
3. Wybierz **Utwórz commit** albo naciśnij Ctrl+Enter w komunikacie.

Aby poprawić ostatni commit, najpierw zaznacz **Popraw**. Jeśli komunikat jest pusty, OpenDevelop wstawia komunikat ostatniego commita.

**Odrzuć zmiany** usuwa to, co nie jest dodane do indeksu. OpenDevelop pyta dwa razy. Nowe pliki są usuwane. Nie można tego cofnąć.

Przyciski u góry pobierają, ściągają, wypychają i odkładają zmiany (stash). Liczba przy **Ściągnij** lub **Wypchnij** mówi, ile commitów czeka.

Od wersji 6.0.1 po zatwierdzeniu panel pokazuje skrót i temat rewizji. W repozytorium bez zdalnego repozytorium przyciski **Fetch**, **Ściągnij** i **Wypchnij** są wyszarzone.

Plik pojawia się na liście, gdy tylko go zapiszesz, utworzysz, usuniesz lub zmienisz jego nazwę w OpenDevelop.

## Porównywanie pliku {#compare-a-file}

Kliknij dwukrotnie plik w **Zmianach Git** lub w szczegółach commita. Karta pokazuje cały plik przed i po, obok siebie. Alt+strzałka w dół i Alt+strzałka w górę przechodzą do następnej i poprzedniej zmiany.

![Zmiany Git po prawej i porównanie pliku Program.cs](../../manual/images/git-changes.png)

W przypadku niezatwierdzonych zmian nie trzeba brać całego pliku:

- **Jedna zmiana:** użyj przycisków między dwiema stronami, aby dodać ją do indeksu, usunąć z indeksu lub odrzucić.
- **Niektóre wiersze:** zaznacz je, kliknij prawym przyciskiem myszy i wybierz **Dodaj zaznaczone wiersze do indeksu**, **Usuń zaznaczone wiersze z indeksu** lub **Odrzuć zaznaczone wiersze**.

Plik, który nie jest tekstem UTF-8, można dodać do indeksu tylko w całości.

## Git Workbench {#git-workbench}

Otwórz **Widok > Git Workbench**. Karta pokazuje 300 najnowszych commitów z ich gałęziami, tagami i wpisami stash. **Wczytaj więcej** pobiera starsze.

![Graf małego repozytorium w Git Workbench](../../manual/images/git-workbench.png)

| Aby to zrobić | Jak |
|---|---|
| Zobaczyć commit i jego pliki | Zaznacz go |
| Porównać dwa commity | Zaznacz oba |
| Znaleźć commit | Wpisz komunikat, autora, gałąź, tag lub skrót w **Szukaj commitów** i naciśnij Enter. Przeszukiwane są tylko wczytane commity |
| Pokazać jedną gałąź lub ukryć zdalne | Użyj listy gałęzi i **Pokaż zdalne gałęzie** na pasku narzędzi |
| Utworzyć gałąź lub tag, wykonać cherry-pick, revert, checkout lub reset | Kliknij commit prawym przyciskiem myszy |
| Przełączyć się na gałąź, scalić ją, zrobić rebase, wypchnąć, zmienić jej nazwę lub usunąć | Kliknij prawym przyciskiem myszy jej nazwę na grafie. Dwukrotne kliknięcie przełącza na nią |
| Zastosować lub usunąć wpis stash | Kliknij go prawym przyciskiem myszy |

Zanim polecenie utraci pracę, przepisze commity lub zmieni zdalne repozytorium, OpenDevelop pyta.

Jeśli otwarty plik ma niezapisany tekst, checkout i twardy reset najpierw pytają. **Anuluj** zachowuje tekst.

Jeśli repozytorium ma podmoduły, wybierz jeden z nich na liście repozytoriów.

### Sprawdzanie, które tagi są wypchnięte {#see-which-tags-are-pushed}

| Graf pokazuje | Tag |
|---|---|
| `v1.0 \| origin` | Jest w zdalnym `origin` |
| `v1.0 \| ↑` | Nie jest w żadnym zdalnym repozytorium |
| `v1.0 \| origin ≠` | Jest na innym commicie w `origin` |
| `v1.0` | Nieznane. Wybierz **Odśwież**, aby zapytać zdalne repozytorium |

Gdy wypychasz gałąź, OpenDevelop oferuje tagi, których zdalne repozytorium nie ma, ale ich nie zaznacza: tag może rozpocząć wydanie. Aby wypchnąć lub usunąć pojedynczy tag, kliknij go prawym przyciskiem myszy.

## Rozwiązywanie konfliktów {#resolve-conflicts}

Gdy scalanie, rebase, cherry-pick lub revert zatrzymuje się na konflikcie, otwierają się **Zmiany Git** i pokazują **Kontynuuj** i **Przerwij**.

1. Kliknij dwukrotnie plik z konfliktem. Dwie strony są u góry, a wynik poniżej.
2. Dla każdego konfliktu wybierz po lewej stronie wyniku **Lewo**, **Prawo** lub **Obie** albo edytuj wynik. Alt+strzałka w dół przechodzi do następnego konfliktu, Alt+strzałka w górę do poprzedniego.
3. Gdy **Conflicts left** wynosi 0, wybierz **Oznacz jako rozwiązany**. Zapisuje to plik, dodaje go do indeksu i zamyka kartę.
4. Gdy wszystkie pliki są rozwiązane, wybierz **Kontynuuj** w **Zmianach Git**. Po scalaniu tworzy to commit scalający.

![Trzy konflikty w pliku Plant.cs, z Lewo, Prawo i Obie obok każdego](../../manual/images/git-merge.png)

Aby wziąć jedną stronę całego pliku, kliknij go prawym przyciskiem myszy w **Zmianach Git** i wybierz **Użyj jednej strony**. To także sposób dla obrazów i dla pliku, który jedna strona usunęła.

**Przerwij** wraca do stanu sprzed. Rozwiązane konflikty zostają utracone.

## Opcje {#options}

W **Narzędzia > Opcje > Git AddIn**:

| Opcja | Wartość domyślna |
|---|---|
| **Automatycznie dodawaj nowe pliki do Gita** | Włączone |
| **Automatycznie usuwaj skasowane pliki z Gita** | Włączone |
| **Ścieżka do gita (puste: znajdź)** | Puste |
| **Git Workbench: liczba commitów wczytywanych naraz** | 300 |
| **Git Workbench: przy otwieraniu repozytorium pytaj zdalne repozytoria o tagi, aby pokazać, które są wypchnięte** | Włączone |

## Ograniczenia {#limits}

- W folderze, któremu nie [ufasz](workspace-trust.md), można przeglądać repozytorium, ale nie można go zmieniać: `git` może uruchamiać programy wskazane przez repozytorium.
- Nie ma interaktywnego rebase i nie można dodawać ani edytować zdalnych repozytoriów.
- [Wersja przeglądarkowa](web.md) też ma te widoki, dla repozytoriów GitHub. Nie ma w niej [hooków, SSH ani Git LFS](web.md#git).

Programiści wypróbowali te widoki w Windows i macOS, a kartę [rozwiązującą konflikty](#resolve-conflicts) tylko w Windows. Ja ich nie wypróbowałem.

## Inne prace z Git {#other-git-work}

Do wszystkiego innego otwórz panel **Terminal** i używaj w nim `git`. **Git Workbench** sam pokazuje wynik. Terminal otwarty poleceniem **Otwórz w terminalu** startuje w folderze projektu, który kliknięto prawym przyciskiem myszy.

Aby sklonować repozytorium GitHub, zobacz [GitHub](github.md).
