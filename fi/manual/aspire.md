# Aspire

[Aspire](https://aspire.dev/) käynnistää joukon palveluita yhdestä C#-projektista, **AppHostista**. Aspire-apuohjelma luo tällaisia sovelluksia ja suorittaa niitä OpenDevelopista oman `aspire`-komentorivityökalusi avulla.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa.

## Mitä tarvitset {#what-you-need}

- **Aspire CLI:n**. Katso [asennusohje](https://aspire.dev/get-started/install-cli/). Käytin versiota 17.0.2.
- .NET SDK:n.
- Dockerin tai Podmanin vain säiliöissä toimiville resursseille, kuten Redis-välimuistille.

OpenDevelop etsii `aspire`-työkalua polusta, joka on asetettu kohdassa **Työkalut > Asetukset > Työkalut > Aspire**, sitten muuttujasta `OD_ASPIRE` ja sitten `PATH`-muuttujasta ja tavallisista asennuskansioista. CLI käyttää .NET SDK:ta, jonka valitsit kohdassa **Työkalut > Asetukset > .NET SDK**. Kansiossa, johon et luota, komentoja **Lisää Aspire-tuki**, **Suorita** ja **Lisää integraatio** ei suoriteta.

## Aloita Aspiren kanssa {#start-with-aspire}

**Uusi sovellus.** Valitse **Tiedosto > Uusi Aspire-sovellus...** tai samanniminen painike Aspire-ikkunassa. Anna kansio ja nimi. OpenDevelop luo Aspiren aloitusratkaisun (AppHostin, palvelujen oletusasetukset, verkkokäyttöliittymän ja API:n), avaa sen ja asettaa AppHostin käynnistysprojektiksi. Ensimmäisellä kerralla ladataan myös mallit.

**Olemassa oleva ratkaisu.** Valitse ratkaisun tai verkkoprojektin pikavalikosta **Lisää Aspire-tuki...** ja valitse projektit, jotka Aspire käynnistää. Ratkaisuun lisätään uusi AppHost-projekti, josta tulee käynnistysprojekti. Jos ratkaisussa on jo AppHost, projektit lisätään siihen. Palveluprojektejasi ei muuteta. Jos haluat yhdistää palvelun toiseen, käytä itse `WithReference`-kutsua AppHostin lähdekoodissa.

## Suorita F5:llä {#run-with-f5}

Kun AppHost on käynnistysprojekti, **F5** käynnistää AppHostin ja sen .NET-palvelut IDE:stä ilman `aspire`-komentoa. Säiliöt ja muut ohjelmat Aspire käynnistää yhä itse.

- Virheenkorjain liittyy ohjelman alusta alkaen jokaiseen palveluun, jossa on keskeytyskohta tai joka käyttää kirjastoa, jossa sellainen on. Se tekee virheenkorjausta AppHostille, jos AppHostissa on keskeytyskohta. Jos keskeytyskohtia ei ole, mitään ei korjata, ja Aspire-ikkuna kertoo tämän.
- Jos haluat tehdä virheenkorjauksen vain yhdelle projektille, napsauta sitä Aspire-ikkunassa hiiren kakkospainikkeella ja valitse **Tee tälle projektille virheenkorjaus F5:llä**.
- Kun useaa ohjelmaa korjataan, katso [Tee virheenkorjaus usealle ohjelmalle](debugging.md#debug-several-programs).
- **Ctrl+F5** suorittaa kaiken ilman virheenkorjainta. **Vaihto+F5** pysäyttää AppHostin ja jokaisen palvelun.
- Ratkaisun ulkopuolinen palvelu tai yksittäinen C#-tiedosto suoritetaan, mutta sille ei tehdä virheenkorjausta.
- Selain ei avaudu itsestään. Käytä Aspire-ikkunan toimintoa **Avaa Aspire-koontinäyttö**.
- AppHostin tuloste on Tuloste-paneelissa, luokassa **Aspire**. Jos teet virheenkorjauksen AppHostille, se on myös virheenkorjaustulosteessa koontinäytön kirjautumistokenin kanssa. Poista token ennen kuin jaat kyseisen tulosteen.

## Aspire-ikkuna {#the-aspire-window}

Avaa se valitsemalla **Työkalut > Aspire...**. Työkalurivin alla oleva rivi näyttää CLI:n version, AppHostin ja sen, onko se käynnissä.

| Painike tai valikkokohta | Mitä se tekee |
|---|---|
| **Suorita** | Suorittaa `aspire run` -komennon Terminaalissa. Luettelo näyttää sen jälkeen resurssit tiloineen, kuntoineen ja päätepisteineen. |
| **Pysäytä** | Pysäyttää AppHostin ja sen resurssit. |
| **Liitä virheenkorjain** | Liittyy valittuun .NET-projektiin. Keskeytyskohdat toimivat siitä lähtien, eivät ohjelman alusta. |
| **Seuraa valitun resurssin lokeja** | Avaa lokit sisältävän Terminaali-välilehden. |
| **Lisää integraatio** | Suorittaa `aspire add` -komennon Terminaalissa. |
| **Tarkista ympäristö** | Suorittaa `aspire doctor` -komennon ja näyttää tuloksen viestissä. |
| **Avaa Aspire-koontinäyttö** | Avaa koontinäytön selaimessasi. |

Resurssin pikavalikosta voi myös avata sen selaimessa sekä käynnistää, pysäyttää, käynnistää uudelleen tai koostaa sen uudelleen.

## HTTPS-kehitysvarmenne {#the-https-development-certificate}

**Suorita** ei koskaan muuta sitä, mihin tietokoneesi luottaa. Jos Terminaali ilmoittaa, ettei HTTPS-kehitysvarmenteeseen luoteta, ja haluat luottaa siihen, suorita tämä itse. Järjestelmä kysyy salasanaasi.

```bash
aspire certs trust
```

## Salaisuudet {#secrets}

Komento `aspire describe` tulostaa jokaisen resurssin koko ympäristön salaisuuksineen. Lue sen tuloste ennen kuin kopioit sen virheilmoitukseen.

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä Apple-sirulla, version 6.0.0 testiversiolla ja Aspire CLI 17.0.2:lla ilman säiliöiden suoritusympäristöä, IDE:n automaation kautta. Tarkistukset ovat tiedostossa `tests/check-aspire.py`.

- **Lisää Aspire-tuki** ratkaisuun, jossa on kaksi verkkoprojektia, **Suorita**, virheenkorjaimen liittäminen ja pysähtyminen keskeytyskohtaan sekä **Pysäytä**.
- **Tiedosto > Uusi Aspire-sovellus** suoritettuna komentona eikä hiirellä napsautettuna.
- **Seuraa lokeja** ja **Lisää integraatio** avasivat Terminaali-välilehtensä. En lukenut lokeja enkä lisännyt integraatiota.

Myöhemmällä testiversiolla kokeiltiin myös F5:tä niin, että kummassakin kahdesta palvelusta oli keskeytyskohta: molemmille tehtiin virheenkorjaus ja ne pysähtyivät riveilleen, ja **Pysäytä** lopetti ne. Muuta kohdasta [Suorita F5:llä](#run-with-f5) ei kokeiltu.

Ei kokeiltu: uuden sovelluksen painiketta, yksittäisen projektin valikkoa, koontinäytön ja päätepisteiden painikkeita, **Tarkista ympäristö** -komennon tulosta, yksittäisten resurssien käynnistämistä ja pysäyttämistä, asetussivua, säiliöissä olevia resursseja, Windowsia eikä Linuxia.
