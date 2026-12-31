# Miten koodi saa värinsä

Tämä sivu selittää, mistä editorin värit tulevat. Värien muuttamisesta kerrotaan sivulla [Fontit, värit ja teemat](appearance.md#colors-of-the-code).

## Kaksi kerrosta {#two-layers}

Tiedoston värit tulevat kahdesta päällekkäisestä kerroksesta.

**Kielioppi.** Jokaisen kielen, jolla on värit, myös C#:n, värittää TextMate-kielioppi: samanlainen kielioppi kuin VS Codessa. Kielioppi lukee tekstin ja antaa avainsanoille, merkkijonoille, kommenteille ja muille osille niiden lajit. Valittu syntaksiteema muuttaa kunkin lajin väriksi. Editori valitsee kieliopin tiedostotunnisteen mukaan, joten tuntemattoman tunnisteen tiedostolla ei ole värejä.

**Kielipalvelu.** C#:lle ja joillekin muille kielille kielipalvelu tietää enemmän kuin kielioppi: se tietää, mikä nimi on luokka, tietue, metodi tai kenttä. Se maalaa nämä nimet kieliopin värien päälle.

Kielipalvelu tarvitsee projektin ja sen viittaukset. Rajoitetussa tilassa olevassa ratkaisussa se ei toimi, joten jäljelle jäävät vain kieliopin värit; katso [Miksi OpenDevelop kysyy, luotatko kansioon](workspace-trust.md).

## Mitä kukin asetus muuttaa {#what-each-setting-changes}

| Asetus | Muuttaa |
|---|---|
| **Tekstieditori > Syntaksiteema** | Molempien kerrosten värit |
| **Tekstieditori > Korostus** | Koodin ympärillä olevat värit: tausta, tavallinen teksti, valinta, rivinumerot, merkinnät |
| **Tekstieditori > Mukautetut syntaksiteemat** | Omat teemasi molemmille kerroksille, tehtyinä kopiosta tai tuonnista |

Molemmat kerrokset saavat värinsä syntaksiteemasta. Nimelle, kuten luokalle tai parametrille, editori käyttää ensimmäistä löytämäänsä väriä: mukautetussa teemassa kyseiselle nimilajille asetettua väriä, sitten teeman väriä vastaavalle koodin lajille ja sitten kiinteää väriä.

## SharpDevelopista siirtyville {#coming-from-sharpdevelop}

SharpDevelop väritti koodin omilla `.xshd`-määrittelyillään. OpenDevelop ei enää käytä niitä eikä lue `.xshd`-tiedostoja. Kielellä, jolta puuttuu TextMate-kielioppi, ei ole värejä.
