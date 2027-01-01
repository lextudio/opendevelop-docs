# Okno Opcje

**Narzędzia > Opcje** otwiera okno z ustawieniami OpenDevelop. Drzewo po lewej wymienia strony pogrupowane w kategorie, a wybrana strona jest pokazywana po prawej. W tym podręczniku **Narzędzia > Opcje > Edytor tekstu > Ogólne** oznacza: otwórz okno, wybierz **Edytor tekstu**, a potem **Ogólne**.

To, które strony widzisz, zależy od systemu i posiadanych [dodatków](addins.md). Na przykład **Okno macOS** jest tylko w macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Poznaj OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Ogólne {#general}

| Strona | Co ustawia |
|---|---|
| **Wersja językowa** | Język menu i okien. Od wersji 6.0.1 każdy język ma na liście swoją własną nazwę. Od wersji 6.0.2 ten sam wybór daje [przycisk w wierszu menu](installation.md#language-of-the-ide). |
| **Wygląd** | Styl wizualny, pasek stanu i paski narzędzi oraz położenie kart dokumentów. |
| **Motyw IDE** | Jasny, ciemny lub niebieski motyw okien. Zobacz [Czcionki, kolory i motywy](appearance.md). |
| **Klawiatura** | Skróty, a od wersji 6.0.1 także schemat klawiszy. Zobacz [Skróty klawiaturowe](shortcuts.md). |
| **Projekty i rozwiązania** | Jak budowane są projekty. Zobacz [Budowanie](building.md#build-options). |
| **.NET SDK** | Zestaw SDK, który buduje, debuguje i testuje Twoje projekty. Zobacz [Instalowanie OpenDevelop](installation.md#choose-the-net-sdk). |
| **Wczytaj/Zapisz** | Wczytywanie danych użytkownika, wykrywanie zmian wprowadzonych poza środowiskiem IDE, domyślne kodowanie plików i to, czy usuwane pliki trafiają do [kosza](projects.md#delete). |
| **Okno danych wyjściowych** | Format, zawijanie wierszy i czcionka panelu **Dane wyjściowe**. |
| **Lista zadań** | Znaczniki komentarzy zbierane przez panel **Lista zadań**. |
| **Aktualizacje** | Sprawdzanie nowszych wersji. Zobacz [Instalowanie OpenDevelop](installation.md#updates). |

Nowa **Wersja językowa** działa bez ponownego uruchamiania na pasku menu, tytułach paneli, pasku stanu, przeglądarce zestawów i panelu **Czat**. Przełączałem między angielskim, chińskim uproszczonym i japońskim w macOS. Kilka tekstów zachowuje stary język do ponownego uruchomienia, na przykład komunikat o trybie ograniczonym już widoczny na pasku stanu i sumę w panelu **Testy jednostkowe**.

**Okno macOS** i **Terminal** opisuje strona [Czcionki, kolory i motywy](appearance.md). Kategoria zawiera też **Funkcje w wersji zapoznawczej**.

## Programowanie {#coding}

**Generowanie kodu**, **Edytuj standardowe nagłówki** i **Szablony kodu**. Szablony opisuje strona [Edytowanie kodu](editor.md#code-templates).

## Edytor tekstu {#text-editor}

**Uzupełnianie kodu**, **Ogólne**, **Znaczniki i linijki** oraz **Zachowanie** opisuje strona [Edytowanie kodu](editor.md#display-options). **Motyw składni** i **Podświetlanie** opisuje strona [Czcionki, kolory i motywy](appearance.md). Kategoria zawiera też **Czcionki i kolory**, **Opcje XML**, **Schematy XML** i **Edytor WPF**.

## Narzędzia {#tools}

**Podpisywanie iOS**, **Podpisywanie Android** i **Podpisywanie Windows** przechowują Twoje zespoły, klucze i certyfikaty. Zobacz [Publikowanie programu](publishing.md#signing) i [Podpisywanie aplikacji na iOS](ios-apps.md#sign-the-app).

**Narzędzia zewnętrzne** wymienia programy uruchamiane z OpenDevelop. **Odwołania do usług** ustawia ścieżkę narzędzia tworzącego odwołania do usług. **Testy jednostkowe** ma opcje [panelu Testy jednostkowe](unit-testing.md).

## Zarządzanie pakietami {#package-management}

**Ogólne** i **Źródła pakietów**. Zobacz [Budowanie](building.md#packages).

## Dodatki {#addins}

**Ogólne** i **Zaufane repozytoria**. Zobacz [Dodatki](addins.md).

## Debugowanie {#debugging}

**Ogólne** może stosować zmiany Hot Reload przy każdym zapisie; zobacz [Debugowanie](debugging.md#change-code-while-it-runs). Kategoria zawiera też **Symbole**.

## Projektanci i kontrola wersji {#designers-and-version-control}

**Projektant formularzy Windows** ma strony **Ogólne**, **Opcje siatki** i **Model lokalizacji**. **Obszar projektanta** ma opcje projektanta WPF, a **Git AddIn** opcje poleceń Git. Zobacz [Projektanci wizualni](designers.md) i [Git](git.md).
