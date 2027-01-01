---
description: Öppna och bygg C++- och C++/CLI-projekt i OpenDevelop på Windows. Vad som måste vara installerat, hur du kontrollerar det och vad felmeddelandena betyder.
---

# C++-projekt

I Windows öppnar och bygger tillägget **C++ Binding** C++-projekt (`.vcxproj`). Den här sidan anger vad som måste vara installerat för det, hur OpenDevelop hittar det och hur du hittar felet när ett projekt inte läses in eller byggs.

Du behöver OpenDevelop 6.0.0 eller senare och [tillägget](extra-addins.md). C++-projekt kan inte öppnas på macOS och Linux.

## Vad du behöver {#what-you-need}

| Din lösning innehåller | Installera med Visual Studio Installer |
|---|---|
| Endast C#-, Visual Basic- eller F#-projekt | Ingenting. .NET SDK räcker |
| Ett C++-projekt | Arbetsbelastningen **Desktop development with C++** |
| Ett C++/CLI-projekt (byggt med `/clr`) | Samma arbetsbelastning, och den enskilda komponenten **C++/CLI support** för din version av C++-byggverktygen |

Både Visual Studio och det mindre **Build Tools for Visual Studio** har dem. OpenDevelop har dem inte med sig. Microsoft erbjuder båda på sin [nedladdningssida](https://visualstudio.microsoft.com/downloads/), vart och ett med egna [licensvillkor](https://visualstudio.microsoft.com/license-terms/). Enbart Build Tools räcker, även för ett C#-projekt för .NET 11 som använder ett C++/CLI-bibliotek. För att lägga till något senare, se [Ändra Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Välj sedan **Arkiv > Nytt > Lösning** och sök efter `C++`. Mallarna är **C++ Console Program**, **C++ Static Library** och **C++/CLI Class Library**. Det nya projektet öppnas med sin källfil, `main.cpp` eller `MyClass.cpp`.

C- och C++-filer får sina färger från tillägget. För komplettering och problem medan du skriver installerar du även den enskilda komponenten **C++ Clang tools for Windows**, eller LLVM: tillägget använder då deras språkserver `clangd`. Starta om OpenDevelop efter det. Utan `clangd` finns ingen komplettering, fel visas först efter ett bygge, och OpenDevelop säger inte varför.

## Så fungerar det {#how-it-works}

En `.vcxproj`-fil importerar regelfiler som bara följer med C++-byggverktygen. Utan dem kan OpenDevelop inte ens läsa projektet. Därför öppnas det inte, trots att du inte har startat något bygge.

| Projekt | Vad som bygger det |
|---|---|
| Ett C++-projekt | `MSBuild.exe` från C++-byggverktygen |
| Ett .NET-projekt som refererar till ett C++-projekt, direkt eller via andra | Samma `MSBuild.exe`, eftersom bygget även läser C++-projektet |
| Alla andra .NET-projekt, även i samma lösning | Det .NET SDK som du har valt under **Verktyg > Inställningar > .NET SDK**, eller MSBuild från Visual Studio om du har [valt det](installation.md#build-tools) |

Ett C#-projekt som refererar till ett C++-projekt byggs alltså inte nödvändigtvis med .NET SDK från inställningarna. Av samma skäl misslyckas `dotnet build` för det.

OpenDevelop frågar `vswhere`, ett program i Visual Studio Installer, om installationerna på din dator. Som standard tar det den nyaste som har allt som behövs. En utgåva går före en förhandsversion. Du kan även välja en, eller en mapp, under **Verktyg > Inställningar > .NET SDK**, se [Build Tools på Windows](installation.md#build-tools). Tillägget följer detta val med OpenDevelop 6.0.1 eller senare.

## Hitta felet {#find-the-fault}

Gå igenom dessa kontroller i den här ordningen. Kommandona är för PowerShell.

### 1. Finns det en installation? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Detta listar mapparna för alla installationer. Om listan är tom, eller `vswhere.exe` inte finns, har ingenting installerats med Visual Studio Installer. En mapp som har kopierats från en annan dator hittas inte.

### 2. Har den C++-byggverktygen? {#check-the-tools}

Sätt in en mapp från listan i den första raden:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Alla tre måste säga `True` för minst en installation. Om inte lägger du till arbetsbelastningen **Desktop development with C++** i Visual Studio Installer.

### 3. Har den C++/CLI? {#check-cpp-cli}

Endast för projekt som byggs med `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

För andra plattformar skriver du `x86` eller `arm64` i stället för `x64`. Sökvägen innehåller versionen av C++-byggverktygen. Om du har flera versioner behövs filen för den som bygger ditt projekt.

### 4. Går projektet att bygga utanför OpenDevelop? {#build-outside}

Bygg samma projekt med samma program:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

Den andra raden är för ett C#-projekt som refererar till C++-projektet.

- **Det misslyckas även här:** felet ligger i projektet eller i de installerade verktygen. Meddelandet är detsamma som i vilket annat verktyg som helst, så du kan söka efter det.
- **Det fungerar här, men inte i OpenDevelop:** [rapportera det](https://github.com/lextudio/OpenDevelop/issues), med texten i panelen **Utdata**.

### 5. Efter att du har installerat något {#after-an-installation}

Stäng lösningen och öppna den igen. Om OpenDevelop inte hade hittat några verktyg tidigare letar det efter dem igen, så du behöver inte starta om det. Om det redan hade hittat en installation fortsätter det att använda den: starta om OpenDevelop för att använda en nyare Visual Studio som du har installerat senare, eller [välj den i inställningarna](installation.md#build-tools).

## Meddelanden {#messages}

### ”C++ projects need the C++ build tools, which were not found” {#build-tools-not-found}

Projektet lästes inte in. OpenDevelop hittade ingen installation som har C++-kompilatorn, dess regelfiler och `MSBuild.exe`.

1. Installera arbetsbelastningen **Desktop development with C++** med Visual Studio Installer.
2. Öppna lösningen igen.
3. Om meddelandet kommer tillbaka gör du den [första](#check-the-installation) och [andra kontrollen](#check-the-tools).

### ”The project uses C++/CLI, whose support was not found” {#cli-support-not-found}

C++-byggverktygen finns, men delen för `/clr` saknas för den plattform som du bygger.

1. I Visual Studio Installer väljer du **Modify** och sedan **Individual components**.
2. Sök efter `C++/CLI` och markera stödet för versionen av dina C++-byggverktyg.
3. Bygg igen. Om meddelandet kommer tillbaka gör du den [tredje kontrollen](#check-cpp-cli). Titta på versionen i sökvägen.

### MSB4278 {#msb4278}

Detta säger att en importerad fil inte finns och verkar ingå i en Visual Studio-komponent. .NET SDK försökte läsa ett C++-projekt. Du ser det när du använder `dotnet build` för ett C++-projekt, eller för ett projekt som refererar till ett. Använd `MSBuild.exe` som i den [fjärde kontrollen](#build-outside).

Om det visas i OpenDevelop självt kontrollerar du att du har 6.0.0 eller senare.

### NETSDK1145 {#netsdk1145}

Detta säger att ett paket i .NET SDK saknas. Med ett C++-projekt är den vanliga orsaken plattformen: utan någon räknas C++-projektet som ett projekt för Win32, och .NET SDK har inget sådant paket för det. Ange plattformen, till exempel `-p:Platform=x64`.

OpenDevelop anger plattformen självt. Om du ser meddelandet där, eller om det kvarstår med en plattform, leta efter en andra orsak: Microsoft säger att det ofta kommer från ett .NET SDK som är nyare än det i Visual Studio, i C++/CLI-projekt. Deras [sida om NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) säger vad du ska göra.

## Vad som inte fungerar {#limits}

- C++-projekt fungerar endast i Windows.
- Du kan inte felsöka ett rent C++-program med F5. Kör det med Ctrl+F5. Du kan felsöka [C++-biblioteket i ett C#-program](debugging.md#native-code).
- En ny C++-lösning kan öppnas med en flik som säger att den skapades med en tidigare version. Det finns ingenting att uppgradera: stäng fliken.
- C++/CLI är till för bibliotek. .NET har inget stöd för C++/CLI-program.
- C#-redigeraren kompletterar typerna i ett C++/CLI-bibliotek efter att du har byggt det första gången.

Utvecklarna provade ett C#-projekt för .NET 11 med en referens till ett C++/CLI-projekt på Windows, med Build Tools 2026 18.11 och .NET SDK 11.0.100, utan Visual Studio. Det byggdes, kördes och stannade vid brytpunkter i C#-koden med F5, och C#-redigeraren kompletterade bibliotekets typer. Äldre versioner har inte provats. De byggde också ett konsolprogram och ett statiskt bibliotek i Debug och Release, körde programmet och dubbelklickade på kompilatorfel i **Fellistan**. Med tillägget från utgåva `v6.0.0-rc12` byggde de konsolprogrammet på en dator utan `clangd`: färger och **Fellistan** fungerade. Resten av den här sidan, inklusive `clangd` självt, kommer från tilläggets källkod. Jag har inte provat det själv.
