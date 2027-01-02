# Azure Functions

Azure Functions -apuohjelma luo Azure Functions -projekteja Azure Functions Core Toolsilla (`func`), lisää funktioita, suorittaa niitä tietokoneellasi ja käynnistää Azurite-tallennusemulaattorin. Kaikki toimii paikallisesti: et tarvitse Azure-tiliä, eikä Azureen oteta mitään käyttöön.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa.

## Mitä tarvitset ensin {#what-you-need-first}

- [Azure Functions Core Toolsin](https://learn.microsoft.com/azure/azure-functions/functions-run-local), version 4. Apuohjelma luo projekteja eristetylle työntekijämallille .NET 8:lla, .NET 9:llä tai .NET 10:llä.
- [.NET SDK:n](dotnet-sdks.md) valitsemallesi kehykselle.
- Ajastin-, jono- ja blob-funktioiden, jotka vaativat tallennusyhteyden, suorittamiseen [Azuriten](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), esimerkiksi komennolla `npm install -g azurite`. HTTP-funktiot eivät tarvitse sitä.

## Kerro OpenDevelopille, missä työkalut ovat {#tell-opendevelop-where-the-tools-are}

Jos `func` tai Azurite on asennettu paikkaan, josta apuohjelma ei etsi, valitse se kohdassa **Työkalut > Asetukset > Työkalut > Azure Functions**. Kukin ruutu näyttää, mitä automaattinen haku löytää; jätä se tyhjäksi, niin sitä käytetään. Valitsemaasi tiedostoa käytetään yksinään: jos sitä ei ole, Azure Functions -ikkuna kertoo sen.

## Luo projekti {#create-a-project}

1. Valitse **Työkalut > Azure Functions...**. Tilarivi näyttää, mitkä `func`-työkalusta, .NET SDK:sta ja Azuritesta löytyivät.
2. Valitse **Uusi projekti...** ja täytä lomake: kansio, johon projekti luodaan (valitse se **Selaa...**-painikkeella), projektin nimi, kohdekehys (`net8.0`, `net9.0` tai `net10.0`) ja ensimmäisen funktion käynnistinmalli. Valitse **OK**.
3. Odota. Oikea `func init` ja `func new` kestivät kumpikin noin 30 sekuntia Apple-sirun Macilla. Ikkunan alarivillä lukee "Created" ja projektin kansio, kun se on valmis.
4. Avaa uusi `.csproj` valitsemalla **Tiedosto > Avaa > Ratkaisu**.

**Uusi funktio...** lisää funktion avoimen ratkaisun projektiin, jossa on `host.json`.

## Suorita se {#run-it}

Valitse **Suorita (func start)**. Se käynnistää `func start` -komennon **Terminaali**-paneelissa projektin kansiossa ja vaatii luotetun kansion. Terminaali luettelee funktiot ja niiden osoitteet; HTTP-funktio vastaa osoitteessa `http://localhost:7071/api/<name>`.

**Käynnistä Azurite** suorittaa Azuriten terminaalissa, ja sen tiedot ovat OpenDevelopin paikallisessa sovellustietokansiossa. **Käytä Azurite-tallennustilaa** asettaa `AzureWebJobsStorage`-arvoksi `UseDevelopmentStorage=true` projektin tiedostossa `local.settings.json`. Komennolla `func init` tehdyssä projektissa on jo tämä arvo, joten tämä on tarkoitettu projekteille, jotka osoittavat muualle.

## Mitä kokeiltiin {#what-was-tried}

Koko polku käytiin läpi OpenDevelop 6.0:lla macOS:ssä Core Tools 4.17.0:lla ja .NET 11 SDK:lla IDE:tä ohjaavalla testillä: **Uusi projekti...** teki .NET 10 -projektin, jossa oli HTTP-funktio, projekti avattiin, **Uusi funktio...** lisäsi ajastinfunktion, **Käytä Azurite-tallennustilaa** säilytti asetuksen ja **Suorita (func start)** käynnisti projektin terminaalissa, jossa se vastasi osoitteeseen `http://localhost:7071/api/Function1` tekstillä "Welcome to Azure Functions!". Tähän kului noin kolme ja puoli minuuttia. Toisella kerralla Azuriten kanssa tehtiin projekti, jossa oli ajastinfunktio, Azurite käynnistettiin komennolla **Käynnistä Azurite** ja projekti suoritettiin; isäntä ilmoitti olevansa käynnissä. Kolmannella kerralla tehtiin projekti, jossa oli jonofunktio, sen jonoon laitettiin viesti, projekti suoritettiin, ja funktio otti viestin jonosta. Ilman Azuritea samanlainen projekti pysähtyy käynnistyksessä virheeseen "Connection refused" portissa 10000. Muita malleja kokeiltiin vain käsin IDE:n ulkopuolella, eikä Windowsia ja Linuxia kokeiltu.
