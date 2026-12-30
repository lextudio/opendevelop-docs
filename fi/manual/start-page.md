# Aloitussivu ja Ohje-valikko

**Aloitus sivu** avautuu, kun OpenDevelop käynnistyy ilman avattavaa ratkaisua tai tiedostoa. Se luettelee aiemmin avaamasi ratkaisut. **Ohje**-valikossa ovat linkit projektin verkkosivuille, päivitysten tarkistus ja Tietoja-ikkuna.

Näitä osia on kokeiltu version 6.0.0 testiversioilla Windowsissa ja macOS:ssä (Apple-siru).

## Aloitussivu {#the-start-page}

![Aloitussivu, jossa on neljä viimeaikaista ratkaisua](../../manual/images/start-page.png)

Sivu on asiakirja-alueen välilehti, jossa on nämä osat:

- Yläpalkki, jossa ovat logo, tuotteen nimi, sanat **The .NET Workbench** ja oikealla versio.
- **Valitse projekti** -ruutu. Se luettelee viimeaikaiset ratkaisusi. Jokaisessa rivissä on nimi, viimeisimmän muutoksen päivämäärä ja polku. Ratkaisut, joita ei enää ole levyllä, jätetään pois.
- Luettelon alla olevat painikkeet **Avaa ratkaisu**, **Uusi ratkaisu** ja **Avaa GitHub-säilö...**. Jos olet kirjautunut [GitHubiin](../../manual/github.md), nimesi on niiden vieressä.
- Osio **Opi**. Se näyttää ensimmäiset [opastukset](walkthroughs.md), joita et ole suorittanut loppuun, niin monta kuin ikkunaan mahtuu. Valitse niistä yksi, niin sen vaiheet avautuvat **Opastukset**-paneeliin, tai valitse **Kaikki opastukset**, jos haluat koko luettelon. **Piilota** poistaa osion. Saat sen takaisin valitsemalla **Ohje > Opastukset** ja sitten paneelin alareunasta **Näytä aloitussivulla**.
- Alareunassa tekijänoikeusilmoitus ja maininta siitä, että OpenDevelop on lisensoitu MIT-lisenssillä.

### Avaa sivu uudelleen {#open-the-page-again}

Valitse **Näytä > Näytä aloitussivu**. Sivu avautuu käynnistyksen yhteydessä vain, kun mitään muuta ei ole ladattu. Ohjelmakoodin mukaan komentorivillä annettu ratkaisu tai tiedosto lasketaan ladatuksi, eikä aloitussivua silloin ole; en kokeillut tätä. En löytänyt asetusta, jolla sivun saisi pois käytöstä.

### Avaa viimeaikainen ratkaisu {#open-a-recent-solution}

Napsauta ratkaisun nimeä, tai valitse sen rivi ja paina Enter. Ratkaisu avautuu, ja aloitussivu sulkeutuu itsestään. Jos et ole vielä luottanut kansioon, OpenDevelop kysyy ensin, [luotatko sen tekijöihin](../../manual/workspace-trust.md).

Rivin napsauttaminen hiiren kakkospainikkeella avaa valikon, jossa on kaksi komentoa:

- **Avaa sisältävä kansio Resurssienhallinnassa** näyttää ratkaisun kansion järjestelmäsi tiedostonhallinnassa.
- **Poista viimeaikaisten projektien luettelosta** poistaa rivin luettelosta. Ratkaisun tiedostot säilyvät.

### Ei kokeiltu {#not-tried}

**Avaa sisältävä kansio Resurssienhallinnassa**, sivu GitHubiin kirjautumisen jälkeen ja sivu Linuxissa.

## Ohje-valikko {#the-help-menu}

Valikossa on nämä kohdat:

| Kohta | Mitä se tekee |
|---|---|
| Asiayhteysohje (F1) | Himmennetty testissä, jossa mitään ei ollut avoinna. Muuten ei kokeiltu. |
| Aiheet Netissä (Alt+F1) | Avaa valikon määrityksen mukaan osoitteen `https://github.com/lextudio/OpenDevelop/blob/master/README.md` selaimessasi. En napsauttanut sitä. |
| Opastukset | Avaa paneelin, jossa ovat kaikki [opastukset](walkthroughs.md). |
| Verkko | Luettelo linkeistä, katso alla. |
| Tarkista päivitykset… | Etsii uudempaa julkaisua. Katso [Asennus](installation.md#updates). |
| Tietoja Ohjelmasta… | Avaa Tietoja-ikkunan. |

OpenDevelopissa ei ole omaa ohjeiden katseluohjelmaa: kohta **Aiheet Netissä** avaa verkkosivun.

### Verkko-alivalikko {#the-web-submenu}

Linkit ovat OpenDevelop GitHubissa, Dokumentaatio, Lataukset, Ilmoita ongelmasta, Osallistuminen, Kolmannen osapuolen ilmoitukset ja Tue OpenDevelopia sekä niiden jälkeen projektit, joihin OpenDevelop perustuu: AvalonEdit, AvalonDock, ILSpy, LibreWPF ja SharpDbg. Kohdat ja niiden verkko-osoitteet ovat peräisin valikon määrityksestä. En avannut niitä.

### Tietoja-ikkuna {#the-about-window}

**Ohje > Tietoja Ohjelmasta…** avaa ikkunan **Tietoja OpenDevelopista**. Sen **Tietoja**-välilehti kertoo, mikä OpenDevelop on, ja luettelee version, .NET-version, käyttöjärjestelmän, kulttuurin, prosessin bittisyyden (32 tai 64 bittiä) ja käytetyn muistin. Välilehteä **Versiotiedot** ei avattu. Välilehtien alla ikkuna näyttää version ja tekijänoikeustiedot. Liitä tämän ikkunan tiedot mukaan, kun ilmoitat ongelmasta; katso [Vianmääritys](troubleshooting.md).
