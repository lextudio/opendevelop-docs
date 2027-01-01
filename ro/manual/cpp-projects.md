---
description: Deschideți și compilați proiecte C++ și C++/CLI în OpenDevelop pe Windows. Ce trebuie instalat, cum se verifică și ce înseamnă mesajele de eroare.
---

# Proiecte C++

Pe Windows, suplimentul **C++ Binding** deschide și compilează proiecte C++ (`.vcxproj`). Această pagină spune ce trebuie instalat pentru aceasta, cum îl găsește OpenDevelop și cum găsiți defectul când un proiect nu se încarcă sau nu se compilează.

Aveți nevoie de OpenDevelop 6.0.0 sau mai nou și de [supliment](extra-addins.md). Proiectele C++ nu pot fi deschise pe macOS și Linux.

## Ce vă trebuie {#what-you-need}

| Soluția dumneavoastră conține | Instalați cu Visual Studio Installer |
|---|---|
| Numai proiecte C#, Visual Basic sau F# | Nimic. SDK-ul .NET este suficient |
| Un proiect C++ | Workload-ul **Desktop development with C++** |
| Un proiect C++/CLI (compilat cu `/clr`) | Același workload și componenta individuală **C++/CLI support** pentru versiunea dumneavoastră a instrumentelor de compilare C++ |

Atât Visual Studio, cât și mai micul **Build Tools for Visual Studio** le au. OpenDevelop nu le aduce cu el. Microsoft le oferă pe ambele pe [pagina de descărcare](https://visualstudio.microsoft.com/downloads/), fiecare cu propriii [termeni de licență](https://visualstudio.microsoft.com/license-terms/). Build Tools singure sunt suficiente, și pentru un proiect C# pentru .NET 11 care folosește o bibliotecă C++/CLI. Pentru a adăuga ceva mai târziu, consultați [Modificarea Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Apoi alegeți **Fișier > Nou > Soluție** și căutați `C++`. Șabloanele sunt **C++ Console Program**, **C++ Static Library** și **C++/CLI Class Library**. Noul proiect se deschide cu fișierul sursă, `main.cpp` sau `MyClass.cpp`.

Fișierele C și C++ își primesc culorile de la supliment. Pentru completare și probleme în timp ce tastați, instalați și componenta individuală **C++ Clang tools for Windows** sau LLVM: suplimentul folosește atunci serverul lor de limbaj `clangd`. Reporniți OpenDevelop după aceea. Fără `clangd` nu există completare, erorile apar numai după o compilare, iar OpenDevelop nu spune de ce.

## Cum funcționează {#how-it-works}

Un fișier `.vcxproj` importă fișiere de reguli care vin numai cu instrumentele de compilare C++. Fără ele, OpenDevelop nici nu poate citi proiectul. De aceea nu se deschide, deși nu ați pornit nicio compilare.

| Proiect | Ce îl compilează |
|---|---|
| Un proiect C++ | `MSBuild.exe` al instrumentelor de compilare C++ |
| Un proiect .NET care face referire la un proiect C++, direct sau prin altele | Același `MSBuild.exe`, deoarece compilarea citește și proiectul C++ |
| Orice alt proiect .NET, chiar și din aceeași soluție | SDK-ul .NET ales în **Instrumente > Opțiuni > .NET SDK** sau MSBuild din Visual Studio, dacă [ați ales-o](installation.md#build-tools) |

Așadar, un proiect C# care face referire la un proiect C++ nu este neapărat compilat cu SDK-ul .NET din opțiuni. Din același motiv, `dotnet build` eșuează pentru el.

OpenDevelop întreabă `vswhere`, un program al Visual Studio Installer, despre instalările de pe calculator. Implicit, o ia pe cea mai nouă care are tot ce trebuie. O versiune de lansare are prioritate față de o versiune preliminară. Puteți și selecta una, sau un folder, în **Instrumente > Opțiuni > .NET SDK**, consultați [Instrumente de compilare în Windows](installation.md#build-tools). Suplimentul respectă această alegere cu OpenDevelop 6.0.1 sau mai nou.

## Găsiți defectul {#find-the-fault}

Faceți aceste verificări în această ordine. Comenzile sunt pentru PowerShell.

### 1. Există o instalare? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Aceasta listează folderele tuturor instalărilor. Dacă lista este goală sau `vswhere.exe` nu există, nu s-a instalat nimic cu Visual Studio Installer. Un folder copiat de pe alt calculator nu este găsit.

### 2. Are instrumentele de compilare C++? {#check-the-tools}

Puneți un folder din listă în prima linie:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Toate trei trebuie să spună `True` pentru cel puțin o instalare. Dacă nu, adăugați workload-ul **Desktop development with C++** în Visual Studio Installer.

### 3. Are C++/CLI? {#check-cpp-cli}

Numai pentru proiectele compilate cu `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Pentru alte platforme, scrieți `x86` sau `arm64` în loc de `x64`. Calea conține versiunea instrumentelor de compilare C++. Dacă aveți mai multe versiuni, fișierul este necesar pentru cea care compilează proiectul dumneavoastră.

### 4. Se compilează proiectul în afara OpenDevelop? {#build-outside}

Compilați același proiect cu același program:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

A doua linie este pentru un proiect C# care face referire la proiectul C++.

- **Eșuează și aici:** defectul este în proiect sau în instrumentele instalate. Mesajul este același ca în orice alt instrument, așa că îl puteți căuta.
- **Funcționează aici, dar nu în OpenDevelop:** vă rugăm să [îl raportați](https://github.com/lextudio/OpenDevelop/issues), cu textul din panoul **Ieșire**.

### 5. După ce ați instalat ceva {#after-an-installation}

Închideți soluția și deschideți-o din nou. Dacă OpenDevelop nu găsise niciun instrument, le caută din nou, așa că nu trebuie să îl reporniți. Dacă găsise deja o instalare, continuă să o folosească: reporniți OpenDevelop pentru a folosi un Visual Studio mai nou instalat ulterior sau [selectați-l în opțiuni](installation.md#build-tools).

## Mesaje {#messages}

### „C++ projects need the C++ build tools, which were not found” {#build-tools-not-found}

Proiectul nu a fost încărcat. OpenDevelop nu a găsit nicio instalare care să aibă compilatorul C++, fișierele lui de reguli și `MSBuild.exe`.

1. Instalați workload-ul **Desktop development with C++** cu Visual Studio Installer.
2. Deschideți din nou soluția.
3. Dacă mesajul reapare, faceți [prima](#check-the-installation) și [a doua verificare](#check-the-tools).

### „The project uses C++/CLI, whose support was not found” {#cli-support-not-found}

Instrumentele de compilare C++ există, dar partea pentru `/clr` lipsește pentru platforma pe care o compilați.

1. În Visual Studio Installer, alegeți **Modify**, apoi **Individual components**.
2. Căutați `C++/CLI` și selectați suportul pentru versiunea instrumentelor dumneavoastră de compilare C++.
3. Compilați din nou. Dacă mesajul reapare, faceți [a treia verificare](#check-cpp-cli). Uitați-vă la versiunea din cale.

### MSB4278 {#msb4278}

Aceasta spune că un fișier importat nu există și pare să facă parte dintr-o componentă Visual Studio. SDK-ul .NET a încercat să citească un proiect C++. O vedeți când folosiți `dotnet build` pentru un proiect C++ sau pentru un proiect care face referire la unul. Folosiți `MSBuild.exe`, ca la [a patra verificare](#build-outside).

Dacă apare chiar în OpenDevelop, verificați că aveți 6.0.0 sau mai nou.

### NETSDK1145 {#netsdk1145}

Aceasta spune că lipsește un pachet al SDK-ului .NET. Cu un proiect C++, motivul obișnuit este platforma: fără una, proiectul C++ este considerat un proiect pentru Win32, iar SDK-ul .NET nu are un astfel de pachet pentru el. Numiți platforma, de exemplu `-p:Platform=x64`.

OpenDevelop numește el însuși platforma. Dacă vedeți mesajul acolo sau dacă rămâne și cu o platformă, căutați un al doilea motiv: Microsoft spune că provine adesea de la un SDK .NET mai nou decât cel din Visual Studio, în proiectele C++/CLI. [Pagina despre NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) spune ce trebuie făcut.

## Ce nu funcționează {#limits}

- Proiectele C++ funcționează numai pe Windows.
- Nu puteți depana un program C++ simplu cu F5. Rulați-l cu Ctrl+F5. Puteți depana [biblioteca C++ a unui program C#](debugging.md#native-code).
- O soluție C++ nouă se poate deschide cu o filă care spune că a fost creată cu o versiune anterioară. Nu este nimic de actualizat: închideți fila.
- C++/CLI este pentru biblioteci. .NET nu are suport pentru programe C++/CLI.
- Editorul C# completează tipurile unei biblioteci C++/CLI după ce ați compilat-o prima dată.

Dezvoltatorii au încercat un proiect C# pentru .NET 11 cu o referință la un proiect C++/CLI pe Windows, cu Build Tools 2026 18.11 și SDK .NET 11.0.100, fără Visual Studio. S-a compilat, a rulat și s-a oprit la punctele de întrerupere din codul C# cu F5, iar editorul C# a completat tipurile bibliotecii. Versiunile mai vechi nu au fost încercate. Au compilat și un program de consolă și o bibliotecă statică în Debug și Release, au rulat programul și au făcut dublu clic pe erorile compilatorului în **Lista erorilor**. Cu suplimentul din lansarea `v6.0.0-rc12`, au compilat programul de consolă pe un calculator fără `clangd`: culorile și **Lista erorilor** au funcționat. Restul acestei pagini, inclusiv `clangd` însuși, provine din sursa suplimentului. Nu l-am încercat eu însumi.
