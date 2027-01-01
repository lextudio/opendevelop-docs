# Koodin muokkaaminen

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Lue ja paranna koodia](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Täydennys {#completion}

C#- ja Visual Basic -tiedostoissa sekä muissa kielituellisissa kielissä ehdotusluettelo avautuu kirjoittaessasi. Rajaa sitä jatkamalla kirjoittamista, liiku nuolinäppäimillä ja lisää valittu kohta painamalla Sarkain tai Enter.

![Ehdotusluettelo sen jälkeen, kun C#-tiedostoon on kirjoitettu plants.](../../manual/images/completion.png)

- Ctrl+Välilyönti avaa luettelon itse.
- Ctrl+Vaihto+Välilyönti näyttää kutsumasi metodin parametrit.

**Työkalut > Asetukset > Tekstieditori > Koodin täydennys** määrää, milloin luettelo avautuu ja mitkä näppäimet lisäävät kohdan.

Luettelo kertoo myös muuta, kuten kuvassa:

- Nimen vieressä näet sen parametrit ja rivin lopussa sen tyypin tai nimiavaruuden. Kirjoittamasi kirjaimet ovat lihavoituja, ja vanhentunut jäsen on yliviivattu.
- Luettelon alla olevat painikkeet näyttävät vain tietynlaiset kohdat, kuten metodit tai tyypit. Osoita painiketta nähdäksesi sen lajin.
- **Ei tuotu** näyttää tai piilottaa kohdat, joiden nimiavaruutta tiedostosi ei vielä käytä. OpenDevelop muistaa tämän valinnan.
- Näppäin, kuten `.` tai `(`, lisää kohdan vain siellä, missä kieli sallii sen. Kun kirjoitat uutta nimeä, kuten lambdan parametria, vain Sarkain ja Enter lisäävät kohdan.
- Kielipalvelimellisissa kielissä Sarkain voi korvata koko sanan kohdistimen kohdalla, jos palvelin tukee sitä.

Näkyvän määrä riippuu kielestä. Kuva on Windowsista. En ole vielä kokeillut painikkeita ja näppäimiä.

## Vihjeet lukiessa {#hints-while-you-read}

Editori näyttää lisää siitä, mitä kieli tietää. Tämä toimii C#:ssa ja jokaisessa kielessä, jonka kielipalvelin tarjoaa sen.

![C#-koodia, jossa on rivinsisäisiä vihjeitä, korostettu symboli ja taittomerkit marginaalissa](../../manual/images/editor-language.png)

- **Rivinsisäiset vihjeet** ovat pieniä harmaita tekstejä rivillä. Ne nimeävät parametrin, johon arvo menee (`scale:`, `label:`), ja tyypin, jota `var` edustaa (`: double`). Ne näkyvät yllä olevassa kuvassa.
- **Korostetut esiintymät**: vie kohdistin symbolin kohdalle, niin sen muut käyttökohdat tiedostossa saavat taustavärin.
- **Parametriohje** avautuu, kun kirjoitat pilkun kutsussa, ja kohdalla oleva parametri on lihavoitu. Julkaisutiedotteen mukaan se avautuu myös merkistä `(` ja näppäimillä Ctrl+Vaihto+Välilyönti, ja se luettelee metodin ylikuormitukset.

  ![Square.Area-metodin parametriohje, toinen parametri lihavoituna](../../manual/images/parameter-help.png)

- **Taittaminen** noudattaa koodin rakennetta; katso [Taittaminen](#folding).

Rivinsisäiset vihjeet voi poistaa käytöstä kohdassa **Työkalut > Asetukset > Tekstieditori > Merkinnät ja viivaimet** asetuksella **Näytä rivinsisäiset parametri- ja tyyppivihjeet**. Saman sivun **Korosta symbolit** poistaa esiintymien korostuksen.

## Hehkulamppu {#light-bulb}

Kun OpenDevelop voi korjata tai parantaa kohdistimen kohdalla olevaa koodia, se näyttää hehkulampun. Näet ehdotukset napsauttamalla sitä. Ne tulevat Roslynista ja projektisi analysaattoreista.

## Liikkuminen {#moving-around}

| Siirry | Komento | Pikanäppäin |
|---|---|---|
| Riville, tyyppiin tai tiedostoon | **Haku > Siirry** | Ctrl+G |
| Symbolin määritelmään | **Haku > Siirry määritelmään** | F12 tai Ctrl+napsautus |
| Rajapinnan jäsenen toteutukseen | **Haku > Siirry toteutukseen** | Ctrl+F12 |
| Muuttujan tai jäsenen tyyppiin | **Haku > Siirry tyypin määritelmään** | |
| Kaikkiin symbolin käyttökohtiin | **Haku > Etsi viittaukset** | Vaihto+F12 |
| Paikkoihin, jotka kutsuvat metodia | **Haku > Etsi kutsujat** | |
| Metodeihin, joita metodi kutsuu | **Haku > Etsi kutsutut funktiot** | |
| Johdettuihin tyyppeihin ja korvauksiin | **Haku > Etsi johdetut symbolit** | F6 |
| Kantatyyppeihin ja -jäseniin | **Haku > Etsi kantasymbolit** | Alt+Home |
| Vastaavaan sulkeeseen | **Haku > Siirry vastaavaan sulkeeseen** | Ctrl+] |
| Seuraavaan välilehteen | **Ikkuna > Seuraava ikkuna** | Ctrl+Tab |

**Haku > Siirry** (Ctrl+G) luettelee myös ratkaisun symbolit, kuten tyypit ja metodit, hetken kuluttua kirjoittamisesta. Kutsujat ja kutsutut metodit näytetään **Hakutulokset**-paneelissa. Siirry toteutukseen ja Siirry tyypin määritelmään hyppäävät kohtaan. Sitä, mitä ne tekevät, kun paikkoja on useita, ei kokeiltu.

Suuressa ratkaisussa **Etsi viittaukset** voi kestää minuutin tai pidempään. Tilarivi näyttää, että haku on käynnissä, ja siellä oleva **Peruuta**-painike lopettaa sen.

### Kuinka usein jotakin käytetään {#openlens}

C#:ssa ja Visual Basicissa jokaisen tyypin ja jäsenen yläpuolella oleva rivi kertoo, kuinka usein sitä käytetään, esimerkiksi "3 viittausta". Tämä on OpenLens. Näet paikkojen luettelon napsauttamalla sitä. Lukumäärä päättyy arvoon "99+ viittausta", kuten Visual Studiossa. Luettelossa ovat silti kaikki, mutta suuressa ratkaisussa sen avautuminen voi kestää minuutin tai pidempään; tilarivi näyttää, että haku on käynnissä.

Kirjanmerkki merkitsee rivin, jolle haluat palata. Ctrl+K, Ctrl+K asettaa tai poistaa sellaisen, ja Ctrl+K, Ctrl+N ja Ctrl+K, Ctrl+P siirtyvät seuraavaan ja edelliseen. **Kirjanmerkit**-paneeli luettelee ne kaikki.

## Vedä ja pudota {#drag-and-drop}

Voit käyttää hiirtä OpenDevelopin ja muiden ohjelmien välillä:

- Avaa tiedosto pudottamalla se editoriin.
- Vedä valittu teksti toiseen ohjelmaan tai toisen ohjelman teksti editoriin. Escape peruu vetämisen.

Tätä kokeiltiin Windowsissa, samoin tekstin kopioimista Muistioon ja takaisin. En kokeillut sitä macOS:ssä enkä Linuxissa.

## Lisäys ja päällekirjoitus {#insert-and-overwrite}

Tilarivillä näkyy **INS**, kun kirjoittaminen lisää tekstiä, ja **OVR**, kun se kirjoittaa kohdistimen jälkeisen tekstin päälle. Insert-näppäin vaihtaa niiden välillä, kuten Visual Studiossa. Mac-näppäimistöissä ei ole Insert-näppäintä. En ole vielä kokeillut tätä.

## Etsi ja korvaa {#find-and-replace}

**Haku > Etsi** (Ctrl+Vaihto+F) ja **Haku > Korvaa** (Ctrl+H) hakevat valinnasta, nykyisestä asiakirjasta, kaikista avoimista asiakirjoista, projektista tai ratkaisusta. Ne hyväksyvät tavallisen tekstin, jokerimerkit ja säännölliset lausekkeet. **Etsi kaikki** luettelee jokaisen osuman **Hakutulokset**-paneelissa. F3 siirtyy seuraavaan osumaan.

## Nimeä uudelleen {#rename}

Vie kohdistin symbolin kohdalle ja valitse **Haku > Nimeä uudelleen** tai paina Ctrl+R, Ctrl+R. Tämä muuttaa symbolin kaikkialla ratkaisussa, toisin kuin etsi ja korvaa, joka vain vertaa tekstiä.

OpenDevelop 6.0.2:sta alkaen kirjoitat uuden nimen editorissa vanhan nimen päälle avautuvaan ruutuun. Ruudun alla ovat valinnat **Nimeä ylikuormitukset uudelleen** (näytetään jäsenille, kuten metodeille), **Sisällytä kommentit** ja **Sisällytä merkkijonot**; ne ovat aluksi pois päältä. Nimeä uudelleen painamalla Enter. Peruuta painamalla Escape tai napsauttamalla muualle. Jos nimeä ei voi käyttää, ruutu muuttuu punaiseksi, näyttää syyn ja pysyy auki. Aiemmat versiot kysyvät uuden nimen valintaikkunassa. .NETistä tai paketista tulevaa nimeä, kuten `Console`, ei voi nimetä uudelleen, ja tilarivi ilmoittaa siitä.

## Muotoilu {#formatting}

**Muokkaa > Muotoile** -valikko sisentää, muotoilee uudelleen ja kommentoi koodia, muuttaa kirjainkokoa, lajittelee rivejä ja muuntaa sarkaimet välilyönneiksi ja päinvastoin. Myös editorin pikavalikossa on komennot koodin kommentointiin, sisentämiseen ja uudelleenmuotoiluun.

**Muotoile uudelleen** (Ctrl+K, Ctrl+D) toimii myös projektitiedostoissa ja muissa XML-tiedostoissa. Se muotoilee valinnan tai koko tiedoston, jos mitään ei ole valittu. Se muuttaa vain merkintöjen välisiä tyhjiä merkkejä. Tiedosto, joka ei ole oikein muodostettua XML:ää, jää ennalleen, ja Virheet-paneeli kertoo syyn. Kokeilin koko tiedoston tapausta pikavalikosta `.xml`-tiedostossa macOS:ssä Apple-sirulla, en valintaa, projektitiedostoa enkä pikanäppäintä.

Editori voi tehdä tämän tallentaessasi. Valitse kohdassa **Työkalut > Asetukset > Tekstieditori > Käyttäytyminen** ryhmästä **Tallennus** asetus **Muotoile tiedosto Tallenna- ja Tallenna kaikki -toiminnoissa**. Sen viereinen asetus poistaa ja lajittelee `using`-direktiivit tallennettaessa. Molemmat ovat aluksi pois käytöstä. Kokeilin muotoilua C#-tiedostolla komennolla **Tiedosto > Tallenna**; `using`-asetusta en kokeillut.

### EditorConfig {#editorconfig}

Jos tiedoston kansiossa tai jossakin sen yläpuolisessa kansiossa on `.editorconfig`-tiedosto, editori ottaa siitä nämä asetukset:

- sisennystyylin, sisennyksen koon ja sarkaimen leveyden;
- `insert_final_newline`- ja `trim_trailing_whitespace`-asetukset tallennettaessa.

Tiedoston asetus voittaa saman asetuksen kohdassa **Työkalut > Asetukset**. Kun olet muuttanut `.editorconfig`-tiedostoa, valitse **Muokkaa > Muotoile > EditorConfig: Lataa uudelleen**. **Muokkaa > Muotoile > EditorConfig: Näytä voimassa olevat asetukset** näyttää, mikä koskee avointa tiedostoa.

## Suuret tiedostot {#large-files}

Yli 3 000 000 merkin tiedosto avautuu **Suuri tiedosto** -ilmoituksen kanssa. Ilmoituksen mukaan syntaksiväritys, haku, muokkaaminen ja täydennys näppäimillä Ctrl+Välilyönti toimivat yhä, kun taas semanttinen väritys, reaaliaikainen diagnostiikka, OpenLens, rivinsisäiset vihjeet, taittaminen ja kirjoittaessa tapahtuva täydennys ovat kyseisessä tiedostossa pois käytöstä. Tarkistin vain, että ilmoitus näkyy ja tiedostolla on syntaksiväritys.

## Suuret ratkaisut {#large-solutions}

Kun avaat ratkaisun, jossa on paljon projekteja, virheiden ja viittausmäärien näkyminen kestää hetken, varsinkin hitaalla tietokoneella. Täydennys ei odota niitä: OpenDevelop lopettaa laskemisen, kun se muodostaa luetteloa. Kehittäjät kokeilivat tätä OpenDevelopin omalla ratkaisulla Ubuntussa neljän suorittimen tietokoneella: täydennysluettelo tuli yhden tai kahden sekunnin kuluttua laskennan jatkuessa, ja virheet tulivat ja menivät 20 sekunnin sisällä.

## Kiinan, japanin tai korean kirjoittaminen {#typing-chinese-japanese-or-korean}

Syöttömenetelmällä macOS:ssä tai Linuxissa muodostettu teksti on alleviivattu, kunnes hyväksyt sen. Sen jälkeen yksi **Kumoa** poistaa koko tekstin. En kokeillut tätä.

## Tallentamattomat tiedostot {#unsaved-files}

OpenDevelop kysyy jokaisesta muutetusta tiedostosta, kun suljet sen, myös sellaisesta, joka ei kuulu mihinkään avoimeen ratkaisuun. Kokeilin tätä kahdella tekstitiedostolla IDE:n automaation kautta macOS:ssä: peruuttaminen piti IDE:n auki, ja tallentaminen kirjoitti molemmat tiedostot.

OpenDevelop myös kopioi tallentamattoman tekstin muutaman sekunnin välein. Kaatumisen tai sähkökatkon jälkeen seuraava käynnistys tarjoutuu palauttamaan sen. OpenDevelop 6.0.2:sta alkaen **Palauta** avaa myös ratkaisun tai kansion uudelleen ja sijoittaa sitten tekstin sen tiedostoihin.

## Taittaminen {#folding}

Supista lohko napsauttamalla sen vasemmalla puolella olevaa merkkiä. Ctrl+M, Ctrl+M tekee saman kohdistimen kohdalla olevalle lohkolle ja Ctrl+M, Ctrl+L kaikille lohkoille. **Muokkaa > Taittaminen > Näytä vain määritelmät** supistaa metodien rungot.

## Koodimallit {#code-templates}

Koodimalli on lyhyt sana, joka edustaa koodinpätkää. Lisää koodi kirjoittamalla sana ja painamalla Sarkain. Voit muuttaa malleja ja lisätä omia kohdassa **Työkalut > Asetukset > Koodaus > Koodimallit**.

## Näyttöasetukset {#display-options}

Kohdassa **Työkalut > Asetukset > Tekstieditori** ovat editorin sivut:

- **Yleiset**: rivinumerot, pienoiskartta, rivitys, taittaminen sekä viittausmäärät tyyppien ja jäsenten yläpuolella. Pienoiskartta näyttää koko tiedoston oikeassa reunassa tekstin ja pystyvierityspalkin välissä. Se on oletuksena pois käytöstä.
- **Merkinnät ja viivaimet**: välilyönnit, sarkaimet, nykyinen rivi, sarakeviivain, korostetut symbolit ja rivinsisäiset vihjeet.
- **Käyttäytyminen**: sarkaimet, sisennys ja hiiren rulla.

Fonteista ja väreistä kerrotaan sivulla [Fontit, värit ja teemat](appearance.md).

## Mitä kokeiltiin {#what-was-tried}

Version 6.0.0 testiversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta. Tarkistukset ovat tiedostossa `tests/check-features.py`.

C#-konsoliprojektissa:

- kolme rivinsisäistä vihjettä yllä olevassa kuvassa, muuttujan `area` korostetut käyttökohdat sekä kahden luokan ja `Main`-metodin taittaminen;
- parametriohje pilkun kirjoittamisen jälkeen (`double Square.Area(int scale, string label)`, aktiivisena parametrina `string label`) sekä `(`-merkin jälkeen kahden ylikuormituksen metodin kutsussa, jolloin molemmat luetteltiin;
- symboli `Square` komennossa **Siirry**;
- **Siirry toteutukseen** kohdasta `IShape.Area` kohtaan `Square.Area`, **Siirry tyypin määritelmään** muuttujasta sen luokkaan sekä **Etsi kutsujat** (yksi paikka löytyi);
- **Etsi kutsutut funktiot** metodille `Main`: löytyi kaksi paikkaa, `Calc.Add` ja `Calc`-luokan konstruktori; `Console.WriteLine` ei ollut luettelossa;
- pienoiskartta oli aluksi pois käytöstä ja näkyi, kun otin sen käyttöön.

Visual Basic -konsoliprojektissa: täydennys kohdan `name.` jälkeen luetteli 122 kohtaa, mukaan lukien `Chars`; osoitusvihje kohdalla `name` sanoi `(local variable) name As String`; hehkulamppu tarjosi riviltä 7 toimintoa, kuten **Poimi metodi**; ja koontivirhe `'Len' is not a member of 'String'` merkittiin myös editoriin. Visual Basicissa ei näkynyt rivinsisäisiä vihjeitä eikä korostettuja käyttökohtia.

HTML-kielipalvelimella (`vscode-langservers-extracted`, katso [HTML IntelliSense](html-intellisense.md)): linkit `other.html` ja `x.png` löytyivät, taittaminen toimi, elementin molemmat tagit korostuivat, osoitusvihje kohdalla `div` kuvasi elementin, **Format Document** sisensi sarkaimilla ja täydennysluettelo avautui, kun kirjoitettiin `<`. Palvelin ei tarjonnut pikakorjauksia: IDE vastasi, että se ei käsittele kooditoimintoja.

Ei kokeiltu: Ctrl+Vaihto+Välilyönti, rivinsisäisten vihjeiden ja korostusten poistaminen käytöstä, muut kielipalvelimet, Windows ja Linux. Automaatiolla ei voi painaa tätä pikanäppäintä eikä muuttaa näitä asetuksia, enkä käynyt ikkunoita läpi käsin. Hehkulampulla ei ole kehystä.
