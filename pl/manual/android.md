# Android SDK i emulatory

Dwa okna OpenDevelop zajmują się narzędziami Androida: **Menedżer Android SDK** instaluje i usuwa części Android SDK, a **Menedżer urządzeń** wymienia urządzenia, na które mogą być ukierunkowani projektanci, w tym emulatory Androida. Oba uruchamiają narzędzia wiersza polecenia Android SDK (`sdkmanager`, `avdmanager`) i pokazują to, co one zgłaszają.

Okna te wypróbowano w systemie macOS (Apple silicon) z Android SDK już zainstalowanym w `~/Library/Android/sdk` oraz z OpenDevelop 5.9.8 i testową wersją 6.0.0, jak zaznaczono niżej. Systemów Windows i Linux nie wypróbowano.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twoja pierwsza aplikacja mobilna](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Otwieranie okien {#open-the-windows}

Obie pozycje znajdują się w menu **Narzędzia**: **Menedżer Android SDK...** i **Menedżer urządzeń...**.

## Który Android SDK jest używany {#which-android-sdk-is-used}

Budowanie i debugowanie w środowisku IDE używają tego samego zestawu SDK. Środowisko IDE bierze pierwszy z następujących:

1. `AndroidSdkDirectory`, jeśli ustawia go Twój projekt.
2. Zmienna środowiskowa `AndroidSdkDirectory`, z którą uruchomiono środowisko IDE.
3. Folder wybrany w Menedżerze Android SDK.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Zwykły folder Twojego systemu, na przykład `~/Library/Android/sdk` w macOS.

W przypadku folderów z punktów od 3 do 6 folder bez `platform-tools/adb` lub bez `platforms` jest pomijany i żaden komunikat o tym nie informuje. Budowanie z wiersza polecenia nie odczytuje wyboru z Menedżera Android SDK.

W systemie macOS z procesorem Apple silicon nowa aplikacja na Androida zbudowała się w środowisku IDE bez ustawienia SDK, podczas gdy `dotnet build` w wierszu polecenia na tym samym komputerze zakończył się błędem XA5207. Nie wypróbowałem powyższej kolejności ani debugowania.

## Menedżer Android SDK {#android-sdk-manager}

![Okno Menedżer Android SDK](../../manual/images/android-sdk-manager.png)

Okno ma tytuł **Android SDK i narzędzia**. Od góry do dołu:

- **Lokalizacja Android SDK** to pole z listą rozwijaną i przyciskiem **...** do wyszukania folderu. Testowy zestaw SDK w `~/Library/Android/sdk` znaleziono bez żadnych ustawień.
- Karty **Platformy** i **Narzędzia**. Każda to drzewo z kolumnami Nazwa, Wersja, Rozmiar i Stan. Wskazówka nad drzewem brzmi „Zaznacz lub odznacz elementy do zainstalowania lub usunięcia.”
- Przycisk w lewym dolnym rogu z napisem na przykład „Dostępne aktualizacje: 2”, licznik „Zainstaluj: 0” i przycisk **Zastosuj zmiany**. Na zrzucie ekranu, gdzie nic nie jest zaznaczone, **Zastosuj zmiany** jest wyszarzony.

Karta **Platformy** ma po jednym węźle dla każdego poziomu API, na przykład „API Level 36” i „Android 15.0 (API 35)”, oraz węzeł dla każdej wersji zapoznawczej. Wypełniony kwadrat w polu wyboru oznacza, że zainstalowana jest część, ale nie wszystkie pakiety poniżej węzła.

Na testowym komputerze narzędzie wymieniło 613 pakietów, z czego 13 zainstalowanych: trzy platformy, cztery wersje Build-Tools, Platform-Tools, dwie wersje Command-line Tools, Emulator, jeden obraz systemu i jeden NDK. Odczytanie listy trwa kilka sekund.

### Instalowanie i usuwanie pakietów {#install-and-remove-packages}

Zaznacz pakiet lub odznacz zainstalowany i naciśnij **Zastosuj zmiany**. Kolumna Stan pokazywała podczas instalacji „Do zainstalowania”, a potem „Zainstalowane”. Nie widziałem tekstu podczas usuwania.

Wypróbowałem to z małym pakietem `sources;android-30` („Sources for Android 30”). Pokazał „Do zainstalowania”, a po około 20 sekundach „Zainstalowane”, i folder `~/Library/Android/sdk/sources/android-30` istniał. Usunąłem go w ten sam sposób i folder zniknął. Było to w testowej wersji 6.0.0. Programiści OpenDevelop mówią, że instalowanie pakietu w 5.9.8 mogło zakończyć się błędem „Broken pipe”; nie wypróbowałem tego w 5.9.8. Większych pakietów i obrazów systemu nie wypróbowano.

Nie wypróbowano: karty **Narzędzia**, przycisku **...**, wyboru innej lokalizacji SDK ani przycisku „Dostępne aktualizacje”.

## Menedżer urządzeń {#device-manager}

![Okno Menedżer urządzeń](../../manual/images/android-device-manager.png)

Okno ma tytuł **Zarządzaj urządzeniami**. Ma jedną listę dla każdego rodzaju urządzeń:

- **Ten komputer**,
- **Symulatory iOS** z ich środowiskiem uruchomieniowym i stanem,
- **Emulatory Androida** z ich poziomem API i stanem.

Wiersz nad listą informuje, czy każde źródło jest gotowe, na przykład „iOS simulators: ready   Android emulators: ready”. Lista emulatorów Androida pojawia się kilka sekund po otwarciu okna. Okno odczytuje ją, uruchamiając `avdmanager list avd`. Na testowym komputerze pokazało jedno istniejące urządzenie wirtualne, `maui_preview_35`, ze środowiskiem „Android API 35” i stanem Shutdown. Sprawdziłem, że `avdmanager` wymienia to samo urządzenie.

Przyciski po prawej to **Uruchom**, **Zatrzymaj**, **Edytuj...**, **Usuń...** i **Ukryj w selektorach**, potem **Nowe symulatory iOS...** i **Nowy emulator Androida...** oraz **Odśwież**. Pierwsze pięć działa na zaznaczonym wierszu i jest wyszarzone, gdy nic nie jest zaznaczone. **Odśwież** ponownie odczytuje wszystkie źródła; wypróbowano to i lista się nie zmieniła.

W teście nie udało mi się zaznaczyć wiersza myszą, więc **Uruchom**, **Zatrzymaj**, **Edytuj...**, **Usuń...** i **Ukryj w selektorach** nie zostały wypróbowane.

### Nowy emulator Androida {#new-android-emulator}

![Okno Utwórz urządzenie wirtualne z Androidem](../../manual/images/android-new-emulator.png)

**Nowy emulator Androida...** otwiera okno **Utwórz urządzenie wirtualne z Androidem**:

- Po lewej: **Nazwa**, **Urządzenie bazowe**, **Procesor**, **System operacyjny** oraz pola wyboru **Google APIs** i **Google Play Store**.
- Pośrodku: tabela właściwości z wartością każdej z nich (bateria, aparaty, rdzenie CPU, GPS, tryb emulacji GPU, gęstość LCD, pamięć (RAM), rozmiar karty SD i inne), przycisk na końcu każdego wiersza do jej usunięcia oraz **Dodaj właściwość** z przyciskiem **Dodaj** dla kolejnych.
- Po prawej: **Szczegóły**.
- Na dole **Anuluj** i **Zapisz**.

W teście pola **Urządzenie bazowe** i **System operacyjny** były puste po otwarciu okna, a **Procesor** pokazywał `x86_64`, mimo że Mac ma procesor arm64 i zainstalowany obraz systemu jest dla arm64. Jedynym zainstalowanym obrazem był `arm64-v8a`; nie sprawdziłem, czy okno go oferuje. Nie wypełniłem formularza, nie nacisnąłem **Zapisz** ani nie uruchomiłem emulatora.

## Czego nie wypróbowano {#what-was-not-tried}

- Tworzenia, edytowania, uruchamiania, zatrzymywania i usuwania urządzenia wirtualnego.
- Menedżera urządzeń w systemach Windows i Linux oraz Menedżera Android SDK w systemie innym niż macOS.
- Uruchamiania programu na emulatorze lub telefonie.
