---
description: C++- en C++/CLI-projecten openen en bouwen in OpenDevelop op Windows. Wat u moet installeren, hoe u dat controleert en wat de foutberichten betekenen.
---

# C++-projecten

Op Windows opent en bouwt de invoegtoepassing **C++ Binding** C++-projecten (`.vcxproj`). Deze pagina vertelt wat daarvoor moet zijn geïnstalleerd, hoe OpenDevelop dat vindt en hoe u de fout vindt wanneer een project niet wordt geladen of gebouwd.

U hebt OpenDevelop 6.0.0 of later en de [invoegtoepassing](extra-addins.md) nodig. C++-projecten kunnen niet worden geopend op macOS en Linux.

## Wat u nodig hebt {#what-you-need}

| Uw oplossing bevat | Installeer met de Visual Studio Installer |
|---|---|
| Alleen C#-, Visual Basic- of F#-projecten | Niets. De .NET SDK is genoeg |
| Een C++-project | De workload **Desktop development with C++** |
| Een C++/CLI-project (gebouwd met `/clr`) | Dezelfde workload, en het afzonderlijke onderdeel **C++/CLI support** voor uw versie van de C++-bouwhulpprogramma’s |

Zowel Visual Studio als de kleinere **Build Tools for Visual Studio** hebben ze. OpenDevelop levert ze niet mee. Microsoft biedt beide aan op de [downloadpagina](https://visualstudio.microsoft.com/downloads/), elk met eigen [licentievoorwaarden](https://visualstudio.microsoft.com/license-terms/). Alleen de Build Tools zijn voldoende, ook voor een C#-project voor .NET 11 dat een C++/CLI-bibliotheek gebruikt. Zie [Visual Studio wijzigen](https://learn.microsoft.com/visualstudio/install/modify-visual-studio) om later iets toe te voegen.

Kies daarna **Bestand > Nieuw > Oplossing** en zoek op `C++`. De sjablonen zijn **C++ Console Program**, **C++ Static Library** en **C++/CLI Class Library**. Het nieuwe project wordt geopend met het bronbestand, `main.cpp` of `MyClass.cpp`.

C- en C++-bestanden krijgen hun kleuren van de invoegtoepassing. Installeer ook het afzonderlijke onderdeel **C++ Clang tools for Windows**, of LLVM, voor voltooiing en problemen terwijl u typt: de invoegtoepassing gebruikt dan hun taalserver `clangd`. Start OpenDevelop daarna opnieuw. Zonder `clangd` is er geen voltooiing, verschijnen fouten pas na een build en zegt OpenDevelop niet waarom.

## Hoe het werkt {#how-it-works}

Een `.vcxproj`-bestand importeert regelbestanden die alleen bij de C++-bouwhulpprogramma’s zitten. Zonder die bestanden kan OpenDevelop het project niet eens lezen. Daarom wordt het niet geopend, hoewel u geen build hebt gestart.

| Project | Wat het bouwt |
|---|---|
| Een C++-project | `MSBuild.exe` van de C++-bouwhulpprogramma’s |
| Een .NET-project dat direct of via andere projecten naar een C++-project verwijst | Dezelfde `MSBuild.exe`, omdat de build ook het C++-project leest |
| Elk ander .NET-project, ook in dezelfde oplossing | De .NET SDK die u in **Extra > Opties > .NET SDK** hebt gekozen, of de MSBuild van Visual Studio als u [die hebt gekozen](installation.md#build-tools) |

Een C#-project dat naar een C++-project verwijst, wordt dus niet noodzakelijk met de .NET SDK uit de opties gebouwd. Om dezelfde reden mislukt `dotnet build` ervoor.

OpenDevelop vraagt `vswhere`, een programma van de Visual Studio Installer, om de installaties op uw computer. Standaard neemt het de nieuwste die alles heeft wat nodig is. Een release gaat vóór een preview. U kunt ook zelf een installatie of een map selecteren in **Extra > Opties > .NET SDK**, zie [Build Tools op Windows](installation.md#build-tools). De invoegtoepassing volgt deze keuze met OpenDevelop 6.0.1 of later.

## De fout zoeken {#find-the-fault}

Doorloop deze controles in deze volgorde. De opdrachten zijn voor PowerShell.

### 1. Is er een installatie? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Dit geeft de mappen van alle installaties. Als de lijst leeg is, of `vswhere.exe` niet bestaat, is er niets met de Visual Studio Installer geïnstalleerd. Een map die van een andere computer is gekopieerd, wordt niet gevonden.

### 2. Heeft deze de C++-bouwhulpprogramma’s? {#check-the-tools}

Zet een map uit de lijst in de eerste regel:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Alle drie moeten voor minstens één installatie `True` zeggen. Zo niet, voeg dan in de Visual Studio Installer de workload **Desktop development with C++** toe.

### 3. Heeft deze C++/CLI? {#check-cpp-cli}

Alleen voor projecten die met `/clr` worden gebouwd:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Schrijf voor andere platforms `x86` of `arm64` in plaats van `x64`. Het pad bevat de versie van de C++-bouwhulpprogramma’s. Als u meerdere versies hebt, is het bestand nodig voor de versie die uw project bouwt.

### 4. Wordt het project buiten OpenDevelop gebouwd? {#build-outside}

Bouw hetzelfde project met hetzelfde programma:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

De tweede regel is voor een C#-project dat naar het C++-project verwijst.

- **Het mislukt hier ook:** de fout zit in het project of in de geïnstalleerde hulpprogramma’s. Het bericht is hetzelfde als in elk ander hulpprogramma, dus u kunt erop zoeken.
- **Het werkt hier, maar niet in OpenDevelop:** [meld het](https://github.com/lextudio/OpenDevelop/issues), met de tekst van het venster **Uitvoer**.

### 5. Nadat u iets hebt geïnstalleerd {#after-an-installation}

Sluit de oplossing en open haar opnieuw. Als OpenDevelop eerder geen hulpprogramma’s had gevonden, zoekt het opnieuw, dus u hoeft het niet opnieuw te starten. Als het al een installatie had gevonden, blijft het die gebruiken: start OpenDevelop opnieuw om een nieuwere Visual Studio te gebruiken die u later hebt geïnstalleerd, of [selecteer deze in de opties](installation.md#build-tools).

## Berichten {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

Het project is niet geladen. OpenDevelop heeft geen installatie gevonden met de C++-compiler, de regelbestanden en `MSBuild.exe`.

1. Installeer de workload **Desktop development with C++** met de Visual Studio Installer.
2. Open de oplossing opnieuw.
3. Als het bericht terugkomt, voert u de [eerste](#check-the-installation) en de [tweede controle](#check-the-tools) uit.

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

De C++-bouwhulpprogramma’s zijn aanwezig, maar het onderdeel voor `/clr` ontbreekt voor het platform dat u bouwt.

1. Kies in de Visual Studio Installer **Modify** en daarna **Individual components**.
2. Zoek op `C++/CLI` en selecteer de ondersteuning voor de versie van uw C++-bouwhulpprogramma’s.
3. Bouw opnieuw. Als het bericht terugkomt, voert u de [derde controle](#check-cpp-cli) uit. Let op de versie in het pad.

### MSB4278 {#msb4278}

Dit zegt dat een geïmporteerd bestand niet bestaat en deel lijkt uit te maken van een Visual Studio-onderdeel. De .NET SDK heeft geprobeerd een C++-project te lezen. U ziet dit wanneer u `dotnet build` gebruikt voor een C++-project of voor een project dat ernaar verwijst. Gebruik `MSBuild.exe` zoals in de [vierde controle](#build-outside).

Als het in OpenDevelop zelf verschijnt, controleer dan of u 6.0.0 of later hebt.

### NETSDK1145 {#netsdk1145}

Dit zegt dat een pakket van de .NET SDK ontbreekt. Bij een C++-project is de gebruikelijke reden het platform: zonder platform geldt het C++-project als project voor Win32, en de .NET SDK heeft daarvoor geen zo’n pakket. Noem het platform, bijvoorbeeld `-p:Platform=x64`.

OpenDevelop noemt het platform zelf. Als u het bericht daar ziet, of als het met een platform blijft, zoek dan naar een tweede reden: Microsoft zegt dat het bij C++/CLI-projecten vaak komt van een .NET SDK die nieuwer is dan die in Visual Studio. De [pagina over NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) vertelt wat u kunt doen.

## Wat niet werkt {#limits}

- C++-projecten werken alleen op Windows.
- U kunt een gewoon C++-programma niet met F5 debuggen. Voer het uit met Ctrl+F5. U kunt wel de [C++-bibliotheek van een C#-programma](debugging.md#native-code) debuggen.
- Een nieuwe C++-oplossing kan worden geopend met een tabblad dat zegt dat ze met een eerdere versie is gemaakt. Er valt niets te upgraden: sluit het tabblad.
- C++/CLI is bedoeld voor bibliotheken. .NET ondersteunt geen C++/CLI-programma’s.
- De C#-editor voltooit de typen van een C++/CLI-bibliotheek nadat u deze voor het eerst hebt gebouwd.

De ontwikkelaars hebben op Windows een C#-project voor .NET 11 met een verwijzing naar een C++/CLI-project uitgeprobeerd, met Build Tools 2026 18.11 en .NET SDK 11.0.100, zonder Visual Studio. Het werd gebouwd, uitgevoerd en stopte met F5 op onderbrekingspunten in de C#-code, en de C#-editor voltooide de typen van de bibliotheek. Oudere versies zijn niet uitgeprobeerd. Ze hebben ook een consoleprogramma en een statische bibliotheek in Debug en Release gebouwd, het programma uitgevoerd en in de **Foutenlijst** op compilerfouten gedubbelklikt. Met de invoegtoepassing van release `v6.0.0-rc12` hebben ze het consoleprogramma gebouwd op een computer zonder `clangd`: kleuren en de **Foutenlijst** werkten. De rest van deze pagina, `clangd` zelf inbegrepen, komt uit de broncode van de invoegtoepassing. Ik heb het niet zelf uitgeprobeerd.
