# Koostaminen

## Koontikomennot {#build-commands}

| Mitä haluat tehdä | Komento | Pikanäppäin |
|---|---|---|
| Käännä muuttunut | **Koosta > Koosta ratkaisu** | Ctrl+Vaihto+B (macOS:ssä Cmd+Vaihto+B) |
| Käännä kaikki uudelleen | **Koosta > Koosta ratkaisu uudelleen** | Alt+F8 (macOS:ssä Option+F8) |
| Poista koontituloste | **Koosta > Tyhjennä ratkaisu** | |
| Pysäytä käynnissä oleva koonti | **Koosta > Keskeytä koonti** | |

**Keskeytä koonti** lopettaa `dotnet build` -komennon ja kaiken, mitä se käynnisti. En ole kokeillut komentoa tätä sivua varten.

Kun projekti on valittuna, **Koosta**-valikossa on myös vain kyseistä projektia koskevat komennot: Ctrl+B (macOS:ssä Cmd+B) koostaa sen ja Alt+F9 (macOS:ssä Option+F9) koostaa sen uudelleen.

Koonti käyttää MSBuildia .NET SDK:sta, joka on valittu kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**. Jos projektin kohteena on .NET-versio, jota tämä SDK ei tue, valitse toinen. Windowsissa voit sen sijaan koostaa Visual Studion MSBuildilla; katso [Build Tools Windowsissa](installation.md#build-tools).

## Kokoonpanot {#configurations}

Ratkaisussa on tavallisesti Debug-kokoonpano, joka sopii parhaiten virheiden löytämiseen, ja Release-kokoonpano, joka on optimoitu. Valitse kokoonpano kohdasta **Koosta > Aseta konfiguraatio** ja ympäristö kohdasta **Koosta > Aseta alusta**. Lisää tai muuta niitä valitsemalla **Koosta > Muokkaa konfiguraatioita/alustoja**.

## Virheet ja tuloste {#errors-and-output}

**Virheluettelo**-paneeli luettelee virheet, varoitukset ja viestit. Siirry koodiin kaksoisnapsauttamalla kohtaa. **Tuloste**-paneelissa on koonnin koko teksti; valitse **Koosta**-luokka, jos siinä näkyy jotakin muuta. Jos paneeli ei ole näkyvissä, avaa se valitsemalla **Näytä > Virheluettelo** tai **Näytä > Tuloste**.

![Virheluettelo-paneeli näyttää virheen tiedostossa Program.cs](../../manual/images/error-list.png)

## Paketit {#packages}

**Projekti > Hallitse paketteja** etsii, asentaa, päivittää ja poistaa NuGet-paketteja. Se näyttää myös, mitkä paketit ovat vanhentuneita tai sisältävät tunnettuja haavoittuvuuksia. **Projekti > Palauta paketit** lataa paketit, joihin projekti jo viittaa; koonti tekee tämän tarvittaessa.

Pakettien lähteet määritetään kohdassa **Työkalut > Asetukset > Pakettien hallinta > Pakettilähteet**. Vaiheet ovat sivulla [NuGet-paketit](packages.md).

## Koontiasetukset {#build-options}

**Työkalut > Asetukset > Yleiset > Projektit ja ratkaisut** määrää,

- montako projektia koostetaan yhtä aikaa;
- kuinka yksityiskohtaisesti koonti kirjoittaa **Tuloste**-paneeliin;
- mitä koostetaan ennen ohjelman käynnistymistä;
- pysähtyykö koonti ensimmäiseen epäonnistuvaan projektiin.

Ratkaisussa voi olla projekteja, joita OpenDevelop ei voinut ladata. Koontitulosteen loppu nimeää ne, koska niitä ei koostettu.

### Projektin asetukset {#project-options}

Yksittäisen projektin asetukset ovat kohdassa **Projekti > Projektin asetukset**. Kaksi sen sivuista:

- **Kääntäminen** C#- ja F#-projekteille: kääntäjän asetukset, kuten ehdolliset symbolit ja optimointi. F#:ssa lisäksi häntäkutsut, kieliversio, nullable-viittaustyypit ja muut valitsimet.
- **Kokoonpanon tiedot** C#-projekteille: ohjelmatiedoston otsikko, yritys, tekijänoikeus, versiot ja muut tiedot. Jos projekti säilyttää nämä arvot lähdekoodissaan, sivu kertoo siitä eikä muuta mitään.

Kaikki sivut näyttävät arvot, joita koonti todella käyttää, myös tiedostosta `Directory.Build.props` tulevat. Tallentaminen kirjoittaa vain sen, mitä muutit. En ole vielä kokeillut näitä sivuja.

## Jos koonti ei käynnisty {#if-a-build-does-not-start}

Rajoitetussa tilassa olevaa ratkaisua ei voi koostaa. Valitse **Työkalut > Työtilan luottamus**, jos haluat luottaa sen kansioon.
