---
description: Pobierz i zainstaluj OpenDevelop w systemie Windows, macOS lub Ubuntu i wybierz potrzebne środowisko uruchomieniowe .NET i zestaw SDK.
---

# Instalowanie OpenDevelop

Aby wypróbować OpenDevelop bez instalowania czegokolwiek, otwórz [wersję przeglądarkową](web.md) w przeglądarce Chrome lub Edge. Jest to wersja zapoznawcza, nie tak stabilna jak wersja instalowana na komputerze.

## Czego potrzebujesz {#what-you-need}

- Komputera z systemem Windows, macOS lub Ubuntu. Zobacz sekcję [Obsługiwane systemy](#supported-systems). Wersje na [tablety z Androidem](../features/mobile-and-web.md#on-an-android-tablet) i na [iPada](../features/mobile-and-web.md#on-the-ipad) pojawią się wkrótce.
- [Środowiska uruchomieniowego .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), w którym działa sam program OpenDevelop.
- Zestawu .NET SDK, który buduje Twoje projekty. Instalator zestawu SDK zawiera pasujące środowisko uruchomieniowe, więc zestaw .NET 11 SDK obejmuje jedno i drugie. Nowe projekty są przeznaczone dla .NET 10, jeśli jego środowisko uruchomieniowe też jest zainstalowane, a w przeciwnym razie dla najnowszej wersji, którą masz.
- Projekty, które już masz, muszą być [w stylu SDK](projects.md#sdk-style). Starsze pliki projektów nie są obsługiwane.

## Obsługiwane systemy {#supported-systems}

| System | Procesor | Obsługa |
|---|---|---|
| Windows | x64, ARM64 | Oficjalna |
| macOS | Procesor Apple | Oficjalna |
| Ubuntu 26.04 lub nowszy | x64, ARM64 | Oficjalna |
| Inne dystrybucje systemu Linux | x64, ARM64 | W miarę możliwości |

**Oficjalna** oznacza, że budujemy i testujemy OpenDevelop dla tego systemu i pracujemy nad usuwaniem występujących w nim usterek.

**W miarę możliwości** oznacza, że OpenDevelop może działać w tym systemie, ale go tam nie testujemy. Dystrybucja musi mieć bibliotekę glibc 2.43 lub nowszą. Możesz zgłosić usterkę, ale nie obiecujemy jej naprawienia. Jeśli usterka występuje także w systemie Ubuntu, napisz o tym w zgłoszeniu.

To, co ten podręcznik mówi o środowisku IDE w systemie Linux, dotyczy Ubuntu.

## Pobieranie i uruchamianie {#download-and-start}

Pobierz plik dla swojego systemu ze [strony wydań](https://github.com/lextudio/OpenDevelop/releases) i przeczytaj o znanych problemach w informacjach o wersji.

**Windows.** Wyodrębnij plik `OpenDevelop-win.7z`. Windows 11 samodzielnie otwiera pliki `.7z`; starsze wersje wymagają programu 7-Zip. Uruchom plik `OpenDevelop.exe` albo, na komputerze ARM64, plik `OpenDevelopARM64.exe`.

W wydaniach jest także plik `OpenDevelop-setup.exe` dla systemu Windows 11. Pobiera on OpenDevelop, pyta o folder i instaluje w nim program. Używa najnowszego wydania. Folder w Twoim profilu użytkownika nie wymaga uprawnień administratora. Instalator nie instaluje .NET: ostrzega, gdy brakuje środowiska uruchomieniowego. Jeśli środowisko IDE się nie uruchamia, zobacz stronę [Uruchamianie OpenDevelop w systemie Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Otwórz plik `OpenDevelop-macos.dmg` i skopiuj OpenDevelop do folderu Aplikacje. Za pierwszym razem macOS pyta, czy otworzyć program pobrany z internetu: wybierz **Otwórz**. Od wersji 6.0.0 program OpenDevelop jest podpisany i sprawdzony przez Apple.

Jeśli macOS odmówi otwarcia starszej wersji, usuń znacznik kwarantanny i uruchom ją ponownie:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu i inne dystrybucje systemu Linux.** Wyodrębnij plik `OpenDevelop-linux-x64.tar.xz` lub `OpenDevelop-linux-arm64.tar.xz` i uruchom znajdujący się w nim plik `OpenDevelop`. Jeśli program się nie uruchamia, na stronie [Uruchamianie OpenDevelop w systemie Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) znajdziesz wymagane biblioteki.

Od wersji 6.0.1 skrypt startowy `OpenDevelop` znajduje także zestaw SDK platformy .NET, którego nie ma w `PATH`, na przykład w `~/.dotnet`. Jeśli nie znajdzie środowiska uruchomieniowego .NET 11, informuje, co zainstalować.

Okna dialogowe otwierania i zapisywania plików i folderów używają programu `zenity` lub `kdialog`. Jeśli żaden z nich nie jest zainstalowany, takie okno się nie pojawia. W systemie Ubuntu zainstaluj jeden z nich poleceniem `sudo apt install zenity`.

## Wybór zestawu .NET SDK {#choose-the-net-sdk}

OpenDevelop kompiluje, debuguje i testuje Twoje projekty za pomocą zestawu SDK wybranego na stronie **Narzędzia > Opcje > Ogólne > .NET SDK**. Domyślnie jest to zestaw SDK zainstalowany dla całego systemu.

Strona zawiera listę zestawów SDK znalezionych przez OpenDevelop, do .NET SDK 11 włącznie. Aby użyć innego, na przykład nowszego zestawu SDK lub zestawu wyodrębnionego do folderu, wybierz przycisk **Dodaj ścieżkę niestandardową...**.

### Narzędzia kompilacji w systemie Windows {#build-tools}

W systemie Windows ta sama strona ma grupę **Narzędzia kompilacji**. Określa ona, który program kompiluje projekty .NET:

- **Kompiluj projekty .NET za pomocą interfejsu wiersza polecenia platformy .NET** — ustawienie domyślne.
- **Kompiluj projekty .NET za pomocą programu MSBuild z Visual Studio**. Przywracanie, kompilacja, ponowna kompilacja, czyszczenie i publikowanie są wtedy wykonywane tym programem, z wybranym wyżej zestawem SDK. Publikowania z tym ustawieniem nie sprawdzano.

Niżej wybiera się używany program Visual Studio lub Build Tools: **Automatycznie**, czyli najnowszy, jeden z listy albo wskazany folder. [Projekty C++](cpp-projects.md) i projekty, które się do nich odwołują, zawsze go wymagają, niezależnie od wyboru powyżej. Jeśli wybranego już nie ma, pojawia się komunikat. OpenDevelop nie bierze zamiast niego innego. Zmiana działa od razu, bez ponownego uruchamiania.

Przy użyciu MSBuild należy pamiętać, że:

- Projekty F# wymagają kompilatora F#, który dodaje się w Visual Studio Installer. Bez niego należy używać interfejsu wiersza polecenia platformy .NET.
- Jeśli program Visual Studio jest za stary dla wybranego zestawu SDK, OpenDevelop bierze z tego samego folderu najnowszy starszy zestaw SDK, którego ten program Visual Studio może użyć i który jest wystarczająco nowy dla projektów. Jeśli takiego nie ma lub `global.json` ustala zestaw SDK, pojawia się komunikat. Tego przypadku nie sprawdzano.
- Projekt korzystający z OpenAvalon wymaga wersji OpenAvalon dostarczanej z OpenDevelop 6.0.1 lub nowszej. Starszych wersji nie da się skompilować za pomocą MSBuild.
- Projekt z zasobami w drugim języku może zatrzymać się z błędem `MSB3086`. Zobacz [Rozwiązywanie problemów](troubleshooting.md#al-exe).

## Aktualizacje {#updates}

Polecenie **Pomoc > Sprawdź aktualizacje** szuka nowszego wydania. Aby zaktualizować program, pobierz nową wersję i zastąp nią starą. Twoje ustawienia są przechowywane w folderze Twojego konta użytkownika, a nie w folderze programu.

::: tip Jeśli masz wersję kandydującą 6.0.0
Polecenie **Sprawdź aktualizacje** oferuje najnowszą wersję w RC9 i nowszych. W RC8 i starszych informuje, że masz najnowszą wersję: pobierz ją wtedy samodzielnie ze [strony wydań](https://github.com/lextudio/OpenDevelop/releases).
:::

Jeśli OpenDevelop zainstalowano w systemie Windows za pomocą pliku `OpenDevelop-setup.exe`, uruchom ten plik ponownie, aby zaktualizować program. OpenDevelop możesz usunąć na stronie **Ustawienia > Aplikacje** systemu Windows.

## Język środowiska IDE {#language-of-the-ide}

Język menu i okien wybierzesz na stronie **Narzędzia > Opcje > Ogólne > Wersja językowa**. Oprócz angielskiego dostępnych jest 21 języków: chiński (uproszczony i tradycyjny), czeski, niderlandzki, fiński, francuski, niemiecki, węgierski, włoski, japoński, koreański, norweski, polski, portugalski (Portugalia i Brazylia), rumuński, rosyjski, hiszpański (Hiszpania i Meksyk), szwedzki i turecki.

Od OpenDevelop 6.0.2 możesz też użyć przycisku języka na prawym końcu wiersza menu, na lewo od **Zaloguj się** lub od swojego konta GitHub. Wyświetla on języki pod ich własnymi nazwami, ze znacznikiem wyboru przy bieżącym, a wybór działa od razu. Przycisk jest przeznaczony dla myszy. Z klawiatury korzystaj ze strony opcji.

Wiele tekstów to tłumaczenia wykonane przez sztuczną inteligencję, których nie przeczytał jeszcze żaden rodzimy użytkownik języka. Napisz nam, co jest nie tak, w [zgłoszeniu dotyczącym Twojego języka](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Dalej: [Twój pierwszy projekt](first-project.md).
