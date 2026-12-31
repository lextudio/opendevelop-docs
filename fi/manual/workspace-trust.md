# Miksi OpenDevelop kysyy, luotatko kansioon

Kun avaat ratkaisun kansiosta, joka on sille uusi, OpenDevelop kysyy, luotatko kansioon. Tämä sivu selittää, miksi. Vastaamisesta kerrotaan sivulla [Ensimmäinen projektisi](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Avaa projekti, joka sinulla jo on](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Projektin avaaminen voi suorittaa sen koodia {#opening-a-project-can-run-its-code}

Ratkaisu on enemmän kuin tekstiä. Useat asiat, joita IDE tekee sen kanssa, suorittavat ratkaisun mukana tullutta koodia:

| Työ | Suorittaa kansion koodia, koska |
|---|---|
| Palautus ja koonti | MSBuild suorittaa projektitiedostojen nimeämät kohteet ja tehtävät |
| Koodianalyysi | Roslyn-analysaattorit ja lähdekoodigeneraattorit ladataan IDE:hen |
| Suorittaminen, virheenkorjaus ja testaus | Ohjelma ja sen testit käynnistetään |
| Suunnittelijat | Suunnittelunäkymä lataa projektin kokoonpanot ja suorittaa sen ohjausobjektien konstruktorit |
| Kielipalvelut | Täydennys ja virheet tarvitsevat viittaukset, mikä käynnistää kieli-isännät |
| Terminaali | Komentotulkki käynnistyy kansiossa |

Tuntemattomasta lähteestä tullut kansio voi siis tehdä tietokoneellasi mitä tahansa heti, kun jokin näistä käynnistyy.

## Rajoitettu tila {#restricted-mode}

Jos et luota kansioon, OpenDevelop avaa ratkaisun rajoitetussa tilassa. Mitään yllä olevista töistä ei suoriteta: voit lukea ja muokata tiedostoja, vain kieliopin väreillä, eikä mitään koosteta tai käynnistetä. Terminaali kertoo tämän tilarivillä. Myös **Palauta paketit** ja **Suorita ilman virheenkorjausta** tarkistavat luottamuksen.

Luottamuspäätös koskee kansiota ja kaikkea sen alla. OpenDevelop ei anna luottaa koko asemaan tai käyttäjäkansioosi, koska se kattaisi aivan liian paljon.
