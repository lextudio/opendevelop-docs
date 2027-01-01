# Asetukset-ikkuna

**Työkalut > Asetukset** avaa ikkunan, jossa ovat OpenDevelopin asetukset. Vasemmalla oleva puu luettelee sivut luokkiin ryhmiteltyinä, ja valitsemasi sivu näkyy oikealla. Tässä käyttöohjeessa **Työkalut > Asetukset > Tekstieditori > Yleiset** tarkoittaa: avaa ikkuna, valitse **Tekstieditori** ja sitten **Yleiset**.

Näkyvät sivut riippuvat järjestelmästäsi ja asennetuista [apuohjelmista](addins.md). Esimerkiksi **macOS Window** on vain macOS:ssä.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Tutustu OpenDevelopiin](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Yleiset {#general}

| Sivu | Mitä sillä asetetaan |
|---|---|
| **Käyttöliittymän kieli** | Valikkojen ja ikkunoiden kieli. Versiosta 6.0.1 alkaen jokaisella kielellä on luettelossa oma nimensä. Versiosta 6.0.2 alkaen sama valinta on [valikkorivin painikkeessa](installation.md#language-of-the-ide). |
| **Ulkoasu** | Visuaalinen tyyli, tilarivi ja työkalurivit sekä asiakirjavälilehtien paikka. |
| **IDE-teema** | Ikkunoiden vaalea, tumma tai sininen teema. Katso [Fontit, värit ja teemat](appearance.md). |
| **Näppäimistö** | Pikanäppäimet ja versiosta 6.0.1 alkaen näppäinkaavio. Katso [Pikanäppäimet](shortcuts.md). |
| **Projektit ja ratkaisut** | Miten projektit koostetaan. Katso [Koostaminen](building.md#build-options). |
| **.NET SDK** | SDK, joka koostaa projektisi, tekee niiden virheenkorjauksen ja testaa ne. Katso [OpenDevelopin asentaminen](installation.md#choose-the-net-sdk). |
| **Lataus/tallennus** | Käyttäjätietojen lataus, IDE:n ulkopuolella tehtyjen muutosten havaitseminen, tiedostojen oletuskoodaus ja se, meneekö poistettu tiedosto [roskakoriin](projects.md#delete). |
| **Tulosteikkuna** | **Tuloste**-paneelin muoto, rivitys ja fontti. |
| **Tehtäväluettelo** | Kommenttitunnisteet, joita **Tehtäväluettelo**-paneeli kerää. |
| **Päivitykset** | Uudempien versioiden tarkistaminen. Katso [OpenDevelopin asentaminen](installation.md#updates). |

Uusi **Käyttöliittymän kieli** tulee ilman uudelleenkäynnistystä käyttöön valikkorivillä, paneelien otsikoissa, tilarivillä, kokoonpanoselaimessa ja **Keskustelu**-paneelissa. Vaihdoin kieltä englannin, yksinkertaistetun kiinan ja japanin välillä macOS:ssä. Muutama teksti säilyttää vanhan kielen, kunnes käynnistät uudelleen, kuten tilarivillä jo näkyvä rajoitetun tilan viesti ja **Yksikkötestit**-paneelin yhteissumma.

**macOS Window** ja **Terminaali** kuvataan sivulla [Fontit, värit ja teemat](appearance.md). Luokassa on myös **Esikatseluominaisuudet**.

## Koodaus {#coding}

**Koodin luonti**, **Muokkaa vakioylätunnisteita** ja **Koodimallit**. Mallit kuvataan sivulla [Koodin muokkaaminen](editor.md#code-templates).

## Tekstieditori {#text-editor}

**Koodin täydennys**, **Yleiset**, **Merkinnät ja viivaimet** ja **Käyttäytyminen** kuvataan sivulla [Koodin muokkaaminen](editor.md#display-options). **Syntaksiteema** ja **Korostus** kuvataan sivulla [Fontit, värit ja teemat](appearance.md). Luokassa ovat myös **Fontit ja värit**, **XML-asetukset**, **XML-skeemat** ja **WPF-editori**.

## Työkalut {#tools}

**iOS-allekirjoitus**, **Android-allekirjoitus** ja **Windows-allekirjoitus** säilyttävät tiimisi, avaimesi ja varmenteesi. Katso [Julkaise ohjelma](publishing.md#signing) ja [Allekirjoita iOS-sovellus](ios-apps.md#sign-the-app).

**Ulkoiset työkalut** luettelee ohjelmat, jotka käynnistät OpenDevelopista. **Palveluviittaukset** asettaa palveluviittauksia luovan työkalun polun. **Yksikkötestit** sisältää [Yksikkötestit-paneelin](unit-testing.md) asetukset.

## Pakettien hallinta {#package-management}

**Yleiset** ja **Pakettilähteet**. Katso [Koostaminen](building.md#packages).

## Apuohjelmat {#addins}

**Yleiset** ja **Luotetut säilöt**. Katso [Apuohjelmat](addins.md).

## Virheenkorjaus {#debugging}

**Yleiset** voi ottaa Hot Reload -muutokset käyttöön aina, kun tallennat; katso [Virheenkorjaus](debugging.md#change-code-while-it-runs). Luokassa on myös **Symbolit**.

## Suunnittelijat ja versionhallinta {#designers-and-version-control}

**Windows Forms -suunnittelu** sisältää sivut **Yleiset**, **Ruudukon asetukset** ja **Lokalisointimalli**. **Suunnittelupinta** sisältää WPF-suunnittelijan asetukset ja **Git AddIn** Git-komentojen asetukset. Katso [Visuaaliset suunnittelijat](designers.md) ja [Git](git.md).
