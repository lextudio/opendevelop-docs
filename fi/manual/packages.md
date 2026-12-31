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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Paketti palautetaan, kun koostat seuraavan kerran. **Projekti > Palauta paketit** lataa projektin viittaamat paketit koostamatta. Siihen asti **Asennetut**-välilehti näyttää paketille "Not restored yet".

**Palauta paketit** käyttää SDK:ta, jonka valitsit kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**. Se ei toimi [rajoitetussa tilassa](workspace-trust.md). Kokeilin molempia macOS:ssä.

## Poista tai päivitä paketti {#remove-or-update-a-package}

**Asennetut**-välilehti luettelee projektin paketit. Poista paketti painamalla rivillä **Poista**; sen rivi poistetaan projektitiedostosta. **Päivitykset**-välilehti luettelee paketit, joista on uudempi versio. Se oli testissä tyhjä, joten päivittämistä ei kokeiltu.

Ikkunassa on lisää välilehtiä: **Viimeisimmät**, **Riippuvuudet**, **Yhdistä** ja **Keskitetyt paketit**. Niitä ei kokeiltu.

## Pakettilähteet {#package-sources}

Hakukentän yläpuolella oleva avattava luettelo valitsee, mistä haetaan. Luettelo on sama kuin kohdassa **Työkalut > Asetukset > Pakettien hallinta > Pakettilähteet**. Näet esiversiot valitsemalla **Sisällytä esiversiot**; tätä ei kokeiltu.

## Allekirjoitusten tarkistus {#signatures}

NuGet tarkistaa paketin allekirjoituksen ennen asentamista. Kun tämä tarkistus epäonnistuu tietokoneellasi, vaikka paketti on kunnossa, voit poistaa sen käytöstä macOS:ssä ja Linuxissa: valitse **Älä tarkista NuGet-pakettien allekirjoituksia** kohdassa **Työkalut > Asetukset > Pakettien hallinta > Yleiset**. Ilman tarkistusta kukaan ei huomaa väärennettyä tai muutettua pakettia, joten jätä se käyttöön, ellet tarvitse tätä. Windowsissa NuGet tarkistaa aina. En kokeillut tätä asetusta.

## Pakettienhallintakonsoli {#the-package-manager-console}

**Näytä > Pakettienhallintakonsoli** avaa **Terminaali**-paneeliin välilehden, jonka nimi on "Package Manager Console" ja jossa on projektin nimi. Se avautui ja näytti tyhjän kehotteen. Sitä, mitä se hyväksyy, ei kokeiltu.
