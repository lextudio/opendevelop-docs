---
description: Avaa ja koosta C++- ja C++/CLI-projekteja OpenDevelopissa Windowsissa. Mitä on asennettava, miten se tarkistetaan ja mitä virheilmoitukset tarkoittavat.
---

# C++-projektit

Windowsissa **C++ Binding** -apuohjelma avaa ja koostaa C++-projekteja (`.vcxproj`). Tämä sivu kertoo, mitä sitä varten on asennettava, miten OpenDevelop löytää sen ja miten vika löydetään, kun projekti ei lataudu tai koostu.

Tarvitset OpenDevelop 6.0.0:n tai uudemman ja [apuohjelman](extra-addins.md). C++-projekteja ei voi avata macOS:ssä eikä Linuxissa.

## Mitä tarvitset {#what-you-need}

| Ratkaisusi sisältää | Asenna Visual Studio Installerilla |
|---|---|
| Vain C#-, Visual Basic- tai F#-projekteja | Ei mitään. .NET SDK riittää |
| C++-projektin | Työkuorman **Desktop development with C++** |
| C++/CLI-projektin (koostettu valitsimella `/clr`) | Saman työkuorman ja yksittäisen osan **C++/CLI support** omalle C++-koontityökalujen versiollesi |

Sekä Visual Studiossa että pienemmässä **Build Tools for Visual Studio** -paketissa on ne. OpenDevelop ei tuo niitä mukanaan. Microsoft tarjoaa molemmat [lataussivullaan](https://visualstudio.microsoft.com/downloads/), kummallakin omat [käyttöoikeusehtonsa](https://visualstudio.microsoft.com/license-terms/). Pelkät Build Tools -työkalut riittävät myös .NET 11:n C#-projektille, joka käyttää C++/CLI-kirjastoa. Jos haluat lisätä jotakin myöhemmin, katso [Visual Studion muokkaaminen](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Valitse sitten **Tiedosto > Uusi > Ratkaisu** ja hae `C++`. Mallit ovat **C++ Console Program**, **C++ Static Library** ja **C++/CLI Class Library**. Uusi projekti avautuu lähdetiedostonsa kanssa, `main.cpp` tai `MyClass.cpp`.

C- ja C++-tiedostot saavat värinsä apuohjelmalta. Jos haluat täydennyksen ja ongelmat näkyviin kirjoittaessasi, asenna myös yksittäinen osa **C++ Clang tools for Windows** tai LLVM: silloin apuohjelma käyttää niiden kielipalvelinta `clangd`. Käynnistä OpenDevelop sen jälkeen uudelleen. Ilman `clangd`:tä täydennystä ei ole, virheet näkyvät vasta koonnin jälkeen, eikä OpenDevelop kerro syytä.

## Miten se toimii {#how-it-works}

`.vcxproj`-tiedosto tuo sääntötiedostoja, jotka tulevat vain C++-koontityökalujen mukana. Ilman niitä OpenDevelop ei voi edes lukea projektia. Siksi se ei avaudu, vaikka et ole käynnistänyt koontia.

| Projekti | Mikä koostaa sen |
|---|---|
| C++-projekti | C++-koontityökalujen `MSBuild.exe` |
| .NET-projekti, joka viittaa C++-projektiin suoraan tai muiden kautta | Sama `MSBuild.exe`, koska koonti lukee myös C++-projektin |
| Jokainen muu .NET-projekti, myös samassa ratkaisussa | .NET SDK, jonka valitsit kohdassa **Työkalut > Asetukset > .NET SDK**, tai Visual Studion MSBuild, jos [valitsit sen](installation.md#build-tools) |

C++-projektiin viittaavaa C#-projektia ei siis välttämättä koosteta asetuksissa valitulla .NET SDK:lla. Samasta syystä `dotnet build` epäonnistuu sille.

OpenDevelop kysyy tietokoneesi asennukset `vswhere`-ohjelmalta, joka kuuluu Visual Studio Installeriin. Oletuksena se ottaa uusimman, jossa on kaikki tarvittava. Julkaisu on etusijalla esiversioon nähden. Voit myös valita asennuksen tai kansion kohdassa **Työkalut > Asetukset > .NET SDK**; katso [Build Tools Windowsissa](installation.md#build-tools). Apuohjelma noudattaa tätä valintaa OpenDevelop 6.0.1:ssä tai uudemmassa.

## Etsi vika {#find-the-fault}

Tee nämä tarkistukset tässä järjestyksessä. Komennot ovat PowerShellille.

### 1. Onko asennusta? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Tämä luettelee kaikkien asennusten kansiot. Jos luettelo on tyhjä tai `vswhere.exe`:ä ei ole, Visual Studio Installerilla ei ole asennettu mitään. Toiselta tietokoneelta kopioitua kansiota ei löydetä.

### 2. Onko siinä C++-koontityökalut? {#check-the-tools}

Kirjoita ensimmäiselle riville jokin luettelon kansio:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Kaikkien kolmen on näytettävä `True` vähintään yhdessä asennuksessa. Jos näin ei ole, lisää Visual Studio Installerissa työkuorma **Desktop development with C++**.

### 3. Onko siinä C++/CLI? {#check-cpp-cli}

Vain projekteille, jotka koostetaan valitsimella `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Muille ympäristöille kirjoita `x64`:n tilalle `x86` tai `arm64`. Polussa on C++-koontityökalujen versio. Jos sinulla on useita versioita, tiedosto tarvitaan siihen, joka koostaa projektisi.

### 4. Koostuuko projekti OpenDevelopin ulkopuolella? {#build-outside}

Koosta sama projekti samalla ohjelmalla:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

Toinen rivi on C#-projektille, joka viittaa C++-projektiin.

- **Se epäonnistuu myös tässä:** vika on projektissa tai asennetuissa työkaluissa. Viesti on sama kuin missä tahansa muussa työkalussa, joten voit hakea sillä.
- **Se toimii tässä mutta ei OpenDevelopissa:** [ilmoita siitä](https://github.com/lextudio/OpenDevelop/issues) ja liitä mukaan **Tuloste**-paneelin teksti.

### 5. Kun olet asentanut jotakin {#after-an-installation}

Sulje ratkaisu ja avaa se uudelleen. Jos OpenDevelop ei ollut löytänyt työkaluja aiemmin, se etsii niitä uudelleen, joten sitä ei tarvitse käynnistää uudelleen. Jos se oli jo löytänyt asennuksen, se käyttää edelleen sitä: käynnistä OpenDevelop uudelleen, jos haluat käyttää myöhemmin asentamaasi uudempaa Visual Studiota, tai [valitse se asetuksista](installation.md#build-tools).

## Ilmoitukset {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

Projektia ei ladattu. OpenDevelop ei löytänyt asennusta, jossa olisivat C++-kääntäjä, sen sääntötiedostot ja `MSBuild.exe`.

1. Asenna työkuorma **Desktop development with C++** Visual Studio Installerilla.
2. Avaa ratkaisu uudelleen.
3. Jos ilmoitus tulee takaisin, tee [ensimmäinen](#check-the-installation) ja [toinen tarkistus](#check-the-tools).

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

C++-koontityökalut ovat olemassa, mutta `/clr`-osa puuttuu koostamaltasi ympäristöltä.

1. Valitse Visual Studio Installerissa **Modify** ja sitten **Individual components**.
2. Hae `C++/CLI` ja valitse tuki C++-koontityökalujesi versiolle.
3. Koosta uudelleen. Jos ilmoitus tulee takaisin, tee [kolmas tarkistus](#check-cpp-cli). Katso polussa olevaa versiota.

### MSB4278 {#msb4278}

Tämä kertoo, että tuotua tiedostoa ei ole ja että se näyttää kuuluvan johonkin Visual Studion osaan. .NET SDK yritti lukea C++-projektia. Näet tämän, kun käytät `dotnet build` -komentoa C++-projektille tai siihen viittaavalle projektille. Käytä `MSBuild.exe`:ä kuten [neljännessä tarkistuksessa](#build-outside).

Jos se näkyy itse OpenDevelopissa, tarkista, että sinulla on 6.0.0 tai uudempi.

### NETSDK1145 {#netsdk1145}

Tämä kertoo, että jokin .NET SDK:n paketti puuttuu. C++-projektissa tavallinen syy on ympäristö: ilman sitä C++-projekti lasketaan Win32-projektiksi, eikä .NET SDK:ssa ole sille tällaista pakettia. Nimeä ympäristö, esimerkiksi `-p:Platform=x64`.

OpenDevelop nimeää ympäristön itse. Jos näet ilmoituksen siellä tai se pysyy ympäristöstä huolimatta, etsi toinen syy: Microsoftin mukaan se johtuu usein C++/CLI-projekteissa .NET SDK:sta, joka on uudempi kuin Visual Studiossa oleva. Sen [NETSDK1145-sivu](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) kertoo, mitä tehdä.

## Mikä ei toimi {#limits}

- C++-projektit toimivat vain Windowsissa.
- Pelkälle C++-ohjelmalle ei voi tehdä virheenkorjausta F5:llä. Suorita se Ctrl+F5:llä. [C#-ohjelman C++-kirjastolle](debugging.md#native-code) voi tehdä virheenkorjauksen.
- Uusi C++-ratkaisu voi avautua välilehden kanssa, jossa sanotaan, että se on luotu aiemmalla versiolla. Päivitettävää ei ole: sulje välilehti.
- C++/CLI on tarkoitettu kirjastoille. .NET ei tue C++/CLI-ohjelmia.
- C#-editori täydentää C++/CLI-kirjaston tyypit, kun olet koostanut sen ensimmäisen kerran.

Kehittäjät kokeilivat .NET 11:n C#-projektia, joka viittaa C++/CLI-projektiin, Windowsissa Build Tools 2026 18.11:lla ja .NET SDK 11.0.100:lla ilman Visual Studiota. Se koostui, käynnistyi ja pysähtyi F5:llä C#-koodin keskeytyskohtiin, ja C#-editori täydensi kirjaston tyypit. Vanhempia versioita ei kokeiltu. He myös koostivat konsoliohjelman ja staattisen kirjaston Debug- ja Release-muodossa, suorittivat ohjelman ja kaksoisnapsauttivat kääntäjän virheitä **Virheluettelossa**. Julkaisun `v6.0.0-rc12` apuohjelmalla he koostivat konsoliohjelman tietokoneella, jossa ei ollut `clangd`:tä: värit ja **Virheluettelo** toimivat. Tämän sivun muu sisältö, myös `clangd` itse, on peräisin apuohjelman lähdekoodista. En ole kokeillut sitä itse.
