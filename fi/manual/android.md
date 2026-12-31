# Android SDK ja emulaattorit

Kaksi OpenDevelopin ikkunaa käsittelee Android-työkaluja: **Android SDK Manager** asentaa ja poistaa Android SDK:n osia, ja **Laitehallinta** luettelee laitteet, joihin suunnittelijat voivat kohdistua, mukaan lukien Android-emulaattorit. Kumpikin käynnistää Android SDK:n komentorivityökaluja (`sdkmanager`, `avdmanager`) ja näyttää, mitä ne ilmoittavat.

Näitä ikkunoita kokeiltiin macOS:ssä (Apple-siru) kansioon `~/Library/Android/sdk` valmiiksi asennetulla Android SDK:lla sekä OpenDevelop 5.9.8:lla ja version 6.0.0 testiversiolla, kuten alla kerrotaan. Windowsia ja Linuxia ei kokeiltu.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen mobiilisovelluksesi](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Avaa ikkunat {#open-the-windows}

Molemmat ovat **Työkalut**-valikossa: **Android SDK Manager...** ja **Laitehallinta...**.

## Mitä Android SDK:ta käytetään {#which-android-sdk-is-used}

IDE:n koonnit ja virheenkorjaus käyttävät samaa SDK:ta. IDE ottaa ensimmäisen näistä:

1. `AndroidSdkDirectory`, jos projektisi asettaa sen.
2. Ympäristömuuttuja `AndroidSdkDirectory`, jonka kanssa IDE käynnistettiin.
3. Kansio, jonka valitsit Android SDK Managerissa.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Järjestelmäsi tavallinen kansio, esimerkiksi macOS:ssä `~/Library/Android/sdk`.

Kohtien 3–6 kansioista ohitetaan sellainen, josta puuttuu `platform-tools/adb` tai `platforms`, eikä siitä ilmoiteta mitenkään. Komentorivikoonti ei lue SDK Managerissa tehtyä valintaa.

macOS:ssä Apple-sirulla uusi Android-sovellus koostui IDE:ssä ilman SDK-asetusta, vaikka `dotnet build` komentorivillä epäonnistui samalla koneella virheeseen XA5207. En kokeillut yllä olevaa järjestystä enkä virheenkorjausta.

## Android SDK Manager {#android-sdk-manager}

![Android SDK Manager -ikkuna](../../manual/images/android-sdk-manager.png)

Ikkunan otsikko on **Android SDK:t ja työkalut**. Ylhäältä alas:

- **Android SDK Location** on ruutu, jossa on avattava luettelo ja **...**-painike kansion selaamiseen. Testi-SDK kansiossa `~/Library/Android/sdk` löytyi ilman asetuksia.
- Välilehdet **Alustat** ja **Työkalut**. Kumpikin on puu, jossa on sarakkeet Nimi, Versio, Koko ja Tila. Puun yläpuolella on vihje "Valitse tai poista valinta kohteista asentaaksesi tai poistaaksesi ne."
- Vasemmassa alakulmassa painike, jossa lukee esimerkiksi "2 päivitystä saatavilla", laskuri "Asennettavia: 0" ja **Ota muutokset käyttöön** -painike. **Ota muutokset käyttöön** on näyttökuvassa himmennetty, koska mitään ei ole valittu.

**Alustat**-välilehdellä on yksi solmu kutakin API-tasoa kohden, esimerkiksi "API Level 36" ja "Android 15.0 (API 35)", sekä solmu jokaista esiversiota varten. Täytetty neliö valintaruudussa tarkoittaa, että solmun alla olevista paketeista on asennettu osa mutta ei kaikkia.

Testikoneella työkalu luetteli 613 pakettia, joista 13 oli asennettuna: kolme alustaa, neljä Build-Tools-versiota, Platform-Tools, kaksi Command-line Tools -versiota, Emulator, yksi järjestelmävedos ja yksi NDK. Luettelon lukeminen kestää muutaman sekunnin.

### Asenna ja poista paketteja {#install-and-remove-packages}

Valitse paketti tai poista asennetun paketin valinta ja paina **Ota muutokset käyttöön**. Tila-sarakkeessa luki asennuksen aikana "Asennettavat" ja sen jälkeen "Asennetut". En nähnyt tekstiä poistamisen aikana.

Kokeilin tätä pienellä paketilla `sources;android-30` ("Sources for Android 30"). Siinä näkyi "Asennettavat" ja noin 20 sekunnin kuluttua "Asennetut", ja kansio `~/Library/Android/sdk/sources/android-30` oli olemassa. Poistin paketin samalla tavalla, ja kansio katosi. Tämä tehtiin version 6.0.0 testiversiolla. OpenDevelopin kehittäjät sanovat, että paketin asentaminen versiossa 5.9.8 saattoi epäonnistua virheeseen "Broken pipe"; en kokeillut tätä versiolla 5.9.8. Suurempia paketteja ja järjestelmävedoksia ei kokeiltu.

Ei kokeiltu: **Työkalut**-välilehteä, **...**-painiketta, toisen SDK-sijainnin valitsemista eikä päivitysten saatavuudesta kertovaa painiketta.

## Laitehallinta {#device-manager}

![Laitehallinta-ikkuna](../../manual/images/android-device-manager.png)

Ikkunan otsikko on **Hallitse laitteita**. Siinä on yksi luettelo kaikenlaisille laitteille:

- **Tämä tietokone**,
- **iOS-simulaattorit** suoritusympäristöineen ja tiloineen,
- **Android-emulaattorit** API-tasoineen ja tiloineen.

Luettelon yläpuolella oleva rivi kertoo, onko kukin lähde valmis, esimerkiksi "iOS simulators: ready   Android emulators: ready". Android-emulaattorien luettelo ilmestyy muutama sekunti ikkunan avaamisen jälkeen. Ikkuna lukee sen suorittamalla `avdmanager list avd`. Testikoneella se näytti ainoan olemassa olevan virtuaalilaitteen, `maui_preview_35`, jonka suoritusympäristö oli "Android API 35" ja tila Shutdown. Tarkistin, että `avdmanager` luettelee saman laitteen.

Oikealla olevat painikkeet ovat **Käynnistä**, **Pysäytä**, **Muokkaa...**, **Poista...** ja **Piilota valitsimista**, sitten **Uudet iOS-simulaattorit...** ja **Uusi Android-emulaattori...** sekä **Päivitä**. Viisi ensimmäistä kohdistuvat valittuun riviin, ja ne ovat himmennettyinä, kun mitään ei ole valittu. **Päivitä** lukee kaikki lähteet uudelleen; sitä kokeiltiin, ja luettelo pysyi samana.

En pystynyt testissä valitsemaan riviä hiirellä, joten painikkeita **Käynnistä**, **Pysäytä**, **Muokkaa...**, **Poista...** ja **Piilota valitsimista** ei kokeiltu.

### Uusi Android-emulaattori {#new-android-emulator}

![Luo Android-virtuaalilaite -ikkuna](../../manual/images/android-new-emulator.png)

**Uusi Android-emulaattori...** avaa ikkunan **Luo Android-virtuaalilaite**:

- Vasemmalla: **Nimi**, **Peruslaite**, **Suoritin**, **Käyttöjärjestelmä** sekä valintaruudut **Google APIs** ja **Google Play Store**.
- Keskellä: ominaisuustaulukko, jossa on kullekin arvo (Battery, kamerat, CPU-ytimet, GPS, GPU-emulointitila, LCD-tiheys, Memory (RAM), SD-kortin koko ja muita), kunkin rivin lopussa painike sen poistamiseen sekä **Lisää ominaisuus** ja **Lisää**-painike lisäominaisuuksia varten.
- Oikealla: **Tiedot**.
- **Peruuta** ja **Tallenna** alareunassa.

Testissä ruudut **Peruslaite** ja **Käyttöjärjestelmä** olivat tyhjiä, kun ikkuna avautui, ja **Suoritin**-kohdassa näkyi `x86_64`, vaikka Macissa on arm64-suoritin ja asennettu järjestelmävedos on arm64:lle. Ainoa asennettu vedos oli `arm64-v8a`; en tarkistanut, tarjoaako ikkuna sen. En täyttänyt lomaketta, painanut **Tallenna** enkä käynnistänyt emulaattoria.

## Mitä ei kokeiltu {#what-was-not-tried}

- Virtuaalilaitteen luomista, muokkaamista, käynnistämistä, pysäyttämistä ja poistamista.
- Laitehallintaa Windowsissa ja Linuxissa eikä Android SDK Manageria missään muussa järjestelmässä kuin macOS:ssä.
- Ohjelman suorittamista emulaattorissa tai puhelimessa.
