---
description: Otevírejte a sestavujte v OpenDevelopu ve Windows projekty C++ a C++/CLI. Co musí být nainstalováno, jak to ověřit a co znamenají chybové zprávy.
---

# Projekty C++

Ve Windows otevírá a sestavuje projekty C++ (`.vcxproj`) doplněk **C++ Binding**. Tato stránka uvádí, co pro to musí být nainstalováno, jak to OpenDevelop najde a jak najít chybu, když se projekt nenačte nebo nesestaví.

Potřebujete OpenDevelop 6.0.0 nebo novější a [doplněk](extra-addins.md). Projekty C++ nelze otevřít v macOS ani Linuxu.

## Co potřebujete {#what-you-need}

| Vaše řešení obsahuje | Nainstalujte pomocí instalačního programu Visual Studia |
|---|---|
| Jen projekty C#, Visual Basic nebo F# | Nic. Stačí sada .NET SDK |
| Projekt C++ | Úlohu **Desktop development with C++** |
| Projekt C++/CLI (sestavený s `/clr`) | Stejnou úlohu a jednotlivou komponentu **C++/CLI support** pro vaši verzi nástrojů sestavení C++ |

Obsahuje je Visual Studio i menší **Build Tools for Visual Studio**. OpenDevelop je s sebou nepřináší. Microsoft nabízí obojí na své [stránce pro stažení](https://visualstudio.microsoft.com/downloads/), každé s vlastními [licenčními podmínkami](https://visualstudio.microsoft.com/license-terms/). Samotné Build Tools stačí, i pro projekt C# pro .NET 11, který používá knihovnu C++/CLI. Chcete-li něco přidat později, viz [Úprava Visual Studia](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Potom zvolte **Soubor > Nový > Řešení** a vyhledejte `C++`. Šablony jsou **C++ Console Program**, **C++ Static Library** a **C++/CLI Class Library**. Nový projekt se otevře se zdrojovým souborem `main.cpp` nebo `MyClass.cpp`.

Soubory C a C++ dostávají barvy od doplňku. Pro doplňování a hlášení problémů během psaní nainstalujte také jednotlivou komponentu **C++ Clang tools for Windows**, nebo LLVM: doplněk pak použije jejich jazykový server `clangd`. Potom OpenDevelop restartujte. Bez `clangd` není doplňování, chyby se ukazují jen po sestavení a OpenDevelop neuvádí proč.

## Jak to funguje {#how-it-works}

Soubor `.vcxproj` importuje soubory pravidel, které jsou jen součástí nástrojů sestavení C++. Bez nich OpenDevelop nedokáže projekt ani přečíst. Proto se neotevře, i když jste sestavení nespustili.

| Projekt | Co ho sestavuje |
|---|---|
| Projekt C++ | `MSBuild.exe` z nástrojů sestavení C++ |
| Projekt .NET, který odkazuje na projekt C++, přímo nebo přes jiné | Tentýž `MSBuild.exe`, protože sestavení čte i projekt C++ |
| Každý jiný projekt .NET, i ve stejném řešení | Sada .NET SDK zvolená v části **Nástroje > Možnosti > .NET SDK**, nebo MSBuild z Visual Studia, pokud jste [to zvolili](installation.md#build-tools) |

Projekt C#, který odkazuje na projekt C++, tedy nemusí být sestaven sadou .NET SDK z možností. Ze stejného důvodu na něm `dotnet build` selže.

OpenDevelop se na instalace ve vašem počítači ptá programu `vswhere` z instalačního programu Visual Studia. Ve výchozím nastavení vezme nejnovější instalaci, která má všechno potřebné. Finální vydání má přednost před verzí Preview. Instalaci nebo složku můžete také vybrat v části **Nástroje > Možnosti > .NET SDK**, viz [Build Tools ve Windows](installation.md#build-tools). Doplněk se touto volbou řídí v OpenDevelopu 6.0.1 nebo novějším.

## Hledání chyby {#find-the-fault}

Projděte tyto kontroly v tomto pořadí. Příkazy jsou pro PowerShell.

### 1. Existuje nějaká instalace? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Vypíše složky všech instalací. Pokud je seznam prázdný nebo `vswhere.exe` neexistuje, nebylo instalačním programem Visual Studia nainstalováno nic. Složka zkopírovaná z jiného počítače se nenajde.

### 2. Má nástroje sestavení C++? {#check-the-tools}

Na první řádek dejte složku ze seznamu:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Všechny tři musí alespoň u jedné instalace vypsat `True`. Pokud ne, přidejte v instalačním programu Visual Studia úlohu **Desktop development with C++**.

### 3. Má C++/CLI? {#check-cpp-cli}

Jen pro projekty sestavené s `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Pro jiné platformy napište místo `x64` hodnotu `x86` nebo `arm64`. Cesta obsahuje verzi nástrojů sestavení C++. Máte-li několik verzí, soubor je potřeba u té, která sestavuje váš projekt.

### 4. Sestaví se projekt mimo OpenDevelop? {#build-outside}

Sestavte stejný projekt stejným programem:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

Druhý řádek je pro projekt C#, který odkazuje na projekt C++.

- **Selže i tady:** chyba je v projektu nebo v nainstalovaných nástrojích. Zpráva je stejná jako v jakémkoli jiném nástroji, takže ji můžete vyhledat.
- **Tady funguje, ale v OpenDevelopu ne:** prosím [nahlaste to](https://github.com/lextudio/OpenDevelop/issues) spolu s textem z panelu **Výstup**.

### 5. Poté, co jste něco nainstalovali {#after-an-installation}

Zavřete řešení a otevřete ho znovu. Pokud OpenDevelop dříve žádné nástroje nenašel, hledá je znovu, takže ho restartovat nemusíte. Pokud už instalaci našel, používá ji dál: chcete-li použít novější Visual Studio, které jste nainstalovali později, restartujte OpenDevelop nebo ho [vyberte v možnostech](installation.md#build-tools).

## Zprávy {#messages}

### „C++ projects need the C++ build tools, which were not found“ {#build-tools-not-found}

Projekt nebyl načten. OpenDevelop nenašel instalaci, která by měla kompilátor C++, jeho soubory pravidel a `MSBuild.exe`.

1. Nainstalujte instalačním programem Visual Studia úlohu **Desktop development with C++**.
2. Otevřete řešení znovu.
3. Pokud se zpráva vrátí, proveďte [první](#check-the-installation) a [druhou kontrolu](#check-the-tools).

### „The project uses C++/CLI, whose support was not found“ {#cli-support-not-found}

Nástroje sestavení C++ jsou přítomny, ale pro platformu, kterou sestavujete, chybí část pro `/clr`.

1. V instalačním programu Visual Studia zvolte **Modify** a potom **Individual components**.
2. Vyhledejte `C++/CLI` a vyberte podporu pro verzi vašich nástrojů sestavení C++.
3. Sestavte znovu. Pokud se zpráva vrátí, proveďte [třetí kontrolu](#check-cpp-cli). Podívejte se na verzi v cestě.

### MSB4278 {#msb4278}

Říká, že importovaný soubor neexistuje a zdá se, že je součástí komponenty Visual Studia. Sada .NET SDK se pokusila přečíst projekt C++. Uvidíte ji, když použijete `dotnet build` na projekt C++ nebo na projekt, který na něj odkazuje. Použijte `MSBuild.exe` jako ve [čtvrté kontrole](#build-outside).

Pokud se objeví v samotném OpenDevelopu, zkontrolujte, že máte verzi 6.0.0 nebo novější.

### NETSDK1145 {#netsdk1145}

Říká, že chybí některý balíček (pack) sady .NET SDK. U projektu C++ bývá obvyklým důvodem platforma: bez ní se projekt C++ počítá jako projekt pro Win32 a sada .NET SDK pro něj takový balíček nemá. Uveďte platformu, například `-p:Platform=x64`.

OpenDevelop platformu uvádí sám. Pokud zprávu vidíte tam nebo zůstává i s platformou, hledejte druhý důvod: Microsoft uvádí, že u projektů C++/CLI často pochází ze sady .NET SDK novější než ta ve Visual Studiu. Jeho [stránka o NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) říká, co dělat.

## Co nefunguje {#limits}

- Projekty C++ fungují jen ve Windows.
- Obyčejný program C++ nelze ladit klávesou F5. Spusťte ho pomocí Ctrl+F5. Ladit můžete [knihovnu C++ programu v C#](debugging.md#native-code).
- Nové řešení C++ se může otevřít s kartou, která říká, že bylo vytvořeno v předchozí verzi. Není co upgradovat: kartu zavřete.
- C++/CLI je pro knihovny. .NET nepodporuje programy v C++/CLI.
- Editor C# doplňuje typy knihovny C++/CLI poté, co ji poprvé sestavíte.

Vývojáři vyzkoušeli ve Windows projekt C# pro .NET 11 s odkazem na projekt C++/CLI s Build Tools 2026 18.11 a .NET SDK 11.0.100 bez Visual Studia. Sestavil se, spustil a klávesou F5 se zastavil na zarážkách v kódu C# a editor C# doplňoval typy knihovny. Starší verze vyzkoušeny nebyly. Také sestavili konzolový program a statickou knihovnu v konfiguracích Debug a Release, program spustili a dvojím kliknutím otevřeli chyby kompilátoru v **Seznamu chyb**. S doplňkem z vydání `v6.0.0-rc12` sestavili konzolový program na počítači bez `clangd`: barvy a **Seznam chyb** fungovaly. Zbytek této stránky, včetně samotného `clangd`, vychází ze zdrojového kódu doplňku. Sám jsem ho nezkoušel.
