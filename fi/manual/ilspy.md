# Käytä OpenDevelopia ILSpyn korvaajana

[ILSpy](https://github.com/icsharpcode/ILSpy) on avoimen lähdekoodin .NET-takaisinkääntäjä. OpenDevelopissa on sen moottori ja useimmat sen toiminnot IDE:n sisällä, joten voit tutkia käännettyä kirjastoa ilman toista ohjelmaa.

Aloita sivulta [Lue kokoonpanoa ilman sen lähdekoodia](assemblies.md): se kertoo, miten kokoonpano avataan, sen koodi luetaan ja tallennetaan. Tämä sivu käsittelee toimintoja, jotka tunnet ILSpystä.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Katso koodia, jonka lähdettä sinulla ei ole](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Mitä siirtyi versiossa 6.0 {#moved}

Ennen versiota 6.0 OpenDevelopin takaisinkääntäjällä oli oma **Kokoonpanot**-paneeli. Nyt:

| ILSpyssä ja ennen versiota 6.0 | Versiosta 6.0.0 alkaen |
|---|---|
| Kokoonpanojen puu | **Projektit**-paneeli. Jokainen kokoonpano on vain luku -projekti |
| Nimitilat, tyypit ja jäsenet puussa | [Kokoonpanon alla](assemblies.md#find-a-type) **Projektit**-paneelissa |
| Kantatyypit ja johdetut tyypit puussa | Kunkin tyypin alla. Myös **Etsi kantasymbolit** ja **Etsi johdetut symbolit** editorin valikossa |
| **Metadata**, **Viittaukset** ja **Resurssit** | Kokoonpanon alla **Projektit**-paneelissa |
| Kokoonpanon valikko | Kokoonpanon valikko **Projektit**-paneelissa |
| **Haku**- ja **Analysoi**-paneelit | Samat paneelit |

Takaisinkääntäjän työkalurivillä ovat haku, kokoonpanoluettelot, kieli, C#-versio ja **Asetukset...**. **Ikkuna > Ota ikkunan asettelu käyttöön > Takaisinkääntäjän asettelu** asettaa **Haku**-paneelin koodin yläpuolelle ja **Analysoi**-paneelin sen alapuolelle.

## Haku {#search}

Valitse takaisinkääntäjän työkalurivin hakupainike ja kirjoita nimi. Etuliite rajaa hakua:

| Etuliite | Löytää |
|---|---|
| `t:` | tyypit, esimerkiksi `t:JsonConvert` |
| `m:` | jäsenet |
| `n:` | nimitilat |
| `a:` | kokoonpanot |
| `c:` | vakiot |
| `/.../` | nimet, jotka vastaavat säännöllistä lauseketta |
| `inassembly:` ja `innamespace:` | vain kyseisessä kokoonpanossa tai nimitilassa |

Viimeisen rivin osalta sinun ei tarvitse kirjoittaa: napsauta koodissa hiiren kakkospainikkeella ja valitse **Rajaa haku tähän kokoonpanoon** tai **Rajaa haku tähän nimitilaan**. Tuloksen kaksoisnapsautus avaa projektin tiedoston oikeasta kohdasta.

Haku kattaa avoinna olevat kokoonpanot. Ota mukaan kokoonpanon käyttämät kirjastot napsauttamalla kokoonpanoa hiiren kakkospainikkeella ja valitsemalla **Lataa riippuvuudet**.

## Lue IL-koodia {#read-il}

Napsauta tyyppiä tai metodia koodissa hiiren kakkospainikkeella ja valitse **Näytä IL**. Metodille **Näytä IL ja C#** lisää myös C#-lauseet käskyjen väliin.

Takaisinkääntäjän työkalurivin kieliluettelossa ovat myös **C#**, **IL** ja **IL with C#**. Se koskee sitä, mitä takaisinkääntäjä näyttää itse; projektin tiedostot pysyvät C#:na.

## Selvitä, missä jotakin käytetään {#find-where-something-is-used}

Napsauta tyyppiä tai jäsentä koodissa hiiren kakkospainikkeella ja valitse **Analysoi**. **Analysoi**-paneeli näyttää ryhmiä, kuten **Used By**, **Uses**, **Implements** ja **Implemented By**; mitkä niistä näkyvät, riippuu valitsemastasi. Suorita ryhmän haku avaamalla ryhmä. Ryhmä näyttää sen jälkeen tulosten määrän ja ajan, esimerkiksi **Used By (3 in 57ms)**. Ryhmä, joka ei löydä mitään, pysyy tyhjänä eikä näytä lukua.

Tuloksen kaksoisnapsautus avaa koodin. Poista symboli paneelista napsauttamalla sitä hiiren kakkospainikkeella ja valitsemalla **Poista**.

## Metatiedot ja resurssit {#metadata}

Avaa kokoonpano **Projektit**-paneelissa. **Metadata** sisältää tiedoston otsakkeet ja taulukot, ja kukin avautuu ruudukkona. **Viittaukset** kertoo, mistä tiedostosta kukin kirjasto ladattiin. **Resurssit** sisältää upotetut tiedostot.

Käännetty XAML-resurssi (`.baml`) avautuu XAML:na myös macOS:ssä ja Linuxissa. Siellä .NET SDK toimittaa Microsoftin WPF:n viitekokoonpanot, ja se saattaa ladata ne ensimmäisellä kerralla NuGetista. Tarvitset .NET SDK:n mutta et verkkoa: ilman viitekokoonpanoja XAML avautuu silti, vain sanoja on enemmän kuin alkuperäisessä.

Tallenna yhden kohteen näyttämä sisältö napsauttamalla sitä hiiren kakkospainikkeella ja valitsemalla **Tallenna koodi...**. Useille valituille viittauksille **Decompile to new tab** näyttää ne yhdessä asiakirjassa.

`.baml`-resurssin valikon **Tallenna koodi...** tallentaa käännetyn tiedoston, ei XAML:ää. Saat `.xaml`-tiedostot tallentamalla kokoonpanon projektina.

## Lisää kokoonpanon valikossa {#assembly-menu}

| Valikkokohta | Mitä se tekee |
|---|---|
| **Vertaa kohteeseen...** | Vertaa kokoonpanoa toiseen tiedostoon. Kahden avoimen kokoonpanon tapauksessa valitse molemmat ja valitse **Vertaa** |
| **Luo kaavio...** | Kirjoittaa tyypeistä kaavion verkkosivuna |
| **Luo siirrettävä PDB** | Kirjoittaa symbolit kokoonpanolle, jolla niitä ei ole |
| **Valitse PDB...** | Käyttää valitsemaasi PDB-tiedostoa, ja paikalliset muuttujat saavat sen nimet |
| **Aseta kohdekehys...** ja **Palauta kohdekehys** | Kertoo, mille kehykselle kokoonpanon viittaukset etsitään |
| **Pura kaikki paketin kohteet** | Kirjoittaa yhdeksi tiedostoksi julkaistun ohjelman sisällä olevat tiedostot kansioon. **Extract package entry** kirjoittaa yhden |
| **Avaa sisältävä kansio Resurssienhallinnassa** ja **Avaa terminaalissa** | Siirry tiedoston kansioon |
| **Lataa uudelleen** | Lukee tiedoston uudelleen, esimerkiksi koonnin jälkeen |

## Kokoonpanoluettelot ja asetukset {#toolbar}

Kokoonpanoluettelo on nimetty joukko avoimia kokoonpanoja. Valitse jokin takaisinkääntäjän työkaluriviltä, niin OpenDevelop sulkee kokoonpanot, jotka eivät ole siinä. **Hallitse kokoonpanoluetteloita** lisää ja poistaa luetteloita.

**Asetukset...** avaa kohdan **Työkalut > Asetukset** sivulta **Takaisinkääntäjä**.

## Takaisinkääntäjän asetukset {#options}

**Työkalut > Asetukset > Takaisinkääntäjä** sisältää C#-version ja takaisinkääntäjän jokaisen valitsimen ryhminä ominaisuuden tuoneen C#-version mukaan ja niiden jälkeen muita ryhmiä. Etsi valitsin kirjoittamalla **Suodatin**-ruutuun. **Palauta oletusarvot** asettaa takaisinkääntäjän oletukset sivulle, ja **OK** tallentaa ne. **OK**-painikkeen jälkeen avoinna olevat kokoonpanot takaisinkäännetään uudelleen.

**Työkalut > Asetukset > Takaisinkääntäjä > Näyttö** sisältää:

- **Sisennys**: sarkaimet vai välilyönnit, sarkaimen koko ja sisennyksen koko;
- **Purkunäkymän asetukset**: tiedot virheenkorjaussymboleista, kunkin käskyn edeltävät raakasiirtymät ja tavut sekä puretut mukautettujen määritteiden binäärilohkot;
- **Puunäkymän asetukset**: metatietotokenit, tyhjät metatietotaulukot ja sisäkkäiset nimitilat;
- **Muut asetukset**: hakutulosten lajittelu osuvuuden mukaan.

ILSpyn rivinumeroita, rivitystä ja vastaavia asetuksia ei ole. Takaisinkäännetty koodi avautuu IDE:n editorissa, jolla on omat asetuksensa.

## Valitse käyttöliittymän kieli {#language}

OpenDevelop ottaa kielensä järjestelmästäsi; voit myös valita sen kohdassa **Työkalut > Asetukset**. Takaisinkääntäjän toiminnot noudattavat sitä. Käännökset on tehty koneellisesti, eikä yksikään äidinkielinen puhuja ole tarkistanut niitä.

## Ei kokeiltu {#not-tried}

Kokeilin toimintoja macOS:ssä ja Linuxissa enimmäkseen IDE:n automaation kautta. Ei kokeiltu: kokoonpanoluetteloiden painikkeita eikä metatietotaulukoita Windowsissa.

## Katso myös {#see-also}

- [Lue kokoonpanoa ilman sen lähdekoodia](assemblies.md)
- [Tee virheenkorjaus koodille, jolla ei ole lähdekoodia](debugging.md#decompiled-code)
