---
description: Åpne og bygge C++- og C++/CLI-prosjekter i OpenDevelop på Windows. Hva som må være installert, hvordan du kontrollerer det, og hva feilmeldingene betyr.
---

# C++-prosjekter

På Windows åpner og bygger tillegget **C++ Binding** C++-prosjekter (`.vcxproj`). Denne siden sier hva som må være installert for det, hvordan OpenDevelop finner det, og hvordan du finner feilen når et prosjekt ikke lastes inn eller bygges.

Du trenger OpenDevelop 6.0.0 eller nyere og [tillegget](extra-addins.md). C++-prosjekter kan ikke åpnes på macOS og Linux.

## Hva du trenger {#what-you-need}

| Løsningen din inneholder | Installer med Visual Studio Installer |
|---|---|
| Bare C#-, Visual Basic- eller F#-prosjekter | Ingenting. .NET SDK er nok |
| Et C++-prosjekt | Arbeidsbelastningen **Desktop development with C++** |
| Et C++/CLI-prosjekt (bygget med `/clr`) | Den samme arbeidsbelastningen, og den enkeltstående komponenten **C++/CLI support** for din versjon av C++-byggeverktøyene |

Både Visual Studio og det mindre **Build Tools for Visual Studio** har dem. OpenDevelop har dem ikke med. Microsoft tilbyr begge på [nedlastingssiden](https://visualstudio.microsoft.com/downloads/), hver med sine egne [lisensvilkår](https://visualstudio.microsoft.com/license-terms/). Build Tools alene er nok, også for et C#-prosjekt for .NET 11 som bruker et C++/CLI-bibliotek. For å legge til noe senere, se [Endre Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Velg deretter **Fil > Ny > Løsning** og søk etter `C++`. Malene er **C++ Console Program**, **C++ Static Library** og **C++/CLI Class Library**. Det nye prosjektet åpnes med kildefilen, `main.cpp` eller `MyClass.cpp`.

C- og C++-filer får farger fra tillegget. For fullføring og problemer mens du skriver installerer du også den enkeltstående komponenten **C++ Clang tools for Windows**, eller LLVM: Tillegget bruker da språkserveren `clangd` fra dem. Start OpenDevelop på nytt etterpå. Uten `clangd` er det ingen fullføring, feil vises først etter en bygging, og OpenDevelop sier ikke hvorfor.

## Slik virker det {#how-it-works}

En `.vcxproj`-fil importerer regelfiler som bare følger med C++-byggeverktøyene. Uten dem kan OpenDevelop ikke engang lese prosjektet. Derfor åpnes det ikke, selv om du ikke har startet noen bygging.

| Prosjekt | Hva som bygger det |
|---|---|
| Et C++-prosjekt | `MSBuild.exe` fra C++-byggeverktøyene |
| Et .NET-prosjekt som refererer til et C++-prosjekt, direkte eller gjennom andre | Den samme `MSBuild.exe`, fordi byggingen også leser C++-prosjektet |
| Alle andre .NET-prosjekter, også i samme løsning | .NET SDK-en du valgte i **Verktøy > Alternativer > .NET SDK**, eller MSBuild fra Visual Studio hvis du [valgte det](installation.md#build-tools) |

Et C#-prosjekt som refererer til et C++-prosjekt, bygges altså ikke nødvendigvis med .NET SDK-en fra alternativene. Av samme grunn mislykkes `dotnet build` for det.

OpenDevelop spør `vswhere`, et program i Visual Studio Installer, om installasjonene på datamaskinen din. Som standard tar det den nyeste som har alt det trenger. En endelig utgivelse kommer før en forhåndsversjon. Du kan også velge en, eller en mappe, i **Verktøy > Alternativer > .NET SDK**, se [Build Tools på Windows](installation.md#build-tools). Tillegget følger dette valget med OpenDevelop 6.0.1 eller nyere.

## Finne feilen {#find-the-fault}

Gå gjennom disse kontrollene i denne rekkefølgen. Kommandoene er for PowerShell.

### 1. Finnes det en installasjon? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Dette lister opp mappene til alle installasjoner. Hvis listen er tom, eller `vswhere.exe` ikke finnes, er ingenting installert med Visual Studio Installer. En mappe som er kopiert fra en annen datamaskin, blir ikke funnet.

### 2. Har den C++-byggeverktøyene? {#check-the-tools}

Sett en mappe fra listen inn i den første linjen:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Alle tre må si `True` for minst én installasjon. Hvis ikke, legger du til arbeidsbelastningen **Desktop development with C++** i Visual Studio Installer.

### 3. Har den C++/CLI? {#check-cpp-cli}

Bare for prosjekter som bygges med `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

For andre plattformer skriver du `x86` eller `arm64` i stedet for `x64`. Banen inneholder versjonen av C++-byggeverktøyene. Hvis du har flere versjoner, trengs filen for den som bygger prosjektet ditt.

### 4. Bygges prosjektet utenfor OpenDevelop? {#build-outside}

Bygg det samme prosjektet med det samme programmet:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

Den andre linjen er for et C#-prosjekt som refererer til C++-prosjektet.

- **Det mislykkes her også:** Feilen ligger i prosjektet eller i de installerte verktøyene. Meldingen er den samme som i andre verktøy, så du kan søke etter den.
- **Det virker her, men ikke i OpenDevelop:** [rapporter det](https://github.com/lextudio/OpenDevelop/issues), med teksten fra panelet **Utdata**.

### 5. Etter at du har installert noe {#after-an-installation}

Lukk løsningen og åpne den igjen. Hvis OpenDevelop ikke hadde funnet noen verktøy før, leter det etter dem på nytt, så du trenger ikke starte det på nytt. Hvis det allerede hadde funnet en installasjon, fortsetter det å bruke den: Start OpenDevelop på nytt for å bruke en nyere Visual Studio du installerte senere, eller [velg den i alternativene](installation.md#build-tools).

## Meldinger {#messages}

### «C++ projects need the C++ build tools, which were not found» {#build-tools-not-found}

Prosjektet ble ikke lastet inn. OpenDevelop fant ingen installasjon som har C++-kompilatoren, regelfilene og `MSBuild.exe`.

1. Installer arbeidsbelastningen **Desktop development with C++** med Visual Studio Installer.
2. Åpne løsningen på nytt.
3. Hvis meldingen kommer tilbake, gjør du den [første](#check-the-installation) og den [andre kontrollen](#check-the-tools).

### «The project uses C++/CLI, whose support was not found» {#cli-support-not-found}

C++-byggeverktøyene er der, men delen for `/clr` mangler for plattformen du bygger.

1. I Visual Studio Installer velger du **Modify** og deretter **Individual components**.
2. Søk etter `C++/CLI`, og velg støtten for versjonen av C++-byggeverktøyene dine.
3. Bygg på nytt. Hvis meldingen kommer tilbake, gjør du den [tredje kontrollen](#check-cpp-cli). Se på versjonen i banen.

### MSB4278 {#msb4278}

Dette sier at en importert fil ikke finnes og ser ut til å være en del av en Visual Studio-komponent. .NET SDK prøvde å lese et C++-prosjekt. Du ser det når du bruker `dotnet build` på et C++-prosjekt, eller på et prosjekt som refererer til et. Bruk `MSBuild.exe` som i den [fjerde kontrollen](#build-outside).

Hvis det vises i selve OpenDevelop, må du kontrollere at du har 6.0.0 eller nyere.

### NETSDK1145 {#netsdk1145}

Dette sier at en pakke i .NET SDK mangler. Med et C++-prosjekt er den vanlige årsaken plattformen: Uten en regnes C++-prosjektet som et prosjekt for Win32, og .NET SDK har ingen slik pakke for det. Oppgi plattformen, for eksempel `-p:Platform=x64`.

OpenDevelop oppgir plattformen selv. Hvis du ser meldingen der, eller den blir værende med en plattform, må du se etter en annen årsak: Microsoft sier at den ofte skyldes en .NET SDK som er nyere enn den i Visual Studio, i C++/CLI-prosjekter. [Siden om NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) sier hva du gjør.

## Hva som ikke virker {#limits}

- C++-prosjekter virker bare på Windows.
- Du kan ikke feilsøke et rent C++-program med F5. Kjør det med Ctrl+F5. Du kan feilsøke [C++-biblioteket til et C#-program](debugging.md#native-code).
- En ny C++-løsning kan åpnes med en fane som sier at den ble opprettet med en tidligere versjon. Det er ingenting å oppgradere: Lukk fanen.
- C++/CLI er for biblioteker. .NET har ingen støtte for C++/CLI-programmer.
- C#-redigeringsprogrammet fullfører typene i et C++/CLI-bibliotek etter at du har bygget det første gang.

Utviklerne prøvde et C#-prosjekt for .NET 11 med en referanse til et C++/CLI-prosjekt på Windows, med Build Tools 2026 18.11 og .NET SDK 11.0.100, uten Visual Studio. Det ble bygget, kjørte og stoppet ved stoppunkter i C#-koden med F5, og C#-redigeringsprogrammet fullførte typene i biblioteket. Eldre versjoner ble ikke prøvd. De bygget også et konsollprogram og et statisk bibliotek i Debug og Release, kjørte programmet og dobbeltklikket på kompilatorfeil i **Feilliste**. Med tillegget fra utgivelsen `v6.0.0-rc12` bygget de konsollprogrammet på en datamaskin uten `clangd`: Farger og **Feilliste** virket. Resten av denne siden, inkludert `clangd`, er fra kildekoden til tillegget. Jeg har ikke prøvd det selv.
