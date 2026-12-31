# Käännä monta tiedostoa yhdessä

Käännösprojekti kokoaa kaikki tekstejä sisältävät tiedostot yhdelle työalueelle. Näet kielen jokaisen tekstin yhdessä luettelossa tiedostoineen, ja samoja termejä käytetään kaikkialla. Itse OpenDevelop käännetään sellaisella. Yksittäisen tiedoston muokkaamisesta katso [Käännä .resx-tiedostoja](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Käännä OpenDevelopia {#translate-opendevelop}

1. Hae lähdekoodi: kloonaa `https://github.com/lextudio/OpenDevelop`.
2. Valitse **Tiedosto > Avaa > Projekti/ratkaisu** ja avaa siitä `translations/OpenDevelop.transproj`. OpenDevelopia ei tarvitse koostaa.
3. Välilehti luettelee kielet ja tiedostot sekä kunkin edistymisen. Jos se ei avaudu itsestään, napsauta projektia **Projektit**-paneelissa hiiren kakkospainikkeella ja valitse **Käännä**.
4. Valitse **Avaa** kielesi vierestä.
5. Tarkista nimesi luettelon yläpuolella ruudussa, jossa on henkilön kuva. Se tulee GitHub-tililtäsi, kun olet kirjautunut, tai muuten Git-asetuksistasi, ja voit kirjoittaa toisen. Se kirjoitetaan käännöstiedostoihin sen mukana, mitä käännät tai tarkistat, joten kuka tahansa voi lukea sen.
6. Valitse teksti ja lue alkuperäinen ja käännös luettelon alla olevista kahdesta suuresta ruudusta. Korjaa käännös, jos se on väärä. Paina sitten Ctrl+Enter tai valitse **Tarkistettu, seuraava**: se merkitsee tekstin tarkistetuksi ja siirtyy seuraavaan. Jätä teksti jollekulle muulle painamalla Ctrl+Vaihto+Enter tai valitsemalla **Ohita**.
7. Tallenna komennolla **Tiedosto > Tallenna kaikki**. Tämä kirjoittaa kielesi käännöstiedoston, kuten `translations/xliff/fr.xlf`.
8. Tee tästä tiedostosta commit Gitillä, ja `translations/OpenDevelop.tbx`-tiedostosta, jos muutit termejä, ja avaa pull request.

OpenDevelopin lukemat tiedostot tehdään käännöstiedostoista koonnin aikana, joten muuta muutettavaa ei ole. Englanninkieliset tekstit ovat tiedostossa `StringResources.resx` ja apuohjelmien `string-resources.json`-tiedostoissa.

Sinun ei tarvitse saada kieltä valmiiksi. Myös muutaman tarkistetun tekstin pull request auttaa. Kun avaat projektin uudelleen, Käännökset näyttää kielen, suodattimet ja tekstin, johon jäit.

### Jos et käytä Gitiä {#if-you-do-not-use-git}

*Ei vielä kokeiltu: projektin avaaminen puretusta ZIP-tiedostosta IDE:ssä. Sen koostaminen näin toimi.*

Suosittelemme Gitiä ja pull requestia: näemme tarkasti, mitä muutit, ja nimesi on historiassa. Jos et käytä Gitiä, voit lähettää tiedoston sen sijaan:

1. Vaiheen 1 sijaan lataa [lähdekoodi ZIP-tiedostona](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) ja pura se.
2. Tee vaiheet 2–7.
3. Laita kielesi käännöstiedosto ZIP-tiedostoon. GitHub ei hyväksy `.xlf`-tiedostoja sellaisinaan.
4. Liitä ZIP-tiedosto kommenttiin [kielesi issuessa](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) ja kerro, minä päivänä latasit lähdekoodin. Lisäämme muutoksesi puolestasi.

Lähetä tiedosto pian lähdekoodin lataamisen jälkeen. Mitä kauemmin odotat, sitä useampi teksti on sillä välin muuttunut.

## Etsi työstettävää {#find-what-to-work-on}

- **Aloita tästä** näyttää vain tekstit, joita käyttäjät näkevät eniten, kuten päävalikon ja Aloitussivun. Se on hyvä ensimmäinen kierros.
- **Piilota tarkistetut** jättää valmiit pois. Se toimii yhdessä muiden suodattimien kanssa.
- Ensimmäinen ruutu näyttää vain osan teksteistä, kuten ne, joilta puuttuu käännös tai joissa on ongelma.
- Ensimmäisen ruudun **Tarkistamaton** näyttää käännökset, joita kukaan ei ole vielä tarkistanut.
- Toinen ruutu näyttää vain yhden tiedoston tekstit.
- **Reference language** näyttää toisen kielen alkuperäisen vieressä.

## Katso, sopiiko käännös {#see-whether-a-translation-fits}

Lyhyen tekstin voi usein kääntää monella tavalla. Luettelon alla näet, mikä auttaa päättämään:

- **Where it appears** nimeää tekstin paikat ohjelmassa, enintään kolme.
- Valikon teksti näytetään valikossaan ympärillä olevien kohtien käännösten kanssa. Pikakirjain, joka on valikossa useammin kuin kerran, merkitään. Siirry kohdan tekstiin napsauttamalla sitä.
- Kaavio näyttää toisiinsa liittyvät tekstit: ne, joilla on sama tai samankaltainen alkuperäinen, sama termi tai sama alue. Osoita korttia nähdäksesi, miten se liittyy, ja siirry sinne napsauttamalla sitä. Työkalurivin nuoli palaa takaisin. Painike **Näytä kaaviona** vaihtaa kaavion ja luettelon välillä.

Osa, jolla ei ole tekstille mitään näytettävää, on piilotettu. Työkalurivin painike **Valitun merkinnän tiedot** piilottaa sen kokonaan ja näyttää sen uudelleen.

Joissakin teksteissä on pikakirjain, kuten `&Open`, tai paikkamerkki, kuten `{0}`. Pidä hiirtä alkuperäisen tai käännöksen ruudun päällä, niin näet, mitä niille pitää tehdä.

## Katso, kuka käänsi tekstin ja kuka tarkisti sen {#see-who-translated-a-text-and-who-checked-it}

Sarake **Tila** näyttää, kuinka pitkälle kukin teksti on edennyt ja siten mitä on tehtävä:

| Tila | Mitä tehdä |
|---|---|
| **Kääntämättä** | Kirjoita käännös. |
| **Vahvistamatta** | Vertaa käännöstä alkuperäiseen ja korjaa se, esimerkiksi koska alkuperäinen teksti on muuttunut. |
| **Tarkistettava** | Lue käännös ja korjaa se tarvittaessa. |
| **Osittain tarkistettu** | Sama. Teksti tuli pull requestin mukana, ja ihminen tarkisti siitä vain osan. |
| **Tarkistettu** | Ei mitään. Jos muutat käännöstä, se on tarkistettava uudelleen. |

Paina neljän ensimmäisen jälkeen Ctrl+Enter. Lajittele luettelo napsauttamalla otsikkoa **Tila**, niin työtä vaativat tekstit ovat ensimmäisinä.

Pidä hiirtä tilan päällä nähdäksesi nämä vaiheet pienenä kaaviona. Se merkitsee nykyisen vaiheen ja nimeää, kuka käänsi ja kuka tarkisti tekstin, siltä osin kuin se tiedetään, sekä mitä seuraavaksi tehdään.

Työkalurivin **Näytä kaikki sarakkeet** näyttää erillisissä sarakkeissa, mitä käännöstiedosto tallentaa. Kaksi niistä kertoo, kuinka paljon käännökseen voi luottaa:

| Sarake | Mitä se kertoo |
|---|---|
| **Alkuperä** | Kuka käännöksen teki: henkilön nimi tai tekoälytyökalun nimi. **Tuntematon** tarkoittaa, ettei mikään osoita, kuka sen teki. Tekoälytyökalu, jonka mallia ei tiedetä, nimetään sellaisena. |
| **Tarkistus** | Onko ihminen tarkistanut sen: **Tarkistamaton**, **Osittain tarkistettu** tai **Tarkistettu** tarkistajan nimen kanssa. |

Tekoälyn tekemä käännös nimetään aina sellaiseksi. Se pysyy yleensä tilassa **Tarkistettava**, kunnes ihminen on lukenut ja merkinnyt sen.

Poikkeus: jotkin tekstit ovat **Tarkistettu** ilman tarkistajan nimeä. Ne ovat samat kuin Microsoftin käännös samalle asetukselle, komennolle tai ominaisuudelle, ja valitun tekstin huomautuksessa on linkki siihen.

Kun alkuperäinen teksti muuttuu, sen käännös on tarkistettava uudelleen.

## Työskentele käännöstiedostojen kanssa {#work-with-the-translation-files}

Kääntäjät työskentelevät yhden tiedoston parissa kutakin kieltä kohti, kuten `xliff/fr.xlf` projektin kansiossa. Siinä ovat ohjelman kaikkien tiedostojen tekstit sekä se, mihin nuo tiedostot eivät pysty: alkuperä, tarkistus ja huomautukset. Ohjelma ei lue sitä. Se lukee omia `.resx`- ja `string-resources.json`-tiedostojaan, jotka kirjoitetaan käännöstiedostosta.

OpenDevelopin omassa projektissa koonti kirjoittaa ne, ja säilössä ovat vain käännöstiedostot. Jos lisäät OpenDevelopiin englanninkielisen tekstin, napsauta projektia **Projektit**-paneelissa hiiren kakkospainikkeella, valitse **Päivitä käännöstiedostot** ja tee muuttuneista `.xlf`-tiedostoista commit sen mukana.

Käännöstiedostot ovat XLIFF 2.1 -muotoisia, vakiomuotoa, joten myös XLIFF 2.1:tä lukeva käännöstyökalu voi muokata niitä. Näin muutetun tekstin alkuperä on **Tuntematon**, ja se lasketaan **Tarkistamattomaksi**, kunnes joku merkitsee sen Käännökset-työkalussa.

## Käytä samoja termejä {#use-the-same-terms}

Termit ovat oikealla. Jokaisella on ensisijainen käännös, ja sillä voi olla muita sallittuja käännöksiä, sanan muotoja ja käännöksiä, joita ei saa käyttää.

- Näe tekstin termit valitsemalla se.
- Valitse termi ja sitten suodatinpainike nähdäksesi kaikki sitä käyttävät tekstit. Luettelo kertoo myös, kuinka moni niistä ei noudata termiä.
- Kun muutat termin ensisijaista käännöstä, Käännökset luettelee tekstit, joissa on vanha, ja uuden tekstin sen vieressä. Poista valinta niiltä, jotka haluat jättää ennalleen, ja valitse **Korvaa valitut**.
- Päätteitä käyttävässä kielessä, kuten venäjässä tai suomessa, anna sanamuodoksi se sanan osa, joka ei koskaan muutu.

Termit ovat TBX-tiedostossa, vakiomuodossa, jota muutkin käännöstyökalut lukevat. Tuontipainike ottaa toisesta TBX-tiedostosta ne termit, joita tekstisi käyttävät.

## Tee projekti omalle sovelluksellesi {#make-a-project-for-your-own-app}

Valitse **Tiedosto > Uusi > Ratkaisu** ja sitten **Translation Project**. `.transproj`-tiedosto nimeää käännettävät tiedostot:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Se nimeää tiedostot, joissa ovat alkuperäiset tekstit. Käännökset, kuten `Text.fr.resx` tiedostolle `Text.resx`, löydetään nimiensä perusteella, ja puuttuva tiedosto tehdään sen ensimmäisen käännöksen myötä. `<Languages>` luettelee kielet, kuten `de;fr`. Kun se on tyhjä, projektilla on ne kielet, jotka sen tiedostoilla on.

`<XliffFolder>` nimeää käännöstiedostojen kansion. Uudessa projektissa se on. Lisää tämä rivi vanhemman projektin `<PropertyGroup>`-elementtiin:

```xml
<XliffFolder>xliff</XliffFolder>
```

Ilman sitä projektilla ei ole käännöstiedostoja, eikä Käännökset näytä, kuka käänsi ja kuka tarkisti tekstin.

### Pidä molemmat tiedostolajit samoina {#keep-both-kinds-of-files-the-same}

Mallista luodussa projektissa vie säilöön käännöstiedostot ja ohjelman tiedostot. Kielen tallentaminen Käännökset-työkalussa kirjoittaa molemmat. Tehdäksesi sen käsin napsauta projektia **Projektit**-paneelissa hiiren kakkospainikkeella:

- **Päivitä käännöstiedostot** ottaa mukaan tekstit, jotka on lisätty, muutettu tai poistettu ohjelman tiedostoissa, esimerkiksi kun olet hakenut uusia committeja.
- **Kirjoita ohjelman tiedostot** kirjoittaa ohjelman tiedostot käännöstiedostoista, esimerkiksi kun olet muokannut `.xlf`-tiedostoa toisella työkalulla.

Jos käännöstä on muutettu molemmissa paikoissa, ohjelman tiedoston teksti säilytetään ja se on tarkistettava uudelleen. Toinen on tekstin huomautuksessa.

### Säilytä vain käännöstiedostot {#keep-only-the-translation-files}

[LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk)-paketin kanssa koonti tekee muiden kielten `.resx`-tiedostot, kuten OpenDevelopin omassa projektissa. Säilössä ovat silloin vain `.xlf`-tiedostot. Paketti on esiversio. **Translation Project** -malli ei käytä sitä, joten muuta projektia käsin:

1. Jos ohjelmassasi on jo käännöksiä, valitse ensin **Päivitä käännöstiedostot**, jotta `.xlf`-tiedostoissa on ne kaikki. Tee `.xlf`-tiedostoista commit ja poista sitten muiden kielten vanhat tiedostot, kuten `Texts.fr.resx`. Jos ne jäävät, ohjelman koonti pysähtyy virheeseen MSB3577, koska jokainen kieli on siinä kahdesti.
2. Nimeä SDK ja sen versio `.transproj`-tiedoston ensimmäisellä rivillä ja luettele kielet. Tämä esimerkki on `translations`-kansiossa ohjelman `App`-kansion vieressä:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` on kansio, jonka alla ovat kaikki alkuperäisiä tekstejä sisältävät tiedostot.
3. Lisää tämä kohde (target) ohjelman projektitiedostoon. `Link`-kohdan kansio on se, jossa alkuperäinen `.resx`-tiedosto on:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Koosta ohjelma ja tarkista, että se näyttää käännökset. Koonti kirjoittaa muiden kielten tiedostot käännösprojektin kansion `obj/culture`-hakemiston alle.

OpenDevelopissa on SDK mukana. `dotnet build` hakee sen nuget.orgista ja tarvitsee .NET 10:n tai uudemman.

### Käytä toisen projektin termejä {#use-the-terms-of-another-project}

Laajennuksen tulisi käyttää samoja sanoja kuin ohjelma, jota se laajentaa. SDK:n avulla sen käännösprojekti voi viitata ohjelman käännösprojektiin:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Toisen projektin termit pätevät myös täällä. Niitä voi muuttaa vain siellä.
- Termi kuuluu vain yhteen projektiin. Jos sana on molemmissa luetteloissa, koonti pysähtyy virheeseen LXTR005, joka nimeää sen. Poista se omasta luettelostasi.
- Ilman `<Languages>`-elementtiä projektilla on toisen projektin kielet.
- Toisen projektin tekstit pysyvät siellä. Niitä ei koosteta eikä lasketa täällä.

Tämä vaatii SDK:n version 0.1.0-preview.12.1 tai uudemman.
