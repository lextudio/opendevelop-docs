---
description: Tee .NET-ohjelman virheenkorjaus OpenDevelopissa. Keskeytyskohdat, askellus, muuttujat, tarkkailulausekkeet, prosessiin liittyminen ja käynnistysprofiilit pikanäppäimineen.
---

# Virheenkorjaus

Tällä sivulla käytetään pientä ohjelmaa. Jos haluat seurata mukana, luo konsolisovellus sivun [Ensimmäinen projektisi](first-project.md) ohjeilla ja korvaa tiedoston `Program.cs` sisältö:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Opi C#](walkthroughs/learn-csharp.md), [Ensimmäinen konsoliohjelmasi](walkthroughs/first-console-program.md), [Kirjoita TypeScript-ohjelma](walkthroughs/first-node-program.md), [Edistynyt virheenkorjaus](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Pysähdy riville {#stop-at-a-line}

1. Napsauta marginaalia rivin `total += i;` vasemmalla puolella, tai vie kohdistin riville ja paina F9. Punainen merkki osoittaa keskeytyskohdan.
2. Paina F5. Ohjelma käynnistyy ja pysähtyy, ennen kuin se suorittaa kyseisen rivin.
3. Katso **Paikalliset muuttujat** -paneelia: `total` on 0 ja `i` on 1.
   ![Ohjelma on pysähtynyt keskeytyskohtaan, ja paneeli näyttää muuttujat](../../manual/images/debugging.png)

4. Suorita rivi painamalla F10. Muuttujan `total` arvoksi tulee 1.
5. Paina F5, niin ohjelma jatkaa, kunnes se tulee taas keskeytyskohtaan, tai lopeta ohjelma painamalla Vaihto+F5.

## Komennot {#commands}

| Mitä haluat tehdä | Komento | Pikanäppäin |
|---|---|---|
| Käynnistä virheenkorjaimessa | **Virheenkorjaus > Suorita** | F5 |
| Käynnistä ilman virheenkorjainta | **Virheenkorjaus > Suorita ilman virheenkorjausta** | Ctrl+F5 (macOS:ssä Alt+F5) |
| Aseta tai poista keskeytyskohta | **Virheenkorjaus > Lisää tai poista keskeytyskohta** | F9 |
| Suorita rivi | **Virheenkorjaus > Askella yli** | F10 |
| Siirry metodiin, jota rivi kutsuu | **Virheenkorjaus > Askella sisään** | F11 |
| Suorita metodi loppuun ja pysähdy sen kutsujaan | **Virheenkorjaus > Askella ulos** | Vaihto+F11 |
| Suorita seuraavaan keskeytyskohtaan | **Virheenkorjaus > Jatka virheenkorjausta** | F5 |
| Pysäytä käynnissä oleva ohjelma siihen, missä se on | **Virheenkorjaus > Keskeytä** | |
| Lopeta ohjelma | **Virheenkorjaus > Pysäytä prosessi** | Vaihto+F5 |
| Lopeta virheenkorjaus ja anna ohjelman jatkaa | **Virheenkorjaus > Irrota** | |

Kun ohjelma on pysähtynyt, editorin pikavalikossa ovat myös komennot **Suorita kohdistimeen asti** ja **Aseta nykyinen lause**.

Versiosta 6.0.1 alkaen Ctrl+F10 (macOS:ssä Cmd+F10) suorittaa ohjelman kohdistimen riville virheenkorjauksen aikana. Versiosta 6.0.1 alkaen myös omissa ikkunoissaan olevat asiakirjat ja välilehtiryhmät pysyvät paikoillaan, kun virheenkorjaus alkaa tai päättyy, ja näppäimistö palaa asiakirjaan.

## Keskeytyskohdat, jotka tekevät enemmän {#breakpoints-that-do-more}

Napsauta keskeytyskohtaa hiiren kakkospainikkeella ja muuta, milloin se pysäyttää ohjelman:

- **Ehdollinen**: vain, jos lauseke on tosi, esimerkiksi `i == 2`.
- **Osumamäärä**: vasta, kun ohjelma on tullut riville tietyn monta kertaa. Kirjoita `5`, `>=5` tai `%3`, joka tarkoittaa joka kolmatta kertaa.
- **Loki**: älä pysähdy, vaan kirjoita viesti tulosteeseen.

**Keskeytyskohdat**-paneeli luettelee kaikki keskeytyskohdat. Siellä voit poistaa keskeytyskohdan käytöstä menettämättä sitä.

## Tutki ohjelmaa {#look-at-the-program}

Nämä paneelit ovat valikossa **Näytä > Virheenkorjaus**:

| Paneeli | Mitä se näyttää |
|---|---|
| **Paikalliset muuttujat** | Nykyisen metodin muuttujat |
| **Tarkkailu** | Antamasi lausekkeet |
| **Kutsupino** | Kutsut, jotka johtivat nykyiselle riville; siirry kutsuun kaksoisnapsauttamalla sitä |
| **Säikeet** | Ohjelman säikeet |
| **Konsoli** | Laskee kirjoittamasi lausekkeen arvon |
| **Ladatut moduulit** | Ladatut kokoonpanot |

## Valitse, mitä F5 käynnistää {#choose-what-f5-starts}

F5 käynnistää käynnistysprojektin, jonka asetat valitsemalla **Projekti > Aseta käynnistysprojektiksi**. Virheenkorjauksen työkalurivin luettelossa ovat projektin tiedoston `Properties/launchSettings.json` profiilit, joissa asetetaan argumentit, ympäristömuuttujat ja URL-osoitteet. Jos projektilla on useita kohdealustoja, luettelo määrää myös, mikä niistä suoritetaan.

Kansiolle, jonka [avaat ilman ratkaisua](projects.md#open-a-folder), voi tehdä virheenkorjauksen kansion tiedoston `.vscode/launch.json` avulla. Kokeilin yhtä `node`-määritystä: työkalurivin **Suorita**-painike käynnisti ohjelman sen argumenteilla (`args`), ja ohjelma pysähtyi keskeytyskohtaan. Tämä vaatii Node.js:n. Muita määritystyyppejä ei ole kokeiltu.

## Tee virheenkorjaus jo käynnissä olevalle ohjelmalle {#debug-something-that-already-runs}

**Virheenkorjaus > Liity prosessiin** yhdistää virheenkorjaimen käynnissä olevaan .NET-ohjelmaan. **Virheenkorjaus > Suorita ohjelmatiedosto virheenkorjaimessa** käynnistää ohjelman, joka ei kuulu ratkaisuun. Voit liittyä prosessiin myös silloin, kun teet jo virheenkorjausta toiselle ohjelmalle.

Lopeta virheenkorjaus jollakin näistä:

| Komento | Ohjelma, johon liityit | Ohjelma, jonka OpenDevelop käynnisti |
|---|---|---|
| **Virheenkorjaus > Pysäytä prosessi** | Jatkaa | Päättyy |
| **Virheenkorjaus > Irrota** | Jatkaa | Jatkaa |

Molemmat vaikuttavat kaikkiin ohjelmiin, joille teet virheenkorjausta. Ohjelma, johon liityit, jatkaa myös, kun suljet OpenDevelopin. Kokeilin näitä kahta komentoa macOS:ssä konsolisovelluksilla, en Windowsissa tai Linuxissa, enkä kokeillut OpenDevelopin sulkemista.

**Virheenkorjaus > Liity uudelleen prosessiin** liittää virheenkorjaimen uudelleen viimeisimpään ohjelmaan, myös silloin, kun ohjelma on välillä käynnistetty uudelleen. Kokeilin tätä konsolisovelluksella macOS:ssä.

## Tee virheenkorjaus usealle ohjelmalle {#debug-several-programs}

Virheenkorjain voi käsitellä useaa ohjelmaa yhtä aikaa, esimerkiksi useaa [käynnistysprojektia](projects.md#the-startup-project), [Aspire](aspire.md)-sovelluksen palveluita tai prosessia, johon liityt kesken virheenkorjauksen. Kun yksi ohjelma pysähtyy, myös muut keskeytetään, ja **Jatka** jatkaa niitä kaikkia. Jos haluat muiden jatkavan, poista valinta **Keskeytä kaikki ohjelmat, kun yksi niistä pysähtyy** kohdassa **Työkalut > Asetukset > Virheenkorjaus**. En kokeillut tätä keskeytystä.

Virheenkorjaimen paneelit, **Jatka** ja askelluskomennot seuraavat yhtä ohjelmaa. Valitse ohjelma virheenkorjauksen työkalurivin prosessiluettelosta tai kaksoisnapsauta sitä **Prosessit**-ikkunassa. Jos toinen ohjelma pysähtyy, kun tutkit jo pysähtynyttä ohjelmaa, IDE näyttää sen, kun olet jatkanut.

**Pysäytä** lopettaa kaikkien ohjelmien virheenkorjauksen. Ne ohjelmat, joihin liityit, jatkavat.

Kokeilin kahta käynnistysprojektia ja kahta Aspire-sovelluksen palvelua macOS:ssä Apple-sirulla IDE:n automaation kautta: molemmat ohjelmat näkyivät luettelossa, kummankin pystyi valitsemaan, ja **Pysäytä** lopetti ne. Liityin myös toiseen ohjelmaan: **Pysäytä** lopetti käynnistetyn ohjelman, ja se, johon olin liittynyt, jatkoi. En kokeillut tilannetta, jossa toinen ohjelma pysähtyy, kun tutkit yhtä.

## Astu paketin sisään {#step-into-a-package}

Virheenkorjain voi avata NuGet-paketin lähdekoodin SourceLinkin kautta, kun pakettiin on tallennettu lähdekoodin sijainti. Lähdekoodi ladataan, kun astut paketin sisään tai valitset jonkin sen kehyksistä. En ole kokeillut tätä.

## Tee virheenkorjaus koodille, jolla ei ole lähdekoodia {#decompiled-code}

Voit tehdä kirjastolle virheenkorjauksen ilman sen lähdekoodia. OpenDevelop takaisinkääntää sen C#:ksi.

1. Keskeytä ohjelma esimerkiksi keskeytyskohtaan.
2. **Kutsupino**-ikkunasta puuttuvat kirjastojen kehykset. Napsauta ikkunaa hiiren kakkospainikkeella ja valitse **Näytä ulkoinen koodi**. Takaisinkäännetty kehys, johon ohjelma pysähtyi, on aina luettelossa.
3. Kaksoisnapsauta kirjaston kehystä. Takaisinkäännetty tiedosto avautuu suoritettavan lauseen kohdalta.
4. Aseta tiedostoon keskeytyskohtia, katso paikallisia muuttujia tai askella.

Välilehdessä on lukko ja nimen perässä **[käänteiskäännetty]**, ja kirjasto ilmestyy **Projektit**-paneeliin. Voit lukea koodia mutta et muuttaa sitä. Ohjelma pysähtyy keskeytyskohtiin myös, kun käynnistät sen uudelleen. Jos virheenkorjain löytää kirjaston alkuperäiset symbolit ja lähdekoodin, se näyttää ne eikä takaisinkäännä.

Voit myös napsauttaa kirjastoa **Ladatut moduulit**-ikkunassa hiiren kakkospainikkeella ja valita **Avaa takaisinkäännetty koodi**. Katso [Lue kokoonpanoa ilman sen lähdekoodia](assemblies.md).

**Askella sisään** siirtyy kirjaston koodiin vain, kun **Käytä askelluksessa Just My Code -ominaisuutta** on poissa käytöstä kohdassa **Työkalut > Asetukset > Virheenkorjaus**. Se on oletuksena käytössä, ja silloin **Askella sisään** pysyy omassa koodissasi. Kun asetus on poissa käytöstä, virheenkorjain pysähtyy myös .NETin pieniin apumetodeihin; **Askella ulos** tuo sinut takaisin.

Suuren kirjaston ensimmäinen käyttö vie aikaa: .NETin ydinkirjastoon kului tietokoneessani 20–25 sekuntia ja hitaassa virtuaalikoneessa yli kaksi minuuttia. Tilarivi näyttää edistymisen, ja **Peruuta** lopettaa sen. Koodi ei silloin ole käytettävissä, ennen kuin aloitat virheenkorjauksen uudelleen.

Jos koodia ei avaudu:

- **Takaisinkäännä symboliton koodi virheenkorjauksen aikana** voi olla poissa käytöstä kohdassa **Työkalut > Asetukset > Takaisinkääntäjä**. Tilarivi kertoo silloin siitä.
- Joissakin kirjastoissa ei ole virheenkorjaushakemiston merkintää, eikä OpenDevelop voi luoda niille symboleja. **Tuloste**-paneeli kertoo siitä.

Kokeilin tätä macOS:ssä ja Linuxissa, ja kehittäjät kokeilivat sitä Windowsissa, .NETin kirjastoilla ja Newtonsoft.Jsonilla.

## Tee C#:n ja C++:n virheenkorjaus yhdessä {#native-code}

Windows x64:ssä yksi virheenkorjausistunto voi kattaa C#-ohjelman ja sen kutsumat C++-kirjastot.

1. Koosta C++-kirjasto virheenkorjaustietojen kanssa ja säilytä sen `.pdb`-tiedosto.
2. Avaa C#-projektin asetukset valitsemalla **Projekti > Projektin asetukset**. Valitse **Virheenkorjaus**-sivulla **Tee virheenkorjaus myös natiivikoodille (C++, Windows x64)**. Asetus on oletuksena poissa käytöstä.
3. Aseta keskeytyskohtia `.cs`- ja `.cpp`-tiedostoihin ja paina F5.

**Kutsupino**-ikkuna näyttää sitten molempien kielten kutsut yhdessä luettelossa. C++-funktioiden paikalliset muuttujat ja parametrit näkyvät rakenteineen, ja **Askella sisään**, **Askella yli** ja **Askella ulos** siirtyvät C#:sta C++:aan ja takaisin.

Asetus on projektin ominaisuus `EnableUnmanagedDebugging`. Jos haluat ottaa sen käyttöön vain yhdessä käynnistysprofiilissa, kirjoita tämä tiedostoon `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Mitä se ei tee:

- Se toimii vain Windows x64:ssä. Muissa järjestelmissä virheenkorjaus koskee vain C#-koodia.
- Se on tarkoitettu ohjelmille, jotka käynnistät painamalla F5, ei komennolle **Liity prosessiin**.
- Voit katsoa C++-muuttujien arvoja mutta et muuttaa niitä. Tarkkailulauseke voi nimetä vain muuttujia, jäseniä ja alkioita, kuten `a.b->c[1]`.
- C++-koodin keskeytyskohdalla ei voi olla ehtoa.
- Hot Reload on poissa käytöstä. **Virheenkorjaus**-tuloste kertoo siitä.
- Ohjelma päättyy, kun lopetat virheenkorjauksen. Et voi irrottaa virheenkorjainta siitä.
- C++-koodilla, jolla ei ole symboleja, ei ole lähdekoodia, johon pysähtyä.

C++/CLI-kirjastot, jotka koostetaan valitsimella `/clr`, eivät tarvitse tätä asetusta: niiden hallitulle koodille tehdään virheenkorjaus kuten C#:lle.

Kehittäjät kokeilivat tätä IDE:ssä Windows x64:ssä version 6.0.0 testiversiolla ja sen mukana tulevalla virheenkorjaimella. Minä en ole kokeillut sitä.

Jos haluat avata ja koostaa myös C++-kirjaston OpenDevelopissa, katso [C++-projektit](cpp-projects.md).

## Muuta koodia ohjelman ollessa käynnissä {#change-code-while-it-runs}

**Virheenkorjaus > Käynnistä Hot Reload** käynnistää ohjelman Hot Reloadin kanssa, jos projektin tyyppi tukee sitä. Muokkaa koodia ja valitse sitten **Virheenkorjaus > Ota Hot Reload -muutokset käyttöön**. Kohdassa **Työkalut > Asetukset > Virheenkorjaus > Yleiset** voit määrittää, että muutokset otetaan käyttöön aina, kun tallennat. Hot Reload on poissa käytöstä, kun [teet virheenkorjausta myös C++-koodille](#native-code).

C#:n Hot Reload toimii myös komennon **Virheenkorjaus > Liity prosessiin** jälkeen, jos ohjelma käynnistettiin ympäristömuuttujalla `DOTNET_MODIFIABLE_ASSEMBLIES=debug` ja se on projektisi tulostekansiossa oleva koontiversio. Kokeilin tätä macOS:ssä konsolisovelluksella: tallentamaton muutos otettiin käyttöön. Linuxissa sitä ei ole suoritettu. Jos ohjelma ei voi ottaa muutoksia vastaan esimerkiksi siksi, että muuttuja puuttuu, **Virheenkorjaus**-tulosteessa on rivi, jonka alussa on ”No Hot Reload:” ja joka kertoo syyn. Konttien osalta katso [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Lisää ikkunoita ja komentoja {#more-debugger-windows}

Kokeilin tätä osaa version 6.0.0 testiversiolla macOS:ssä Apple-sirulla, pienellä konsolisovelluksella ja IDE:n automaation kautta. Se, mitä en kokeillut, on merkitty. Projektin omat testit näille ominaisuuksille suoritetaan Windowsissa ja macOS:ssä. Linuxissa tarkistetaan vain perusvirheenkorjaus.

**Lisää ikkunoita.** **Automaattiset**, **Rinnakkaiset pinot**, **Muisti**, **Rekisterit** ja **Konekielinen koodi** ovat uusia. **Pikatarkkailu** (Vaihto+F9) laskee lausekkeen arvon ja seuraa sitä askelluksen aikana. **Säikeet**-ikkunassa voit jäädyttää säikeitä, vaihtaa säiettä ja merkitä lipulla säikeet, jotka haluat löytää uudelleen; lippuja en kokeillut.

- **Tehtävät** luettelee ohjelman keskeneräiset tehtävät: `async`-metodit, jotka odottavat `await`-kohdassa, ja tehtävät, joita jokin säie suorittaa. **Rinnakkaiset pinot** -ikkunan yläreunan luettelosta voit vaihtaa säikeiden ja tehtävien välillä.
- **Rinnakkainen tarkkailu** näyttää lausekkeidesi arvot nykyisen metodin jokaisessa kutsussa kaikissa säikeissä.
- **Pinojäljityksen selain** ottaa vastaan pinojäljityksen, jonka liität esimerkiksi lokista. Kaksoisnapsauta riviä, niin siirryt sen koodiin avoimessa ratkaisussa. Toisen tietokoneen polku yhdistetään tiedoston nimen perusteella.
- **Live-visuaalipuu** ja **Live-ominaisuusselain** näyttävät käynnissä olevan WPF-ohjelman elementit ja niiden ominaisuudet. Käynnistä ohjelma Hot Reloadin kanssa. Kun valitset **Valitse elementti**, voit napsauttaa ohjelmassa elementtiä ja löytää sen puusta, ja voit muuttaa siellä paikallista arvoa. Kun ohjelma on keskeytetty, ikkunat eivät näytä mitään uutta. En kokeillut näitä kahta.

  Versiosta 6.0.1 alkaen, kun viet osoittimen käynnissä olevan ohjelman otsikkorivin Hot Reload -merkin päälle, siinä näkyy kaksi painiketta niitä varten. **Live-visuaalipuu** tuo IDE:n etualalle kyseisen ikkunan kanssa, ja **Valitse elementti** aloittaa tai lopettaa elementin poimimisen.

**Rekisterit**-ikkunassa ovat myös vektorirekisterit ja liukulukujen ohjausrekisterit: `V0`–`V31` ARM64:ssä ja `XMM0`–`XMM15` x64:ssä. 32-bittisellä x86-ohjelmalla niitä ei ole. Ne näkyvät vain, kun kutsupinon ylin kehys on valittuna. Vektorirekisterin työkaluvihje näyttää sen arvon double-, float- ja kokonaislukuina. Näin rekisterit `V0`–`V31` macOS:ssä Apple-sirulla; x64:ää ei ole kokeiltu.

**Konsoliohjelmat terminaalissa.** Konsoliohjelma, jolle teet virheenkorjausta, suoritetaan **Terminaali**-paneelissa, jossa voit kirjoittaa sen syötteen. Paneeli pysyy edessä virheenkorjauksen ajan ja ohjelman päätyttyä. Jos haluat tulosteen sen sijaan **Virheenkorjaus**-tulosteeseen, poista käytöstä **Suorita konsoliohjelmat Terminaali-ikkunassa, joka ottaa vastaan niiden syötteen** kohdassa **Työkalut > Asetukset > Virheenkorjaus**. Jos ohjelmaa ei voitu käynnistää, edessä näkyy **Virheenkorjaus**-tuloste, jossa kerrotaan syy. En kokeillut ohjelmaa, jota ei voi käynnistää.

macOS- ja Linux-järjestelmissä myös ilman virheenkorjausta (Ctrl+F5, macOS:ssä Alt+F5) käynnistetty konsoliohjelma suoritetaan **Terminaali**-paneelissa saman asetuksen mukaan. Windowsissa sillä on edelleen oma konsoli-ikkuna. **Pysäytä prosessi** (Vaihto+F5) ei ole käytettävissä tällaiselle ohjelmalle: paina Ctrl+C sen välilehdessä tai sulje välilehti.

**Muuta arvoa.** Anna paikalliselle muuttujalle uusi arvo **Paikalliset muuttujat** -ikkunassa. Voit muuttaa siellä myös laajennetun arvon jäseniä ja taulukon alkioita. Niiden muuttamista **Tarkkailu**-ikkunassa, **Pikatarkkailu**-ikkunassa ja työkaluvihjeessä ei ole kokeiltu.

**Etsi arvo.** Ikkunoissa **Paikalliset muuttujat**, **Automaattiset** ja **Tarkkailu** on hakupalkki, joka etsii nimeä, arvoa tai tyyppiä myös laajennettujen arvojen sisältä. Se on piilossa, kunnes tarvitset sitä: paina paneelissa Ctrl+F (macOS:ssä Cmd+F), tai napsauta rivien vierestä hiiren kakkospainikkeella ja valitse **Etsi**. Esc sulkee hakupalkin ja näyttää taas kaikki arvot. Arvon pikavalikon **Näytä arvot heksadesimaalina** muuttaa kaikkien lukujen esitystavan.

**Kokoelmat.** Luettelon tai taulukon visualisoija näyttää jokaisen kohteen omalla rivillään ja jokaisen jäsenen omassa sarakkeessaan. Voit suodattaa ja lajitella rivejä ja viedä ne CSV-tiedostoon. En kokeillut tätä.

**Keskeytyskohdat, jotka tekevät enemmän.** Napsauta keskeytyskohtaa hiiren kakkospainikkeella. Valitse **Väliaikainen**, jos haluat, että se poistetaan sen pysäytettyä ohjelman, **Suodatin**, jos haluat rajata sen säikeeseen tai prosessiin, tai **Odota**, jos sen pitää odottaa toista keskeytyskohtaa. Anna keskeytyskohdille **Tunnisteet**, niin voit ryhmitellä ne **Keskeytyskohdat**-ikkunassa. Ryhmän valintaruutu ottaa kaikki sen keskeytyskohdat käyttöön tai poistaa ne käytöstä. **Vie keskeytyskohdat** tallentaa ne tiedostoon, ja **Tuo keskeytyskohdat** lukee ne takaisin. En kokeillut kohtia **Suodatin** ja **Odota**.

**Liiku ohjelmassa.** **Pakota suoritus kohdistimeen** jatkaa kohdistimen riville ja ohittaa matkalla olevat keskeytyskohdat. **Näytä seuraava lause** palaa seuraavaksi suoritettavaan lauseeseen, kun olet katsonut muuta koodia. **Virheenkorjaus**-työkalurivi luettelee säikeet ja pinokehykset, kun ohjelma on keskeytetty. Kokeilin näistä kolmesta vain ensimmäistä.

**Toinen esiintymä.** Projektin pikavalikon **Virheenkorjaus > Käynnistä uusi esiintymä** käynnistää projektin uudelleen niiden ohjelmien rinnalle, joille teet jo virheenkorjausta.

**Lähdegeneraattorit.** Generaattori- tai analysaattoriprojekti, jolla on `DebugRoslynComponent`-käynnistysprofiili, käynnistyy painamalla F5, ja sen keskeytyskohdat pysäyttävät ohjelman. En kokeillut tätä.

**Keskeytyskohdat ja askellus.** Funktion keskeytyskohta pysäyttää ohjelman metodiin sen nimen perusteella: **Virheenkorjaus > Uusi funktion keskeytyskohta**. Tilannevedospiste tallentaa muuttujat **Tilannekuvat**-ikkunaan pysäyttämättä ohjelmaa. **Virheenkorjaus > Askella tiettyyn kutsuun** luettelee rivin kutsut, ja valitset niistä sen, johon haluat astua. **Run to Click** näyttää rivin vieressä nuolen, kun ohjelma on keskeytetty, ja napsautus jatkaa suoritusta kyseiselle riville. Asetusta, joka pitää muut säikeet keskeytettyinä askelluksen aikana, ei ole kokeiltu.

**Editorissa.** Kun ohjelma on keskeytetty, muuttujien arvot näkyvät pienissä värillisissä kuplissa niitä käyttävien rivien perässä: siniharmaa on arvo, oranssi on arvo, joka on muuttunut edellisen pysähdyksen jälkeen, ja vaaleanvihreä on askeleeseen kulunut aika. Arvo, joka ei mahdu editorin leveyteen, lyhennetään tai jätetään pois, joten leveämpi editori näyttää enemmän. Jos et halua nähdä arvoja, poista valinta **Näytä muuttujien arvot rivien lopussa virheenkorjauksen aikana** kohdassa **Työkalut > Asetukset > Virheenkorjaus**.

PerfTips-vihjeet näyttävät, kuinka kauan askel kesti, ja tietovihjeen voi kiinnittää riviinsä. JSON-merkkijonoille on visualisoija, joka näyttää ne puuna. HTML:n ja kuvien visualisoijia ei ole kokeiltu.

**Poikkeukset.** Kun poikkeus pysäyttää ohjelman, rivin alla oleva kortti näyttää sen tyypin ja viestin erillisen kehotteen sijaan.

**Kirjastot.** Virheenkorjain etsii kirjaston alkuperäisiä symboleja symbolikansioistasi ja, kun otat sen käyttöön, symbolipalvelimilta. Se näyttää ensisijaisesti alkuperäisen lähdekoodin ja turvautuu vasta sitten [takaisinkääntämiseen](#decompiled-code). Kokeilin tätä Newtonsoft.Jsonilla. Myös PDB-tiedostoon upotettu lähdekoodi näytetään; sitä ei ole kokeiltu.

**Muistivedokset.** **Virheenkorjaus > Avaa muistivedos virheenkorjaimessa** avaa vedostiedoston, josta voit lukea säikeet, pinot ja muuttujat. Vedoksen on oltava samasta käyttöjärjestelmästä ja arkkitehtuurista kuin IDE. Avasin vedoksen, jonka .NET-suoritusympäristö kirjoitti ohjelman kaatuessa (`DOTNET_DbgEnableMiniDump=1`), ja toisen, jonka tallensin keskeytyskohdassa valitsemalla **Virheenkorjaus > Tallenna vedos nimellä**.

**Just My Code.** Asetus kohdassa **Työkalut > Asetukset > Virheenkorjaus** on aluksi käytössä. Kun se on poissa käytöstä, **Askella sisään** siirtyy [kirjastoihin](#decompiled-code).

## Jos ohjelma ei pysähdy keskeytyskohtaan {#if-a-breakpoint-is-not-hit}

- Koosta Debug-kokoonpano. Release-koodi on optimoitu, joten riviä ei ehkä enää ole erillisenä.
- Koosta uudelleen, jos koodi on muuttunut edellisen koonnin jälkeen.
