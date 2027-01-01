---
description: Otwieraj i buduj projekty C++ i C++/CLI w OpenDevelop w systemie Windows. Co musi być zainstalowane, jak to sprawdzić i co oznaczają komunikaty o błędach.
---

# Projekty C++

W systemie Windows dodatek **C++ Binding** otwiera i buduje projekty C++ (`.vcxproj`). Ta strona mówi, co trzeba w tym celu zainstalować, jak OpenDevelop to znajduje i jak znaleźć usterkę, gdy projekt się nie wczytuje lub nie buduje.

Potrzebujesz OpenDevelop 6.0.0 lub nowszego i [dodatku](extra-addins.md). Projektów C++ nie można otwierać w macOS ani Linux.

## Czego potrzebujesz {#what-you-need}

| Twoje rozwiązanie zawiera | Zainstaluj za pomocą Visual Studio Installer |
|---|---|
| Tylko projekty C#, Visual Basic lub F# | Nic. Wystarczy zestaw .NET SDK |
| Projekt C++ | Pakiet roboczy **Programowanie aplikacji klasycznych w języku C++** |
| Projekt C++/CLI (budowany z `/clr`) | Ten sam pakiet roboczy oraz pojedynczy składnik **obsługa C++/CLI** dla Twojej wersji narzędzi kompilacji C++ |

Zarówno Visual Studio, jak i mniejsze **Build Tools for Visual Studio** je mają. OpenDevelop ich ze sobą nie dostarcza. Microsoft oferuje oba na swojej [stronie pobierania](https://visualstudio.microsoft.com/downloads/), każde z własnymi [postanowieniami licencyjnymi](https://visualstudio.microsoft.com/license-terms/). Same Build Tools wystarczą, także dla projektu C# dla .NET 11, który używa biblioteki C++/CLI. Aby dodać coś później, zobacz [Modyfikowanie programu Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Następnie wybierz **Plik > Nowy > Rozwiązanie** i wyszukaj `C++`. Szablony to **C++ Console Program**, **C++ Static Library** i **C++/CLI Class Library**. Nowy projekt otwiera się z plikiem źródłowym, `main.cpp` lub `MyClass.cpp`.

Pliki C i C++ otrzymują kolory z dodatku. Aby mieć uzupełnianie i problemy podczas pisania, zainstaluj także pojedynczy składnik **C++ Clang tools for Windows** lub LLVM: dodatek użyje wtedy ich serwera językowego `clangd`. Następnie uruchom ponownie OpenDevelop. Bez `clangd` nie ma uzupełniania, błędy pojawiają się dopiero po budowaniu, a OpenDevelop nie mówi dlaczego.

## Jak to działa {#how-it-works}

Plik `.vcxproj` importuje pliki reguł, które są dostarczane tylko z narzędziami kompilacji C++. Bez nich OpenDevelop nie może nawet odczytać projektu. Dlatego się on nie otwiera, mimo że nie uruchomiono budowania.

| Projekt | Co go buduje |
|---|---|
| Projekt C++ | `MSBuild.exe` z narzędzi kompilacji C++ |
| Projekt .NET, który bezpośrednio lub przez inne projekty odwołuje się do projektu C++ | Ten sam `MSBuild.exe`, ponieważ budowanie odczytuje także projekt C++ |
| Każdy inny projekt .NET, także w tym samym rozwiązaniu | Zestaw .NET SDK wybrany w **Narzędzia > Opcje > .NET SDK** albo MSBuild z Visual Studio, jeśli [to wybrano](installation.md#build-tools) |

Zatem projekt C#, który odwołuje się do projektu C++, niekoniecznie jest budowany zestawem .NET SDK z opcji. Z tego samego powodu `dotnet build` dla niego zawodzi.

OpenDevelop pyta `vswhere`, program Visual Studio Installer, o instalacje na Twoim komputerze. Domyślnie bierze najnowszą, która ma wszystko, czego potrzeba. Wydanie ma pierwszeństwo przed wersją zapoznawczą. Możesz też wybrać instalację lub folder w **Narzędzia > Opcje > .NET SDK**, zobacz [Build Tools w systemie Windows](installation.md#build-tools). Dodatek stosuje się do tego wyboru w OpenDevelop 6.0.1 lub nowszym.

## Szukanie usterki {#find-the-fault}

Przejdź przez te sprawdzenia w podanej kolejności. Polecenia są dla PowerShell.

### 1. Czy jest instalacja? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

To wyświetla foldery wszystkich instalacji. Jeśli lista jest pusta lub `vswhere.exe` nie istnieje, nic nie zainstalowano za pomocą Visual Studio Installer. Folder skopiowany z innego komputera nie zostanie znaleziony.

### 2. Czy ma narzędzia kompilacji C++? {#check-the-tools}

Wstaw do pierwszego wiersza folder z listy:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Wszystkie trzy muszą dać `True` dla co najmniej jednej instalacji. Jeśli nie, dodaj w Visual Studio Installer pakiet roboczy **Programowanie aplikacji klasycznych w języku C++**.

### 3. Czy ma C++/CLI? {#check-cpp-cli}

Tylko dla projektów budowanych z `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Dla innych platform zamiast `x64` wpisz `x86` lub `arm64`. Ścieżka zawiera wersję narzędzi kompilacji C++. Jeśli masz kilka wersji, plik jest potrzebny dla tej, która buduje Twój projekt.

### 4. Czy projekt buduje się poza OpenDevelop? {#build-outside}

Zbuduj ten sam projekt tym samym programem:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

Drugi wiersz dotyczy projektu C#, który odwołuje się do projektu C++.

- **Tu też się nie udaje:** usterka jest w projekcie lub w zainstalowanych narzędziach. Komunikat jest taki sam jak w każdym innym narzędziu, więc można go wyszukać.
- **Tu działa, ale w OpenDevelop nie:** [zgłoś to](https://github.com/lextudio/OpenDevelop/issues) wraz z tekstem z panelu **Dane wyjściowe**.

### 5. Po zainstalowaniu czegoś {#after-an-installation}

Zamknij rozwiązanie i otwórz je ponownie. Jeśli OpenDevelop wcześniej nie znalazł żadnych narzędzi, szuka ich ponownie, więc nie musisz go uruchamiać od nowa. Jeśli już znalazł instalację, nadal jej używa: uruchom ponownie OpenDevelop, aby użyć nowszego Visual Studio zainstalowanego później, albo [wybierz go w opcjach](installation.md#build-tools).

## Komunikaty {#messages}

### „C++ projects need the C++ build tools, which were not found” {#build-tools-not-found}

Projekt nie został wczytany. OpenDevelop nie znalazł instalacji z kompilatorem C++, jego plikami reguł i `MSBuild.exe`.

1. Zainstaluj pakiet roboczy **Programowanie aplikacji klasycznych w języku C++** za pomocą Visual Studio Installer.
2. Otwórz rozwiązanie ponownie.
3. Jeśli komunikat wraca, wykonaj [pierwsze](#check-the-installation) i [drugie sprawdzenie](#check-the-tools).

### „The project uses C++/CLI, whose support was not found” {#cli-support-not-found}

Narzędzia kompilacji C++ są, ale dla budowanej platformy brakuje części dla `/clr`.

1. W Visual Studio Installer wybierz **Modyfikuj**, a potem **Pojedyncze składniki**.
2. Wyszukaj `C++/CLI` i zaznacz obsługę dla wersji Twoich narzędzi kompilacji C++.
3. Zbuduj ponownie. Jeśli komunikat wraca, wykonaj [trzecie sprawdzenie](#check-cpp-cli). Spójrz na wersję w ścieżce.

### MSB4278 {#msb4278}

Oznacza to, że importowany plik nie istnieje i wygląda na część składnika Visual Studio. Zestaw .NET SDK próbował odczytać projekt C++. Zobaczysz to, gdy użyjesz `dotnet build` dla projektu C++ albo projektu, który się do niego odwołuje. Użyj `MSBuild.exe`, jak w [czwartym sprawdzeniu](#build-outside).

Jeśli pojawia się w samym OpenDevelop, sprawdź, czy masz 6.0.0 lub nowszy.

### NETSDK1145 {#netsdk1145}

Oznacza to, że brakuje pakietu zestawu .NET SDK. W przypadku projektu C++ zwykłą przyczyną jest platforma: bez niej projekt C++ liczy się jako projekt dla Win32, a .NET SDK nie ma dla niego takiego pakietu. Podaj platformę, na przykład `-p:Platform=x64`.

OpenDevelop sam podaje platformę. Jeśli widzisz tam ten komunikat lub zostaje mimo platformy, szukaj drugiej przyczyny: Microsoft mówi, że w projektach C++/CLI często wynika z zestawu .NET SDK nowszego niż ten w Visual Studio. Jego [strona o NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) mówi, co zrobić.

## Co nie działa {#limits}

- Projekty C++ działają tylko w Windows.
- Zwykłego programu C++ nie można debugować klawiszem F5. Uruchom go klawiszami Ctrl+F5. Można debugować [bibliotekę C++ programu C#](debugging.md#native-code).
- Nowe rozwiązanie C++ może otworzyć się z kartą mówiącą, że zostało utworzone w poprzedniej wersji. Nie ma czego uaktualniać: zamknij kartę.
- C++/CLI służy do bibliotek. .NET nie obsługuje programów C++/CLI.
- Edytor C# uzupełnia typy biblioteki C++/CLI po jej pierwszym zbudowaniu.

Programiści wypróbowali w Windows projekt C# dla .NET 11 z odwołaniem do projektu C++/CLI, z Build Tools 2026 18.11 i .NET SDK 11.0.100, bez Visual Studio. Zbudował się, uruchomił i klawiszem F5 zatrzymał się w punktach przerwania w kodzie C#, a edytor C# uzupełniał typy biblioteki. Starszych wersji nie wypróbowano. Zbudowali też program konsolowy i bibliotekę statyczną w konfiguracjach Debug i Release, uruchomili program i dwukrotnie klikali błędy kompilatora na **Liście błędów**. Z dodatkiem z wydania `v6.0.0-rc12` zbudowali program konsolowy na komputerze bez `clangd`: kolory i **Lista błędów** działały. Reszta tej strony, w tym samo `clangd`, pochodzi ze źródeł dodatku. Sam tego nie wypróbowałem.
