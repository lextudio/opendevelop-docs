# Czcionki, kolory i motywy

## Motyw środowiska IDE {#theme-of-the-ide}

Motyw okien i menu wybierz w obszarze **Narzędzia > Opcje > Ogólne > Motyw IDE**: Visual Studio jasny, ciemny lub niebieski.

Paski tytułu okna i okien dialogowych w Windows podążają za motywem. W Windows 10 są tylko jasne lub ciemne. W Linux podążają za nim tam, gdzie pulpit pozwala programowi wybierać. Tego nie wypróbowałem.

Pasek tytułu okna dialogowego w macOS również jest jasny lub ciemny zależnie od motywu.

W systemie macOS ustawienie **Narzędzia > Opcje > Ogólne > Okno macOS** decyduje, czy menu znajduje się na pasku menu macOS i czy okno jest przezroczyste.

## Pytania i ostrzeżenia {#message-boxes}

Okna z pytaniami i ostrzeżeniami są zgodne z motywem. Naciśnij Y lub N, aby odpowiedzieć na pytanie typu tak/nie, oraz Ctrl+C, aby skopiować tekst, na przykład do zgłoszenia błędu. Klawisz Escape anuluje, ale pytanie mające tylko **Tak** i **Nie** pozostaje otwarte. Tego jeszcze nie wypróbowałem.

## Czcionka edytora {#editor-font}

Czcionkę i jej rozmiar wybierz w obszarze **Narzędzia > Opcje > Edytor tekstu > Ogólne**. Na tej samej stronie włącza się ligatury. Czcionka edytora nie zmienia menu ani paneli.

Domyślna to OpenMono, dostarczana z OpenDevelop, więc nie trzeba jej instalować. Terminal ma własną czcionkę w obszarze **Narzędzia > Opcje > Ogólne > Terminal**.

Aby użyć innej czcionki, najpierw zainstaluj ją w systemie operacyjnym:

- Windows: wybierz **Zainstaluj** w menu kontekstowym pliku czcionki.
- macOS: otwórz plik w aplikacji Font Book.
- Linux: skopiuj plik do `~/.local/share/fonts` i uruchom `fc-cache`.

Uruchom ponownie OpenDevelop, jeśli czcionki nie ma na liście. Wybierz czcionkę o stałej szerokości, bo inaczej kolumny kodu się nie wyrównają. Znaki, których czcionka nie ma, na przykład chińskie lub emoji, są wyświetlane inną czcionką.

Pamiętaj, że

- W systemie Windows OpenDevelop używa ClearType.
- W systemie macOS OpenDevelop używa Core Text dla małego tekstu w edytorze, menu i panelach.
- W systemie Linux OpenDevelop używa FreeType. Jeśli brakuje systemowej biblioteki FreeType, OpenDevelop używa wbudowanego renderera.

## Kolory kodu {#colors-of-the-code}

**Narzędzia > Opcje > Edytor tekstu > Motyw składni** wybiera kolory kodu we wszystkich plikach, które mają kolory, w tym C#. Wybierasz jeden motyw dla jasnych motywów środowiska IDE i jeden dla ciemnych. Edytor przełącza się między nimi razem ze środowiskiem IDE, a nowy wybór działa od razu.

| Dla | Motywy |
|---|---|
| Jasne motywy środowiska IDE | AtomOneLight, HighContrastLight, Light, LightPlus (domyślny), QuietLight, SolarizedLight, VisualStudioLight |
| Ciemny motyw środowiska IDE | Abbys, AtomOneDark, Dark, DarkPlus (domyślny), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Motyw koloruje też nazwy znane usłudze językowej, takie jak klasy, metody, parametry i pola.

### Własne motywy składni {#your-own-syntax-themes}

Własne motywy składni są nowością w 6.0.0. Znajdują się na stronie **Narzędzia > Opcje > Edytor tekstu > Własne motywy składni**. Każdy motyw ma nazwę i jest przechowywany, dopóki go nie usuniesz. Pojawia się w obszarze **Motyw składni** jako „*nazwa* (custom)”, po stronie jasnej lub ciemnej.

Aby zmienić niektóre kolory motywu, który Ci się podoba:

1. Wybierz motyw w obszarze **Motyw składni**.
2. Na stronie **Własne motywy składni** wybierz **Kopiuj bieżący...** i nadaj kopii nazwę.
3. Wybierz **Edytuj kolory...**. Każdy element, taki jak komentarz, słowo kluczowe lub nazwa klasy, ma kolor (`#RRGGBB`), pole **Pogrubienie** i przycisk **Resetuj**. Pusty kolor zachowuje kolor motywu.
4. Wybierz kopię w obszarze **Motyw składni**.

Aby przenieść motyw z innego edytora, na stronie **Własne motywy składni** wybierz **Importuj...** i nadaj motywowi nazwę. Każdy import tworzy nowy motyw. Import przyjmuje:

| Plik | Uwagi |
|---|---|
| Visual Studio `.vssettings` | Kolory kodu. O tym, czy motyw jest jasny, czy ciemny, decyduje tło zwykłego tekstu. Kolory ustawione na automatyczne pochodzą z motywu Visual Studio jasnego lub ciemnego. |
| Visual Studio `.vstheme` | Tylko kolory edytora tekstu. Format nie ma pogrubienia, więc nic nie jest pogrubione. |
| Motyw kolorów VS Code `.json` | O tym, czy jest jasny, czy ciemny, decyduje jego `type`. Rodzaj kodu, który motyw pozostawia bez koloru, otrzymuje kolor z Light+ lub Dark+, a nie kolor zwykłego tekstu. |

Rozszerzenie VS Code (`.vsix`) nie jest odczytywane. Rozpakuj je i zaimportuj plik `.json` z jego folderu `themes`. Plik `.tmTheme` też nie jest odczytywany.

**Zmień nazwę** i **Usuń** znajdują się na tej samej stronie; usuwanie najpierw pyta. Jeśli usuniesz motyw, który jest w użyciu, edytor wraca do LightPlus lub DarkPlus.

Te kroki sprawdzono w testowej wersji 6.0.0 w systemie macOS przez automatyzację środowiska IDE, a nie ręcznie. Samego okna **Edytuj kolory** nie otwierano.

**Narzędzia > Opcje > Edytor tekstu > Podświetlanie** zmienia kolory wokół kodu: tło i zwykły tekst, zaznaczenie, numery wierszy, znaczniki i linijkę kolumn. Przycisk importu pobiera te kolory z pliku Visual Studio `.vssettings` i ignoruje kolory kodu. Importu nie wypróbowano.

Te ustawienia zmieniają tylko kolory. Uzupełnianie, błędy i nawigacja od nich nie zależą.

## Jeśli plik nie ma kolorów {#if-a-file-has-no-colors}

Język pliku jest rozpoznawany po rozszerzeniu, więc najpierw sprawdź je. Rozwiązanie w trybie ograniczonym ma tylko podstawowe kolorowanie; zobacz [Twój pierwszy projekt](first-project.md#open-a-project-you-already-have).
