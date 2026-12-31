# GitHub

OpenDevelop może pokazywać Twoje repozytoria w GitHub oraz sklonować i otworzyć jedno z nich. Ta strona dotyczy wersji instalowanej na komputerze. [Wersja przeglądarkowa](web.md#git) loguje się inaczej.

Do używania OpenDevelop nie potrzebujesz konta w GitHub i nigdy sam nie prosi o zalogowanie.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Pracuj z GitHubem](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Co daje zalogowanie {#what-a-sign-in-adds}

| Aby to zrobić | Bez logowania | Po zalogowaniu |
|---|---|---|
| Tworzyć, edytować, budować i debugować projekty | Tak | Tak |
| Klonować publiczne repozytoria | Tak | Tak |
| Widzieć i przeszukiwać swoje repozytoria | Nie | Tak |
| Klonować prywatne repozytoria | Jeśli Git może się zalogować | Tak |
| Wypychać zmiany do GitHub | Jeśli Git może się zalogować | Jeśli Git może się zalogować |

Logowanie służy do listy i klonowania. Gdy później ściągasz lub wypychasz, `git` używa własnego logowania, jak w terminalu.

## Klonowanie i otwieranie repozytorium {#clone-and-open-a-repository}

Potrzebujesz `git` na swoim komputerze.

1. Wybierz **Plik > Otwórz repozytorium GitHub** albo przycisk na stronie startowej.
2. Zaznacz jedno ze swoich repozytoriów. **Szukaj repozytoriów** i lista właścicieli skracają listę. Dla każdego innego repozytorium wpisz `owner/name` lub jego adres w github.com w polu **Repozytorium**.
3. Jeśli chcesz, wybierz inną **Gałąź** lub **Folder**.
4. Wybierz **Klonuj**.

**Anuluj** zatrzymuje trwające klonowanie i usuwa jego nowy folder.

OpenDevelop pobiera też podmoduły. Następnie otwiera rozwiązanie, a w przeciwnym razie projekt lub `README.md`. Jeśli repozytorium jest już w folderze, przycisk ma nazwę **Otwórz**.

Folder nowy dla OpenDevelop może najpierw poprosić o [zaufanie](workspace-trust.md).

## Logowanie {#sign-in}

1. Wybierz **Zaloguj się** na prawym końcu wiersza menu. Tabela pokazuje, co daje zalogowanie.
2. Wybierz tam **Zaloguj się**. OpenDevelop pokaże kod.
3. Wybierz **Kopiuj kod i otwórz GitHub**. Otworzy się przeglądarka.
4. Wpisz kod w GitHub i zezwól aplikacji **OpenDevelop Desktop**. Może ona tylko czytać Twoje repozytoria. Wersja przeglądarkowa używa innej aplikacji.

Twoje zdjęcie i nazwa zastępują wtedy **Zaloguj się**. Wpisuj tylko kod, który pokazuje Ci OpenDevelop, nigdy taki, który ktoś Ci przysłał.

OpenDevelop nigdy nie dostaje Twojego hasła. Przechowuje logowanie w magazynie sekretów systemu, więc po ponownym uruchomieniu pozostajesz zalogowany:

| System | Magazyn |
|---|---|
| Windows | Menedżer poświadczeń |
| macOS | Pęk kluczy |
| Linux | Baza kluczy Twojego pulpitu, przez program `secret-tool`. Bez tego programu logowanie kończy się razem z OpenDevelop |

## Jeśli brakuje prywatnego repozytorium {#if-a-private-repository-is-missing}

OpenDevelop widzi tylko te prywatne repozytoria, do których udzielono aplikacji dostępu:

1. Kliknij swoją nazwę w wierszu menu i wybierz **Zarządzaj dostępem do repozytoriów**.
2. W GitHub wybierz konto lub organizację, a potem repozytoria. Organizacja może musieć to zatwierdzić.
3. Wróć do **Otwórz repozytorium GitHub** i wybierz **Odśwież**.

## Wylogowanie {#sign-out}

Kliknij swoją nazwę i wybierz **Wyloguj się**. Usuwa to logowanie z Twojego komputera. Aby cofnąć też uprawnienie, usuń **OpenDevelop Desktop** w [swoich ustawieniach w GitHub](https://github.com/settings/apps/authorizations).

Tę stronę napisano na podstawie kodu źródłowego. Nikt jeszcze nie zalogował się prawdziwym kontem w wersji instalowanej na komputerze i ja też nie wypróbowałem pozostałych kroków.
