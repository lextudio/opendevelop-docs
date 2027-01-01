---
description: Lataa ja asenna OpenDevelop Windowsiin, macOS:ään tai Ubuntuun ja valitse sen tarvitsemat .NET-suoritusympäristö ja SDK.
---

# OpenDevelopin asentaminen

Jos haluat kokeilla OpenDevelopia asentamatta mitään, avaa [verkkoversio](web.md) Chromessa tai Edgessä. Se on esiversio eikä yhtä vakaa kuin asennettava versio.

## Mitä tarvitset {#what-you-need}

- Tietokone, jossa on Windows, macOS tai Ubuntu. Katso [Tuetut järjestelmät](#supported-systems). Versiot [Android-tableteille](../features/mobile-and-web.md#on-an-android-tablet) ja [iPadille](../features/mobile-and-web.md#on-the-ipad) ovat tulossa pian.
- [.NET 11 -suoritusympäristö](https://dotnet.microsoft.com/download/dotnet/11.0), jolla itse OpenDevelop toimii.
- .NET SDK, joka koostaa projektisi. SDK:n asennusohjelma sisältää vastaavan suoritusympäristön, joten .NET 11 SDK kattaa molemmat. Uusien projektien kohteena on .NET 10, jos myös sen suoritusympäristö on asennettu, ja muuten uusin versio, joka sinulla on.
- Jos sinulla on jo projekteja, niiden on oltava [SDK-tyylisiä](projects.md#sdk-style). Vanhempia projektitiedostoja ei tueta.

## Tuetut järjestelmät {#supported-systems}

| Järjestelmä | Suoritin | Tuki |
|---|---|---|
| Windows | x64, ARM64 | Virallinen |
| macOS | Apple-siru | Virallinen |
| Ubuntu 26.04 tai uudempi | x64, ARM64 | Virallinen |
| Muut Linux-jakelut | x64, ARM64 | Parhaan kyvyn mukaan |

**Virallinen** tarkoittaa, että koostamme ja testaamme OpenDevelopin tälle järjestelmälle ja korjaamme siinä esiintyviä vikoja.

**Parhaan kyvyn mukaan** tarkoittaa, että OpenDevelop voi toimia järjestelmässä, mutta emme testaa sitä. Jakelussa on oltava glibc 2.43 tai uudempi. Voit ilmoittaa viasta, mutta emme lupaa korjausta. Jos vika esiintyy myös Ubuntussa, kerro se ilmoituksessa.

Se, mitä tämä käyttöohje kertoo IDE:stä Linuxissa, koskee Ubuntua.

## Lataa ja käynnistä {#download-and-start}

Lataa järjestelmäsi tiedosto [julkaisusivulta](https://github.com/lextudio/OpenDevelop/releases) ja lue tunnetut ongelmat julkaisutiedoista.

**Windows.** Pura `OpenDevelop-win.7z`. Windows 11 avaa `.7z`-tiedostot itse; vanhemmat versiot tarvitsevat 7-Zipin. Suorita `OpenDevelop.exe` tai ARM64-koneessa `OpenDevelopARM64.exe`.

Julkaisuissa on myös `OpenDevelop-setup.exe` Windows 11:lle. Se lataa OpenDevelopin, kysyy kansiota ja asentaa ohjelman siihen. Se käyttää uusinta julkaisua. Käyttäjäprofiilissasi oleva kansio ei vaadi järjestelmänvalvojan oikeuksia. Asennusohjelma ei asenna .NETiä: se varoittaa, jos suoritusympäristö puuttuu. Jos IDE ei käynnisty, katso [OpenDevelopin käynnistäminen Windowsissa](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Avaa `OpenDevelop-macos.dmg` ja kopioi OpenDevelop Apit-kansioon. Ensimmäisellä kerralla macOS kysyy, avataanko internetistä ladattu ohjelma: valitse **Avaa**. Versiosta 6.0.0 alkaen OpenDevelop on allekirjoitettu, ja Apple on tarkistanut sen.

Jos macOS ei suostu avaamaan vanhempaa versiota, poista karanteenimerkintä ja käynnistä se uudelleen:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu ja muut Linux-jakelut.** Pura `OpenDevelop-linux-x64.tar.xz` tai `OpenDevelop-linux-arm64.tar.xz` ja suorita siinä oleva `OpenDevelop`-tiedosto. Jos se ei käynnisty, katso tarvittavat kirjastot sivulta [OpenDevelopin käynnistäminen Linuxissa](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md).

Versiosta 6.0.1 alkaen `OpenDevelop`-käynnistyskomentosarja löytää myös .NET SDK:n, joka ei ole `PATH`-polussa, esimerkiksi hakemistosta `~/.dotnet`. Jos se ei löydä .NET 11 -ajonaikaista ympäristöä, se kertoo, mitä pitää asentaa.

Valintaikkunat, joissa avataan tai tallennetaan tiedostoja ja kansioita, käyttävät ohjelmaa `zenity` tai `kdialog`. Jos kumpaakaan ei ole asennettu, valintaikkunaa ei tule näkyviin. Ubuntussa voit asentaa toisen niistä komennolla `sudo apt install zenity`.

## Valitse .NET SDK {#choose-the-net-sdk}

OpenDevelop kääntää ja testaa projektisi ja tekee niiden virheenkorjauksen SDK:lla, joka on valittu kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**. Oletus on koko järjestelmään asennettu SDK.

Sivu luettelee SDK:t, jotka OpenDevelop löytää, .NET SDK 11:een asti. Jos haluat käyttää muuta, kuten uudempaa SDK:ta tai kansioon purkamaasi SDK:ta, valitse **Lisää mukautettu polku...**.

### Koontityökalut Windowsissa {#build-tools}

Windowsissa samalla sivulla on ryhmä **Koontityökalut**. Se määrää, mikä ohjelma koostaa .NET-projektisi:

- **Koosta .NET-projektit .NET CLI:llä**, oletus.
- **Koosta .NET-projektit Visual Studion MSBuildilla**. Palautus, koonti, uudelleenkoonti, puhdistus ja julkaisu suoritetaan tällöin tällä ohjelmalla, yllä valitulla SDK:lla. Julkaisua ei ole kokeiltu tällä valinnalla.

Sen alla valitaan käytettävä Visual Studio tai Build Tools: **Automaattinen**, joka ottaa uusimman, jokin luettelosta tai valitsemasi kansio. [C++-projektit](cpp-projects.md) ja niihin viittaavat projektit tarvitsevat sen aina, valitsit yllä mitä tahansa. Jos valitsemaasi ei enää ole, saat ilmoituksen. OpenDevelop ei ota toista sen tilalle. Muutos on voimassa heti ilman uudelleenkäynnistystä.

Huomaa MSBuildin kanssa seuraavat:

- F#-projektit tarvitsevat F#-kääntäjän, jonka lisäät Visual Studio Installerilla. Ilman sitä käytä .NET CLI:tä.
- Jos Visual Studio on liian vanha valitulle SDK:lle, OpenDevelop ottaa samasta kansiosta uusimman vanhemman SDK:n, jota kyseinen Visual Studio voi käyttää ja joka on projekteillesi riittävän uusi. Jos sellaista ei ole tai `global.json` lukitsee SDK:n, siitä ilmoitetaan. Tätä tapausta ei ole kokeiltu.
- OpenAvalonia käyttävä projekti tarvitsee OpenDevelop 6.0.1:n mukana tulevan OpenAvalon-version tai uudemman. Vanhemmat versiot eivät koostu MSBuildilla.
- Projekti, jossa on toisen kielen resursseja, voi pysähtyä virheeseen `MSB3086`. Katso [Vianmääritys](troubleshooting.md#al-exe).

## Päivitykset {#updates}

**Ohje > Tarkista päivitykset** etsii uudempaa julkaisua. Päivitä lataamalla uusi versio ja korvaamalla vanha sillä. Asetuksesi säilyvät käyttäjätilisi kansiossa, eivät ohjelmakansiossa.

::: tip Jos sinulla on version 6.0.0 julkaisuehdokas
**Tarkista päivitykset** tarjoaa uusinta versiota RC9:ssä ja uudemmissa. RC8:ssa ja vanhemmissa se ilmoittaa, että sinulla on uusin versio: lataa uusin silloin itse [julkaisusivulta](https://github.com/lextudio/OpenDevelop/releases).
:::

Jos asensit OpenDevelopin Windowsiin ohjelmalla `OpenDevelop-setup.exe`, päivitä suorittamalla se uudelleen. Voit poistaa OpenDevelopin Windowsin kohdassa **Asetukset > Sovellukset**.

## IDE:n kieli {#language-of-the-ide}

Valitse valikoiden ja ikkunoiden kieli kohdassa **Työkalut > Asetukset > Yleiset > Käyttöliittymän kieli**. Englannin lisäksi kieliä on 21: espanja (Espanja ja Meksiko), hollanti, italia, japani, kiina (yksinkertaistettu ja perinteinen), korea, norja, portugali (Portugali ja Brasilia), puola, ranska, romania, ruotsi, saksa, suomi, tšekki, turkki, unkari ja venäjä.

OpenDevelop 6.0.2:sta alkaen voit käyttää myös kielipainiketta valikkorivin oikeassa reunassa, kohteen **Kirjaudu sisään** tai GitHub-tilisi vasemmalla puolella. Se luettelee kielet niiden omilla nimillä, nykyisen kielen kohdalla on valintamerkki, ja valinta tulee voimaan heti. Painike on tarkoitettu hiirelle. Näppäimistöllä käytä asetussivua.

Monet tekstit ovat tekoälyn kääntämiä, eikä kukaan äidinkielinen puhuja ole vielä lukenut niitä. Kerro virheistä [oman kielesi palautesivulla](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Seuraavaksi: [Ensimmäinen projektisi](first-project.md).
