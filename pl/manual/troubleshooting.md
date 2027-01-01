# Rozwiązywanie problemów

Znajdź objaw, a potem skorzystaj z linku. Każda pozycja opisuje coś, co zdarza się w obecnej wersji OpenDevelop.

## Budowanie się nie rozpoczyna lub od razu kończy się niepowodzeniem {#the-build-does-not-start-or-it-fails-at-once}

- **Rozwiązanie jest w trybie ograniczonym.** Rozwiązanie, któremu OpenDevelop nie ufa, można czytać i edytować, ale nie można go budować, uruchamiać, debugować ani testować. Wybierz polecenie **Narzędzia > Zaufanie obszaru roboczego**, aby zaufać jego folderowi. Zobacz stronę [Twój pierwszy projekt](first-project.md#open-a-project-you-already-have).
- **Projekt wymaga nowszej wersji .NET.** Do budowania używany jest zestaw SDK wybrany na stronie **Narzędzia > Opcje > Ogólne > .NET SDK**. Jeśli projekt jest przeznaczony dla wersji .NET, której ten zestaw SDK nie obsługuje, wybierz inny zestaw SDK albo użyj przycisku **Dodaj ścieżkę niestandardową**, aby wskazać zestaw w folderze. Zobacz strony [Instalowanie OpenDevelop](installation.md#choose-the-net-sdk) i [Budowanie](building.md).
- **Plik projektu jest stary.** OpenDevelop obsługuje tylko projekty w stylu SDK. Zobacz, [jak rozpoznać i przekonwertować stary projekt](projects.md#sdk-style).

## Kompilacja zatrzymuje się z błędem MSB3086 i al.exe {#al-exe}

W systemie Windows przy użyciu [programu MSBuild z Visual Studio](installation.md#build-tools) projekt z zasobami w drugim języku, takimi jak `Strings.de.resx`, może zatrzymać się z błędem `MSB3086: Task could not find al.exe`. Narzędzie `al.exe` należy do narzędzi zestawu .NET Framework SDK. To samo dzieje się z MSBuild poza OpenDevelop. Wykonaj jedną z tych czynności:

- Zainstaluj narzędzia zestawu .NET Framework SDK za pomocą Visual Studio Installer.
- Dodaj to do pliku projektu. Zestaw .NET SDK zapisze wtedy te pliki sam, bez `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Pierwsze budowanie trwa długo {#the-first-build-takes-a-long-time}

Pierwsze budowanie projektu pobiera jego pakiety NuGet, co może potrwać kilka minut. Projekt używający OpenAvalon pobiera także OpenAvalon. Kolejne budowania są szybkie. Zobacz stronę [Budowanie](building.md#packages).

## Edytor oznacza błędy, których nie ma podczas budowania {#the-editor-marks-errors-that-the-build-does-not-have}

Przed pierwszym budowaniem edytor może oznaczać typy i inne nazwy, których jeszcze nie znajduje. Budowanie pobiera pakiety i tworzy brakujący kod, a oznaczenia znikają. Zbuduj rozwiązanie. Zobacz stronę [Twój pierwszy program OpenAvalon](../ui-framework/first-program.md).

## Widok projektanta jest pusty lub informuje, że nie może nic narysować {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Program, którego nigdy nie zbudowano, nie ma nic do pokazania.** Najpierw zbuduj rozwiązanie. Zobacz stronę [Projektanci wizualni](designers.md).
- **W systemach macOS i Linux nie można narysować programu, który używa WPF firmy Microsoft.** Widok projektanta informuje o tym. Zmień projekt tak, aby używał OpenAvalon. Zobacz stronę [Migrowanie programu WPF lub Windows Forms](../ui-framework/migrating.md).
- **Projekt używa nowszej wersji OpenAvalon niż środowisko IDE.** Widok projektanta prosi wtedy o zaktualizowanie OpenDevelop. Budowanie i uruchamianie programu nadal działa. Zobacz sekcję [Aktualizacje](installation.md#updates).
- **Formularz Windows Forms pokazuje ramki zamiast kontrolek.** Na wolnym komputerze pierwszy formularz otwarty po uruchomieniu środowiska IDE może pozostać modelem szkieletowym, jeśli projekt używa OpenAvalon. Projektant sam narysuje formularz, gdy jego obraz będzie gotowy. Nie ma to wpływu na Twój kod.

## Okno komunikatu pozostaje na ekranie w systemie Linux {#message-box-stays}

W X11 okno komunikatu nad oknem dialogowym może pozostać widoczne po wybraniu **OK**, dopóki nie otworzy się następne okno. Nie pełni już żadnej funkcji i nic nie ginie. Jest to znane ograniczenie OpenDevelop 6.0.1.

## Okna migoczą lub pozostają czarne w systemie Linux z Waylandem {#wayland}

Od wersji 6.0.1 okna są w Waylandzie wyświetlane w nowy sposób, przetestowany tylko w GNOME ze sterownikami Mesa. Jeśli okna migoczą, pozostają czarne lub przestają się odświeżać, uruchom OpenDevelop w ten sposób i [podaj nam](https://github.com/lextudio/OpenDevelop/issues) swój sterownik i środowisko graficzne:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

W Wayland przycisk **Drzewo wizualne na żywo** na plakietce Hot Reload nie przenosi OpenDevelop na wierzch. Przełącz się do jego okna samodzielnie.

## Menu lub klawisz działa dziwnie w GNOME {#gnome}

- Otwarte menu pozostaje otwarte po kliknięciu pulpitu. Naciśnij Escape, aby je zamknąć.
- GNOME sam używa skrótu Ctrl+Alt+F10. Dla polecenia **Wymuś uruchomienie do kursora** wybierz inny skrót w **Narzędzia > Opcje > Ogólne > Klawiatura**.

## Panel Testy jednostkowe nie pokazuje testów lub nie może ich uruchomić {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Panel uruchamia testy tylko za pomocą Microsoft.Testing.Platform. Projekt utworzony z szablonu xUnit, MSTest lub NUnit z .NET 10 używa starszego modułu uruchamiającego VSTest. Zobacz sekcję [Używanie Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Program nigdy nie zatrzymuje się w punkcie przerwania {#a-breakpoint-is-never-hit}

Zbuduj konfigurację Debug i zbuduj program ponownie, jeśli kod zmienił się od ostatniego budowania. Zobacz stronę [Debugowanie](debugging.md#if-a-breakpoint-is-not-hit).

## Brak podpowiedzi lub kolorów w pliku {#no-suggestions-or-no-colors-in-a-file}

Język pliku jest rozpoznawany po rozszerzeniu. Sprawdź je najpierw. Rozwiązanie w trybie ograniczonym ma tylko podstawowe kolorowanie. Zobacz strony [Czcionki, kolory i motywy](appearance.md) i [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Jeśli problem nadal występuje {#still-stuck}

Utwórz zgłoszenie w [GitHubie](https://github.com/lextudio/OpenDevelop/issues). Podaj używaną wersję, którą pokazuje polecenie **Pomoc > O programie**, system operacyjny i wykonane czynności. Pytania i pomysły również są tam mile widziane.
