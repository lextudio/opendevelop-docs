# Google Cloud

Google Cloud -apuohjelma näyttää Google Cloudin komentorivityökalun (`gcloud`) tilan, luettelee Cloud Run -palvelusi ja niiden lokit ja ottaa projektin käyttöön Cloud Runissa. Se on `gcloud`-työkalun käyttöliittymä: se ei sisällä sitä eikä koskaan kysy eikä tallenna salasanaa tai tokenia.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa.

## Mitä tarvitset ensin {#what-you-need-first}

- [Google Cloud CLI:n](https://cloud.google.com/sdk/docs/install). Apuohjelma etsii `gcloud`-työkalua `PATH`-muuttujasta ja tavallisista asennuskansioista.
- Google Cloud -projektin, jossa laskutus on käytössä, jotta palveluja voi luetella tai ottaa käyttöön. Cloud Run on maksullinen palvelu, vaikka käyttö pysyisi ilmaisen kiintiön rajoissa.
- Käyttöönottoa varten **Cloud Run Admin API:n** otettuna käyttöön kyseisessä projektissa sekä projektin, jonka olet avannut luotettuna kansiona.

## Kerro OpenDevelopille, missä gcloud on {#tell-opendevelop-where-gcloud-is}

Jos `gcloud` on asennettu paikkaan, josta apuohjelma ei etsi, valitse se kohdassa **Työkalut > Asetukset > Työkalut > Google Cloud**. Sivu näyttää, mitä automaattinen haku löytää. Jätä ruutu tyhjäksi, niin sitä käytetään. Valitsemaasi tiedostoa käytetään yksinään: jos sitä ei ole, Google Cloud -ikkuna kertoo sen eikä käytä toista `gcloud`-työkalua.

## Tarkastele palvelujasi {#look-at-your-services}

OpenDevelop 6.0.2:ssa ja sitä vanhemmissa ikkuna voi näyttää vanhan vihjeen, kun avaat sen ensimmäisen kerran. OpenDevelop 6.0.3 korjaa tämän.

1. Valitse **Työkalut > Google Cloud...**. Ikkuna näyttää `gcloud`-version, tilin, projektin, alueen ja sen, ovatko Application Default Credentials olemassa.
2. Jos tiliä ei ole, valitse **Kirjaudu sisään (gcloud)...**. Se suorittaa komennon `gcloud auth login` **Terminaali**-paneelissa, ja kirjaudut selaimessa `gcloud`-työkalun pyytämällä tavalla.
3. Luettelo näyttää projektin Cloud Run -palvelut. Valitse palvelu nähdäksesi sen URL-osoitteen, valmiuden ja viimeisimmän version, tulosta sen viimeisimmät lokirivit **Tuloste**-ikkunaan komennolla **Lokit** tai kopioi osoite komennolla **Kopioi URL**.

Kun `gcloud` ilmoittaa virheestä, kuten puuttuvasta käyttöoikeudesta tai käyttöön ottamattomasta API:sta, ikkuna näyttää sen viestin alaosassa.

## Ota projekti käyttöön {#deploy-a-project}

Valitse projekti **Projektit**-paneelissa ja valitse **Työkalut > Deploy to Cloud Run...**. Apuohjelma kysyy palvelun nimen ja alueen, näyttää täsmällisen `gcloud run deploy` -komennon ja suorittaa sen **Terminaali**-paneelissa, kun olet vahvistanut. Vastaa siellä `gcloud`-työkalun omiin kysymyksiin, kuten siihen, sallitaanko todentamattomat pyynnöt. Apuohjelma ei näe tulosta: valitse sen jälkeen **Päivitä** Google Cloud -ikkunassa.

Lisäksi on **Cloud Run Web** -projektimalli minimaaliselle ASP.NET Core -rajapinnalle, joka kuuntelee Cloud Runin antamaa porttia.

## Mitä kokeiltiin {#what-was-tried}

Ikkunaa, palveluluetteloa, lokeja ja virheriviä kokeiltiin OpenDevelop 6.0:lla macOS:ssä `gcloud`-työkalun korvikkeella, joka antaa kiinteät vastaukset. `gcloud` 596.0.0:n oikean tulosteen jäsennys tarkistettiin oikealla `gcloud`-työkalulla, joka oli kirjautunut projektiin, ja oikea Cloud Run -palvelu luetteloitiin ja sen lokit luettiin samoilla komennoilla. **Deploy to Cloud Run...** -komentoa ei suoritettu Google Cloudia vastaan IDE:stä. Windowsia ja Linuxia ei kokeiltu.
