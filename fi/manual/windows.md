# Ikkunat, paneelit ja asettelut

IDE:n ikkuna koostuu **paneeleista** editorin ympärillä. Projektit-paneeli, Ominaisuudet-paneeli ja Tuloste-paneeli ovat paneeleja. **Asettelu** on niiden järjestely.

Osa tästä sivusta on peräisin OpenDevelopin lähdekoodin lukemisesta eikä sitä kokeiltu IDE:ssä. Ne kohdat kertovat sen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Tutustu OpenDevelopiin](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Näytä ja piilota paneeli {#show-and-hide-a-pad}

**Näytä**-valikko luettelee paneelit: Työkalut, Jäsennys, Virheet, Tehtäväluettelo, Tuloste, Ominaisuudet (F4), Projektit, Pakettienhallintakonsoli ja WPF-suunnittelijan pikkukuvanäkymä. Sen alla oleva **Työkalut**-kohta sisältää lisää: Hakutulokset, Kirjanmerkit, Määritelmänäkymä, Yksikkötestit ja XPath-kysely. **Virheenkorjaus**-kohta sisältää virheenkorjauksen paneelit: Keskeytyskohdat, Kutsupino, Konsoli, Ladatut moduulit, Paikalliset muuttujat, Säikeet ja Tarkkailu. Myös **Terminaali**, [C# Interactive ja F# Interactive](interactive.md) ovat Näytä-valikossa.

Paneeli, joka ei ole auki, ei näy ikkunassa. Näytä se valitsemalla sen kohta Näytä-valikosta. Paneelin otsikkorivin sulkemispainike piilottaa sen taas. Piilottamasi paneeli avautuu uudelleen omalle puolelleen, kuten Terminaali alareunaan. Uudessa ikkunassa Jäsennys-paneeli on piilotettuna vasemmalla ja Hakutulokset-, Kirjanmerkit- ja Määritelmänäkymä-paneelit piilotettuina alhaalla.

Lähdekoodia luettaessa paneelin otsikkorivillä on kolme painiketta:

- Nuoli avaa valikon, jossa ovat komennot Float, Detach to window, Dock, Auto hide ja Hide. Tarkista tarkat nimet näytöltä.
- Nuppineula kytkee automaattisen piilotuksen päälle ja pois. Automaattisesti piiloutuva paneeli kutistuu ikkunan reunaan.
- Risti sulkee paneelin.

Vedä paneeli ikkunan toiselle puolelle tai anna sen kellua. Telakointikirjasto tukee tätä, eikä mikään OpenDevelopissa poista sitä käytöstä; sitä ei kokeiltu. Yksittäisen paneelin palauttavaa komentoa ei ole.

macOS:ssä ja Linuxissa voit myös vetää paneelin tai asiakirjan irti kelluvaan ikkunaan, siirtää ikkunaa sen ainoasta välilehdestä ja telakoida sen uudelleen, myös toiseen kelluvaan ikkunaan. Kun Linuxissa käytetään Waylandia, ohjelma ei voi valita, missä sen ikkunat ovat. Siksi kelluva paneeli avautuu uudelleen järjestelmän valitsemaan paikkaan; sen koko, telakointi ja automaattinen piilotus säilyvät.

Kun suljet ryhmän tai ikkunan viimeisen välilehden, aiemmin käyttämäsi asiakirja tulee aktiiviseksi, joten **Ikkuna**-valikon komennot pysyvät käytettävissä.

## Asettelut {#layouts}

Asettelu on paneelien järjestely, joka on tallennettu nimellä. Asettelut ovat OpenDevelop 6.0:n **Ikkuna**-valikossa:

| Valikkokohta | Mitä se tekee |
|---|---|
| **Tallenna ikkunan asettelu...** | Tallentaa nykyisen järjestelyn kirjoittamallasi nimellä. |
| **Ota ikkunan asettelu käyttöön** | Alivalikko. Se luettelee asettelut **Oletusasettelu**, **Takaisinkääntäjän asettelu** ja **Vain asiakirjat** ja sen jälkeen tallentamasi asettelut. |
| **Hallitse ikkunan asetteluja...** | Avaa ikkunan tallentamillesi asetteluille. |
| **Palauta ikkunan asettelu** | Palaa vakiojärjestelyyn. |

Versiosta 6.0.1 alkaen saat oman järjestelysi takaisin **Vain asiakirjat** -komennon tai tallennetun asettelun jälkeen valitsemalla valintamerkillä merkityn asettelun uudelleen. Sillä välin paneeleihin tekemäsi muutokset menetetään.

Vanhempaa työkalurivin luetteloa, jossa luki **Oletusasettelu**, ja **&lt;Edit&gt;**-kohtaa **Edit layouts** -ikkunoineen ei ole tässä versiossa.

Näitä vaiheita kokeiltiin version 6.0.0 testiversiolla macOS:ssä IDE:n automaation kautta, joka tekee sen, mitä valikkokohdat tekevät, ilman niiden ikkunoita. En avannut komentoja **Tallenna ikkunan asettelu...**, **Hallitse ikkunan asetteluja...** enkä **Ota ikkunan asettelu käyttöön** -alivalikkoa hiirellä; alivalikon nimet tulevat automaation valikkoluettelosta:

- Projektit-, Ominaisuudet- ja Tehtäväluettelo-paneelit avoinna tallensin asettelun nimellä `Mine`. Sitten piilotin jokaisen paneelin. Ikkunassa näkyivät vain työkalurivit ja editorialue. `Mine`-asettelun käyttöön ottaminen toi kolme paneelia takaisin paikoilleen.
- **Vain asiakirjat** piilotti jokaisen paneelin samalla tavalla.
- Asettelun uudelleennimeäminen ja poistaminen toimivat, ja tallennettujen luettelo seurasi. Olemattoman nimen käyttöön ottaminen ilmoitti epäonnistumisesta eikä muuttanut mitään.
- **Palauta ikkunan asettelu** toi Projektit-, Yksikkötestit- ja Työkalut-välilehdet takaisin vasemmalle, Ominaisuudet-paneelin oikealle ja piti Tehtäväluettelon alhaalla, kuten Oletusasettelussa. Avoin Tehtäväluettelo-paneeli pysyi avoinna.

Lisää samasta versiosta:

- Tallentamani asettelu oli yhä luettelossa, kun suljin IDE:n ja käynnistin sen uudelleen samalla asetuskansiolla, ja sen käyttöön ottaminen ilmoitti onnistumisesta.
- Vaihtaminen **Takaisinkääntäjän asetteluun** toi Projektit-, Työkalupakki- ja Yksikkötestit-välilehdet vasemmalle, Haku-paneelin editorin yläpuolelle, Ominaisuudet- ja Keskustelu-välilehdet oikealle sekä Analysoi-, Virheluettelo-, Tuloste- ja Tehtäväluettelo-paneelit alas.
- Tein virheenkorjausta pienelle konsoliohjelmalle keskeytyskohtaan asti. Istunnon aikana aktiivisen asettelun nimi oli Debug, ja istunnon pysäyttämisen jälkeen se oli taas Default.

Mitä en kokeillut: komentojen **Tallenna ikkunan asettelu...** ja **Hallitse ikkunan asetteluja...** avaamista hiirellä. Kun suoritin ne komennot IDE:n automaatiosta, ikkunaa ei ilmestynyt, joten en voinut nähdä, miltä ne näyttävät. Itse valikot ovat ponnahdusikkunoita, joita testityökaluni ei voi napsauttaa.

## Koko näyttö {#full-screen}

**Näytä > Koko näyttö** saa ikkunan peittämään koko ensisijaisen näytön ilman kehystä. Poistu valitsemalla se uudelleen. Sillä ei ole pikanäppäintä. Tämä on peräisin lähdekoodista; sitä, miltä se näyttää macOS:ssä, ei tarkistettu.

## Minne asettelut tallennetaan {#where-layouts-are-stored}

Tallennetut asettelut ovat tiedostoja asetuskansion kansiossa `layouts/saved`. Yksi tiedosto, `Index.xml`, luettelee ne, ja jokainen asettelu on tiedosto, jolla on luotu nimi, kuten `27bb7569974c484eadfeae97ace0019a.xml`. Sisäänrakennettu järjestely on `layouts/Default.xml`.

| Järjestelmä | Asetuskansio |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Katsoin tiedostoja vain testiajon asetuskansiosta macOS:ssä; Windowsin ja Linuxin kansiot ovat peräisin lähdekoodista. Käynnistysvalitsin `-configdir:<folder>` siirtää koko asetuskansion.
