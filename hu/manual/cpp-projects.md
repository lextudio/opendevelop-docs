---
description: C++- és C++/CLI-projektek megnyitása és összeállítása az OpenDevelopban Windowson. Mit kell telepíteni, hogyan lehet ellenőrizni, és mit jelentenek a hibaüzenetek.
---

# C++-projektek

Windowson a **C++ Binding** kiegészítő nyit meg és állít össze C++-projekteket (`.vcxproj`). Ez a lap elmondja, mit kell ehhez telepíteni, hogyan találja meg az OpenDevelop, és hogyan kereshető meg a hiba, ha egy projekt nem töltődik be vagy nem állítható össze.

Szükséges hozzá OpenDevelop 6.0.0 vagy újabb és a [kiegészítő](extra-addins.md). C++-projektek macOS-en és Linuxon nem nyithatók meg.

## Amire szüksége van {#what-you-need}

| A megoldása ezt tartalmazza | Telepítse a Visual Studio Installerrel |
|---|---|
| Csak C#-, Visual Basic- vagy F#-projekteket | Semmit. A .NET SDK elég |
| C++-projektet | A **Desktop development with C++** számításifeladatot |
| C++/CLI-projektet (`/clr` kapcsolóval összeállítva) | Ugyanazt a számításifeladatot, valamint a **C++/CLI support** különálló összetevőt a C++ összeállítási eszközök az Ön által használt verziójához |

A Visual Studio és a kisebb **Build Tools for Visual Studio** is tartalmazza őket. Az OpenDevelop nem szállítja velük együtt. A Microsoft mindkettőt kínálja a [letöltési oldalán](https://visualstudio.microsoft.com/downloads/), mindegyiket saját [licencfeltételekkel](https://visualstudio.microsoft.com/license-terms/). Egyedül a Build Tools is elég, egy C++/CLI-kódtárat használó, .NET 11-hez készült C#-projekthez is. Ha később szeretne hozzáadni valamit, lásd: [A Visual Studio módosítása](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Ezután válassza a **Fájl > Új > Megoldás** parancsot, és keressen rá a `C++` szóra. A sablonok: **C++ Console Program**, **C++ Static Library** és **C++/CLI Class Library**. Az új projekt a forrásfájljával, a `main.cpp` vagy a `MyClass.cpp` fájllal nyílik meg.

A C- és C++-fájlok a kiegészítőtől kapják a színeiket. A gépelés közbeni kódkiegészítéshez és hibajelzéshez telepítse a **C++ Clang tools for Windows** különálló összetevőt is, vagy az LLVM-et: a kiegészítő ekkor azok `clangd` nyelvi kiszolgálóját használja. Utána indítsa újra az OpenDevelopot. `clangd` nélkül nincs kódkiegészítés, a hibák csak összeállítás után jelennek meg, és az OpenDevelop nem mondja meg, miért.

## Hogyan működik {#how-it-works}

A `.vcxproj` fájl olyan szabályfájlokat importál, amelyek csak a C++ összeállítási eszközökkel érkeznek. Nélkülük az OpenDevelop még beolvasni sem tudja a projektet. Ezért nem nyílik meg, noha nem indított összeállítást.

| Projekt | Mi állítja össze |
|---|---|
| C++-projekt | A C++ összeállítási eszközök `MSBuild.exe` programja |
| .NET-projekt, amely közvetlenül vagy másokon keresztül C++-projektre hivatkozik | Ugyanaz az `MSBuild.exe`, mert az összeállítás a C++-projektet is beolvassa |
| Minden más .NET-projekt, ugyanabban a megoldásban is | Az **Eszközök > Beállítások > .NET SDK** lapon kiválasztott .NET SDK, vagy a Visual Studio MSBuildje, ha [azt választotta](installation.md#build-tools) |

Tehát a C++-projektre hivatkozó C#-projekt nem feltétlenül a beállításokban megadott .NET SDK-val épül. Ugyanezért a `dotnet build` meghiúsul rajta.

Az OpenDevelop a `vswhere` programot, a Visual Studio Installer egyik programját kérdezi meg a számítógépén lévő telepítésekről. Alapértelmezés szerint a legújabbat veszi, amelyben minden szükséges megvan. A kiadás megelőzi az előzetes verziót. Kiválaszthat egyet vagy egy mappát is az **Eszközök > Beállítások > .NET SDK** lapon, lásd: [Build Tools Windowson](installation.md#build-tools). A kiegészítő az OpenDevelop 6.0.1-es vagy újabb verziójával követi ezt a választást.

## A hiba megkeresése {#find-the-fault}

Végezze el az alábbi ellenőrzéseket ebben a sorrendben. A parancsok PowerShellhez valók.

### 1. Van telepítés? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Ez az összes telepítés mappáját felsorolja. Ha a lista üres, vagy a `vswhere.exe` nem létezik, semmit sem telepítettek a Visual Studio Installerrel. A másik számítógépről átmásolt mappát nem találja meg.

### 2. Megvannak benne a C++ összeállítási eszközök? {#check-the-tools}

Írjon egy mappát a listából az első sorba:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Legalább egy telepítésnél mindhárom eredménynek `True` értékűnek kell lennie. Ha nem, adja hozzá a **Desktop development with C++** számításifeladatot a Visual Studio Installerben.

### 3. Van benne C++/CLI? {#check-cpp-cli}

Csak a `/clr` kapcsolóval összeállított projektekhez:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Más platformokhoz a `x64` helyett írjon `x86` vagy `arm64` értéket. Az elérési út tartalmazza a C++ összeállítási eszközök verzióját. Ha több verziója van, a fájlra annál van szükség, amelyik a projektjét összeállítja.

### 4. Összeáll a projekt az OpenDevelopon kívül? {#build-outside}

Állítsa össze ugyanazt a projektet ugyanazzal a programmal:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

A második sor a C++-projektre hivatkozó C#-projekthez való.

- **Itt is meghiúsul:** a hiba a projektben vagy a telepített eszközökben van. Az üzenet ugyanaz, mint bármely más eszközben, így rákereshet.
- **Itt működik, de az OpenDevelopban nem:** kérjük, [jelentse](https://github.com/lextudio/OpenDevelop/issues) a **Kimenet** panel szövegével együtt.

### 5. Miután telepített valamit {#after-an-installation}

Zárja be a megoldást, és nyissa meg újra. Ha az OpenDevelop korábban nem talált eszközöket, újra megkeresi őket, így nem kell újraindítania. Ha már talált telepítést, azt használja tovább: indítsa újra az OpenDevelopot a később telepített újabb Visual Studio használatához, vagy [válassza ki a beállításokban](installation.md#build-tools).

## Üzenetek {#messages}

### „C++ projects need the C++ build tools, which were not found” {#build-tools-not-found}

A projekt nem töltődött be. Az OpenDevelop nem talált olyan telepítést, amelyben megvan a C++-fordító, a szabályfájljai és az `MSBuild.exe`.

1. Telepítse a **Desktop development with C++** számításifeladatot a Visual Studio Installerrel.
2. Nyissa meg újra a megoldást.
3. Ha az üzenet újra megjelenik, végezze el az [első](#check-the-installation) és a [második ellenőrzést](#check-the-tools).

### „The project uses C++/CLI, whose support was not found” {#cli-support-not-found}

A C++ összeállítási eszközök megvannak, de a `/clr` része hiányzik az összeállítandó platformhoz.

1. A Visual Studio Installerben válassza a **Modify**, majd az **Individual components** lehetőséget.
2. Keressen rá a `C++/CLI` kifejezésre, és jelölje ki a C++ összeállítási eszközei verziójához tartozó támogatást.
3. Állítsa össze újra. Ha az üzenet újra megjelenik, végezze el a [harmadik ellenőrzést](#check-cpp-cli). Nézze meg a verziót az elérési útban.

### MSB4278 {#msb4278}

Ez azt jelzi, hogy egy importált fájl nem létezik, és egy Visual Studio-összetevő részének tűnik. A .NET SDK egy C++-projektet próbált beolvasni. Akkor látja, ha a `dotnet build` parancsot C++-projekten vagy ilyenre hivatkozó projekten használja. Használja az `MSBuild.exe` programot, mint a [negyedik ellenőrzésnél](#build-outside).

Ha magában az OpenDevelopban jelenik meg, ellenőrizze, hogy 6.0.0-s vagy újabb verziója van-e.

### NETSDK1145 {#netsdk1145}

Ez azt jelzi, hogy a .NET SDK egyik csomagja hiányzik. C++-projektnél a szokásos ok a platform: enélkül a C++-projekt Win32-projektnek számít, és a .NET SDK-nak nincs hozzá ilyen csomagja. Nevezze meg a platformot, például `-p:Platform=x64`.

Az OpenDevelop maga nevezi meg a platformot. Ha ott látja az üzenetet, vagy a platform megadása után is megmarad, keressen másik okot: a Microsoft szerint C++/CLI-projekteknél gyakran abból adódik, hogy a .NET SDK újabb, mint a Visual Studióban lévő. A [NETSDK1145-ről szóló lapja](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) elmondja, mit tegyen.

## Ami nem működik {#limits}

- A C++-projektek csak Windowson működnek.
- Sima C++-programban nem végezhet hibakeresést F5-tel. Futtassa Ctrl+F5-tel. Egy [C#-program C++-kódtárában](debugging.md#native-code) végezhet hibakeresést.
- Az új C++-megoldás olyan füllel nyílhat meg, amely szerint egy korábbi verzióval hozták létre. Nincs mit frissíteni: zárja be a fület.
- A C++/CLI kódtárakhoz való. A .NET nem támogatja a C++/CLI-programokat.
- A C#-szerkesztő egy C++/CLI-kódtár típusait az első összeállítása után egészíti ki.

A fejlesztők Windowson, Build Tools 2026 18.11-gyel és .NET SDK 11.0.100-zal, Visual Studio nélkül kipróbáltak egy .NET 11-hez készült C#-projektet, amely egy C++/CLI-projektre hivatkozik. Összeállt, futott, F5-tel megállt a C#-kód töréspontjainál, és a C#-szerkesztő kiegészítette a kódtár típusait. Régebbi verziókat nem próbáltak ki. Összeállítottak egy konzolprogramot és egy statikus kódtárat is Debug és Release konfigurációban, futtatták a programot, és duplán kattintottak a fordítási hibákra a **Hibalistában**. A `v6.0.0-rc12` kiadás kiegészítőjével `clangd` nélküli számítógépen állították össze a konzolprogramot: a színek és a **Hibalista** működtek. A lap többi része, magát a `clangd`-t is beleértve, a kiegészítő forráskódjából származik. Magam nem próbáltam ki.
