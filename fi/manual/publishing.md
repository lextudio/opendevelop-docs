# Julkaise ohjelma

Kun ohjelmasi on valmis muille, OpenDevelop voi tehdä sen, mitä he asentavat: levykuvan macOS:lle, paketin Windowsille tai Linuxille, Android-sovelluksen tai kansion verkkopalvelimelle.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Julkaise OpenAvalon-sovellus](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Mitä voit tehdä {#formats}

| Tulos | Kenelle | Missä tehdään |
|---|---|---|
| Levykuva (`.dmg`) tai sovellus (`.app`, myös `.zip`-muodossa) | macOS | macOS |
| Paketti (`.msix`) | Windows ja Microsoft Store | Windows |
| Paketti (`.deb`) | Debian ja Ubuntu | Linux tai macOS |
| Nippu (`.aab`) tai suoraan asennettava tiedosto (`.apk`) | Android ja Google Play | Mikä tahansa järjestelmä |
| Kansio verkkopalvelimelle | Selaimet | Mikä tahansa järjestelmä |

Komento on tarjolla OpenAvalonia käyttäville ohjelmille, Uno Platformin työpöytäohjelmille sekä Android- ja selainprojekteille. Windowsin ja Linuxin paketit tarvitsevat `OpenAvalon.Sdk` 12.0.0-preview.236:n tai uudemman.

Muut ikkunalliset ohjelmat saavat vain macOS:n muodot, ja vain jos ne kohdistuvat tavalliseen kehykseen, kuten `net10.0`. Microsoftin WPF:n tai Windows Formsin projektilla, jonka kohde on esimerkiksi `net10.0-windows`, ei ole komentoa: käytä `dotnet publish` -komentoa [Terminaalissa](terminal.md). ASP.NET Core -projektilla on [**Julkaise kansioon...**](web-projects.md#publish).

## Julkaise {#publish}

1. Napsauta **Projektit**-paneelissa projektia hiiren kakkospainikkeella ja valitse **Julkaise…**.
2. **Mitä luodaan:** valitse tulos. Se, mitä tietokoneellasi ei voi tehdä, näkyy harmaana perusteluineen.
3. **Tietoja sovelluksesta:** anna nimi, sovellustunnus, kuten `com.example.notes`, ja versio. `.deb`-paketille anna myös **Ylläpitäjä** muodossa `Name <name@example.com>`. Jokainen paketin saava voi lukea sen. Nämä arvot tallennetaan projektitiedostoon.
4. **Asetukset:** valitse suoritin ja [allekirjoitus](#signing). Nämä valinnat ovat sinun eivätkä muuta projektia.
5. Valitse **Tuloksen kansio** ja käynnistä. Kansiossa oleva vanhempi tulos säilytetään.
6. Viimeinen sivu luettelee vaiheet, kukin rastilla ja kestollaan. Kun se on valmis, **Näytä kansiossa** avaa kansion.

Jos se epäonnistuu, **Tuloste**-paneeli näyttää syyn.

Viimeinen sivu näyttää myös komennon: se on yksi `dotnet publish` ominaisuuksineen. Kopioi se tehdäksesi saman komentosarjassa tai CI:ssä. Salasanat eivät ole siinä.

macOS:ssä **Mukauta…** luo projektiin tiedostoja, kuten `Platforms/macOS/Info.plist`, joihin voit lisätä tietoja. Niitä käytetään siitä lähtien.

## Tarvitsetko allekirjoituksen? {#signing}

Allekirjoitus kertoo järjestelmälle, kuka ohjelman teki. Ensimmäiseen kokeiluun pärjäät ilman omaa:

| Kohde | Ilman omaa allekirjoitusta | Sen kanssa |
|---|---|---|
| macOS | macOS estää ladatun tiedoston aluksi. Käyttäjät sallivat sen kohdassa **System Settings > Privacy & Security** | Se avautuu normaalisti, kun Apple on tarkistanut sen |
| Windows | Microsoft Store ottaa paketin ja allekirjoittaa sen itse. Storen ulkopuolella Windows ei asenna sitä | Windows asentaa sen, kun varmenteeseen luotetaan |
| Linux | `.deb`-pakettia ei allekirjoiteta | |
| Android | Testiavain, vain kokeiluihin | Google Play ottaa sen vastaan |

Avaimet ja varmenteet kuuluvat sinulle eivätkä projektille. Ne ovat kohdassa **Työkalut > Asetukset > Työkalut**, kullekin lajille omalla sivullaan. Salasanat säilytetään järjestelmäsi salaisuuksien säilössä. Linux-tietokone, jossa sellaista ei ole, kysyy salasanaa joka kerta.

### macOS {#macos}

Tarvitset maksullisen Apple Developer Program -jäsenyyden ja App Store Connectin avaimen. Valitse **Allekirjoitus**-kohdan vierestä **Lisää tiimi** ja seuraa vaiheita. Avain tarvitsee käyttöoikeuden **Admin**, ja Apple tarjoaa sen tiedoston vain kerran, joten säilytä se turvallisessa paikassa. OpenDevelop säilyttää sen Macin avainnipussa. Tämä ei ole sama kuin Xcodella kirjautuminen, jota [iOS-sovellukset](ios-apps.md#sign-the-app) käyttävät.

Jos Macissasi ei vielä ole **Developer ID Application** -varmennetta, OpenDevelop opastaa sen pyytämisessä. Sitten se allekirjoittaa ohjelman, lähettää sen Applelle tarkistettavaksi ja liittää vastauksen tulokseen.

Viimeisen sivun vaiheet ovat allekirjoittaminen, levykuvan luominen, sen lähettäminen Applelle, Applen tarkistuksen odottaminen ja vastauksen liittäminen. Allekirjoittaessaan se laskee tiedostot, esimerkiksi "60 / 87". Applen tarkistus kestää yleensä muutaman minuutin, joskus pidempään.

- Jos macOS kysyy avainnippusi salasanaa, valitse **Always Allow**. Muuten se kysyy uudelleen jokaisen tiedoston kohdalla.
- macOS ei voi allekirjoittaa sovellusta, jossa ohjelman vieressä kansiossa `Contents/MacOS` on kansio, jonka nimessä on piste. OpenDevelop kertoo tämän alussa. Tällaiset kansiot kuuluvat kansioon `Contents/Resources`.

Jo koostetulle sovellukselle käytä **Työkalut > Allekirjoita Mac-sovellus…**. Se käsittelee kopiota eikä muuta itse sovellusta.

### Windows {#windows}

**Windows-allekirjoitus** luettelee koodin allekirjoitusvarmenteesi. Jos avain on allekirjoitustunnisteella (token), tunnisteen ikkuna voi kysyä sen PIN-koodia.

**Luo testivarmenne…** tekee vuoden voimassa olevan varmenteen. OpenDevelop säilyttää sen tiedostossa, ei Windowsin varmennesäilössä. Windows asentaa sillä allekirjoitetun paketin vain tietokoneille, joissa varmenteeseen luotetaan: valitse **Tallenna varmenne…**, vie tiedosto sinne ja merkitse se itse luotetuksi. OpenDevelop ei tee sitä.

Microsoft Storea varten valitse **Ei allekirjoitettu, Microsoft Storea varten** ja anna **Julkaisija**, jonka Partner Center näyttää.

### Android {#android}

**Android-allekirjoitus** sisältää avaimesi. **Lisää Android-avain…** tekee uuden tai ottaa sellaisen tiedostosta.

::: warning Säilytä kopio avaimesta
Sovelluksen jokainen päivitys tarvitsee saman avaimen kuin ennen. Jos kadotat avaimen tai sen salasanan, et ehkä voi päivittää sovellusta. Käytä komentoa **Tallenna kopio…**.
:::

Avaimen poistaminen luettelosta ei poista sen tiedostoa.

## Mitä kokeiltiin {#what-was-tried}

Kehittäjät kokeilivat näitä ennen version 6.0.0 julkaisua:

| Tulos | Mitä kokeiltiin |
|---|---|
| `.msix` | Tehtiin ohjatulla toiminnolla Windows x64:llä, ei allekirjoitettu. Sen ohjelma käynnistyy; pakettia ei asennettu |
| `.deb` | Tehtiin ohjatulla toiminnolla ARM64:n Ubuntu 26.04:ssä, ja sisältö tarkistettiin. Ohjelma käynnistyy. Asentamista komennolla `apt` ei kokeiltu |
| `.app` ja `.zip` | Tehtiin macOS:ssä samalla komennolla ilman varmennetta. Ohjelmaa ei käynnistetty |
| `.apk` | Allekirjoitettiin OpenDevelopin tekemällä avaimella ja tarkistettiin Googlen `apksigner`-työkalulla. Ei asennettu |
| `.dmg`, `.aab`, kansio verkkopalvelimelle | Ei kokeiltu |
| Android- ja Windows-avainten sivut | Android-avaimen lisääminen, tallentaminen ja poistaminen Windowsissa ja Ubuntussa |

Allekirjoittamista Applen oikealla varmenteella kokeiltiin kerran toiminnolla **Allekirjoita Mac-sovellus**. Varmenne toimi, mutta macOS hylkäsi sovelluksen, koska sen ohjelman vieressä oli kansio, jonka nimessä oli piste. Applen tarkistusta ei kokeiltu tästä ikkunasta eikä komennosta **Julkaise…**.
