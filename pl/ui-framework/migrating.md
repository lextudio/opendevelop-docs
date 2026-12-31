# Migrowanie programu WPF lub Windows Forms

Dla wielu programów migracja do [OpenAvalon](openavalon.md) to jeden wiersz w pliku projektu. Ta strona wykonuje ją w OpenDevelop z dwoma małymi przykładami. Zdjęcia pochodzą z macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Uruchom program WPF lub Windows Forms w każdym systemie](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Zanim zaczniesz {#before-you-start}

- Użyj OpenDevelop 6.0.0 lub nowszego.
- Zatwierdź swoją pracę w commicie, aby móc do niej wrócić.
- Plik projektu musi być w stylu SDK: jego pierwszy wiersz podaje `Sdk`. [Przekonwertuj stary projekt](../manual/projects.md#sdk-style) najpierw w Windows.
- Projekt musi być przeznaczony dla .NET 10 lub .NET 11. Jeśli jest przeznaczony dla .NET Framework lub starszego .NET, najpierw uaktualnij go w Windows i sprawdź, czy nadal działa.
- Poszukaj części wymienionych w [Co wymaga więcej pracy](#what-needs-more-work).

## WPF {#wpf}

Przykładem jest [TipCalculator](../../ui-framework/samples/TipCalculator), okno z polem tekstowym, suwakiem i powiązaniami danych.

### 1. Otwórz projekt {#1-open-the-project}

Wybierz **Plik > Otwórz > Projekt/Rozwiązanie** i zaznacz `TipCalculator.csproj`. W macOS i Linux widok projektu `MainWindow.xaml` mówi, że nie może pokazać projektu dla WPF firmy Microsoft:

![Widok projektu mówi, że projekt używa WPF firmy Microsoft, który działa tylko w Windows](../../ui-framework/images/wpf-before.png)

**Buduj > Buduj rozwiązanie** też się tam nie powiedzie. Panel **Lista błędów** mówi, że projektu przeznaczonego dla Windows nie można zbudować w tym systemie operacyjnym. W Windows działa jedno i drugie.

### 2. Zmień SDK {#2-change-the-sdk}

Kliknij projekt w panelu **Projekty** prawym przyciskiem myszy i wybierz **Edytuj plik projektu**. Zmień pierwszy wiersz i nic więcej:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Zapisz plik. OpenDevelop ponownie wczytuje projekt.

![Plik projektu z nowym pierwszym wierszem, a pod nim błędy ostatniego budowania](../../ui-framework/images/wpf-project-file.png)

Platforma docelowa pozostaje `net10.0-windows`, a `UseWPF` też zostaje. Program nadal działa w każdym systemie.

### 3. Zbuduj i obejrzyj okno {#3-build-and-look-at-the-window}

Wybierz **Buduj > Buduj rozwiązanie**. Pierwsze budowanie pobiera OpenAvalon. Widok projektu `MainWindow.xaml` pokazuje wtedy okno, a wiersz pod nim wymienia OpenAvalon:

![Widok projektu pokazuje okno kalkulatora napiwków](../../ui-framework/images/wpf-after.png)

### 4. Uruchom je {#4-run-it}

Wybierz **Debugowanie > Uruchom bez debugera**. Pliki XAML i C# są nadal takie same jak przedtem.

## Windows Forms {#windows-forms}

Przykładem jest [Notes](../../ui-framework/samples/Notes), formularz z polem tekstowym, przyciskiem i listą. Kroki są takie same i jest to ten sam wiersz:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` i platforma docelowa pozostają bez zmian.

Po zbudowaniu widok projektu pokazuje formularz:

![Widok projektu pokazuje formularz programu z notatkami](../../ui-framework/images/winforms-after.png)

## Rozwiązania z kilkoma projektami {#solutions-with-several-projects}

Wersję zapisz raz, w pliku `global.json` w folderze rozwiązania:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Projekty używają wtedy `Sdk="OpenAvalon.Sdk"` bez wersji. Jeśli masz już `global.json`, dodaj do niego część `msbuild-sdks`. Zmień każdy projekt używający WPF lub Windows Forms. Projekty, które nie używają żadnego z nich, pozostają bez zmian.

## Jeśli edytor nadal pokazuje błędy {#if-the-editor-still-shows-errors}

Zbuduj rozwiązanie. Edytor może oznaczać typy nowego SDK i inne nazwy jako błędy, dopóki budowanie nie pobierze pakietów i nie utworzy brakującego kodu.

## Co wymaga więcej pracy {#what-needs-more-work}

Program, który się buduje, nie jest jeszcze gotowy. Te części zależą od Windows, więc przejrzyj je po kolei:

| Twój program używa | Czego się spodziewać |
|---|---|
| Funkcji Windows przez `DllImport`, uchwytów okien (`HWND`) lub COM | Nie istnieją w macOS i Linux. Zastąp je lub wywołuj tylko w Windows. |
| `D3DImage`, Direct3D lub kontrolek natywnych wewnątrz okna | Nieprzenośne. Zaplanuj zamiennik. |
| Drukowania w programie WPF | W macOS i Linux używa CUPS. Przetestuj je na własnych dokumentach. |
| Drukowania w programie Windows Forms | Działa tylko w Windows. Od 12.0.0-preview.225 podgląd wydruku otwiera się też w macOS i Linux, ale jego przycisk **Print** tam zawodzi. |
| `NotifyIcon`, ikony w obszarze powiadomień | Program działa w macOS i Linux, ale żadna ikona się tam nie pokazuje. Nie czyń z niej jedynego sposobu otwierania lub zamykania okna. |
| `RenderTargetBitmap`, na przykład do zapisania okna jako obrazka | Działało w małym programie w macOS. Przetestuj w innych systemach. |
| Czytników ekranu i innych narzędzi dostępności | Częściowe w Windows i macOS, a w Linux jeszcze nic. |
| Bibliotek innych firm | Wiele działa bez zmian. Przetestuj każdą, zwłaszcza jeśli sama wywołuje Windows. |
| Ścieżek plików | Używaj `Path.Combine`. W większości systemów Linux wielkość liter w nazwach plików ma znaczenie. |

Stan każdej części podaje [Co zapewnia OpenAvalon](openavalon.md#what-openavalon-provides).

Następnie przetestuj program w każdym systemie, który chcesz obsługiwać.

Jeśli coś działa z wersją Microsoftu, a tutaj nie, [otwórz zgłoszenie](README.md#getting-help) z małym programem, który to pokazuje.

Wypróbowałem oba przykłady w testowej wersji 6.0.0 w macOS z procesorem Apple silicon, przez automatyzację środowiska IDE: z .NET 11 zbudowały się, otworzyły w projektancie i uruchomiły. Z .NET 10 zbudowały się i uruchomiły. Było to z 12.0.0-preview.220. Z 12.0.0-preview.242 tylko je zbudowałem. Windows i Linux nie wypróbowałem.
