# NuGet-paketit

NuGet-paketti on kirjasto, jonka lisäät projektiin. OpenDevelop lisää, päivittää ja poistaa paketteja **Hallitse paketteja** -ikkunassa ja kirjoittaa tuloksen projektitiedostoon.

Näitä vaiheita kokeiltiin macOS:ssä Windows Forms -projektilla ja pakettilähteellä nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Käytä NuGet-pakettia](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Lisää paketti {#add-a-package}

1. Valitse projekti **Projektit**-paneelissa.
2. Valitse **Projekti > Hallitse paketteja...**. Ikkuna avautuu **Saatavilla**-välilehdellä, jossa on suosittujen pakettien luettelo.
3. Kirjoita nimi hakukenttään ja paina Enter tai valitse paketti luettelosta. Oikeanpuoleinen ruutu näyttää valitun paketin tiedot, kuten tekijän, version, lisenssin ja riippuvuudet.
4. Paina paketin rivillä **Lisää**.

![Hallitse paketteja -ikkuna Saatavilla-välilehdellä](../../manual/images/manage-packages.png)

OpenDevelop lisää projektitiedostoon rivin, esimerkiksi:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Paketti palautetaan, kun koostat seuraavan kerran. **Projekti > Palauta paketit** lataa projektin viittaamat paketit koostamatta. Siihen asti **Asennetut**-välilehti näyttää paketille "Not restored yet".

**Palauta paketit** käyttää SDK:ta, jonka valitsit kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**. Se ei toimi [rajoitetussa tilassa](workspace-trust.md). Kokeilin molempia macOS:ssä.

## Poista tai päivitä paketti {#remove-or-update-a-package}

**Asennetut**-välilehti luettelee projektin paketit. Poista paketti painamalla rivillä **Poista**; sen rivi poistetaan projektitiedostosta. **Päivitykset**-välilehti luettelee paketit, joista on uudempi versio. Se oli testissä tyhjä, joten päivittämistä ei kokeiltu.

Ikkunassa on lisää välilehtiä: **Viimeisimmät**, **Riippuvuudet**, **Yhdistä** ja **Keskitetyt paketit**. Niitä ei kokeiltu.

## Koko ratkaisun paketit {#solution-packages}

Versiosta 6.0.1 alkaen **Hallitse paketteja** toimii myös kaikissa projekteissa yhdessä. Valitse ratkaisu **Projektit**-paneelissa, napsauta sitä hiiren kakkospainikkeella ja valitse **Hallitse paketteja...**. Se toimii SDK-tyylisissä projekteissa. Ratkaisu, jossa on yksi projekti, lasketaan kyseiseksi projektiksi.

- **Asennetut**-välilehdellä on yksi rivi kutakin pakettia kohti, ja rivillä näkyy korkein versio, jota jokin projekti käyttää. Tiedoissa luetellaan projektit ja niiden versiot.
- **Päivitykset** luettelee paketin heti, kun yksikin projekti on jäljessä. **Päivitä kaikki** päivittää kaikki jäljessä olevat projektit.
- Rivin **Hallitse** luettelee projektit, joista kullakin on valintaruutu. **Asennetut**- ja **Saatavilla**-välilehdillä valintamerkki tarkoittaa, että projektissa on paketti: valitse ruutu asentaaksesi paketin ja tyhjennä se poistaaksesi paketin. Projekti, jossa paketti jo on, säilyttää versionsa. Vaihda versio **Päivitykset**- tai **Yhdistä**-välilehdellä. **Päivitykset**-välilehdellä voit valita vain projekteja, joissa on vanhempi versio.

Jos ratkaisusi pitää versiot tiedostossa `Directory.Packages.props`, päivitys muuttaa yhteistä versiota. Silloin se koskee myös projekteja, joita et valinnut, ja ne palautetaan seuraavan koonnin yhteydessä. Projekti, jossa on `VersionOverride`, muuttaa vain omaa versiotaan. Nämä versiot näkyvät myös pakettienhallinnassa, **Projektit**-paneelissa ja **Ominaisuudet**-paneelissa.

Projektia, jossa on samalle paketille useita `PackageReference`-merkintöjä, esimerkiksi yksi kutakin kohdekehystä varten, ei päivitetä. Viesti kehottaa muokkaamaan projektitiedostoa. Tiedostoa `packages.config` ei tueta tässä.

## Kun toiminto on käynnissä {#package-operations}

Versiosta 6.0.1 alkaen ikkunan alareunan rivi kertoo, mitä on tapahtumassa, ja sen yläpuolella on edistymispalkki. Se nimeää jokaisen muutoksen ja sen numeron, esimerkiksi **Päivitetään Serilog versioon 4.4.2 projektissa Lib (2/4)**. Ensin muutetaan kaikki projektit, ja sitten ne palautetaan yhdessä. Palautuksen aikana rivi näyttää kuluneen ajan ja tulosteen viimeisen rivin.

Keskeytä painamalla rivin vieressä olevaa **Peruuta**-painiketta tai Esc-näppäintä. Siihen mennessä palautetut jäävät voimaan, ja muut palaavat ennalleen. Ikkunan sulkeminen ei peruuta toimintoa.

Jos projektia ei voi palauttaa, sen tiedosto palautetaan aiempaan tilaansa, kuten Visual Studiossa. Muut projektit pysyvät muutettuina. Tiedostossa `Directory.Packages.props` epäonnistuneen projektin käyttämät versiot palautetaan ennalleen kaikkien projektien osalta. OpenDevelop ei korvaa tiedostoa, jossa on muita muutoksia, ja viesti kertoo siitä.

## Pakettilähteet {#package-sources}

Hakukentän yläpuolella oleva avattava luettelo valitsee, mistä haetaan. Luettelo on sama kuin kohdassa **Työkalut > Asetukset > Pakettien hallinta > Pakettilähteet**. Näet esiversiot valitsemalla **Sisällytä esiversiot**; tätä ei kokeiltu.

## Allekirjoitusten tarkistus {#signatures}

NuGet tarkistaa paketin allekirjoituksen ennen asentamista. Kun tämä tarkistus epäonnistuu tietokoneellasi, vaikka paketti on kunnossa, voit poistaa sen käytöstä macOS:ssä ja Linuxissa: valitse **Älä tarkista NuGet-pakettien allekirjoituksia** kohdassa **Työkalut > Asetukset > Pakettien hallinta > Yleiset**. Ilman tarkistusta kukaan ei huomaa väärennettyä tai muutettua pakettia, joten jätä se käyttöön, ellet tarvitse tätä. Windowsissa NuGet tarkistaa aina. En kokeillut tätä asetusta.

## Pakettienhallintakonsoli {#the-package-manager-console}

**Näytä > Pakettienhallintakonsoli** avaa **Terminaali**-paneeliin välilehden, jonka nimi on "Package Manager Console" ja jossa on projektin nimi. Se avautui ja näytti tyhjän kehotteen. Sitä, mitä se hyväksyy, ei kokeiltu.
