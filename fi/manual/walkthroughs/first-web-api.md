<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Kirjoita verkko-API

Vastaa muiden ohjelmien pyyntöihin JSON-muodossa ja etsi pyynnön virheitä virheenkorjaimella.

Tämä on IDE:n opastus **Kirjoita verkko-API**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo verkko-API {#create}

Valitse "ASP.NET Core Web API", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Lisää osoite {#write}

Avaa Program.cs Projektit-paneelista ja lisää tämä rivi app.Run-rivin yläpuolelle:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Aaltosulkeissa oleva osa otetaan osoitteesta, ja palauttamastasi arvosta tulee JSONia.

## 3. Kokeile sitä {#run}

Paina F5. Terminaali-paneeli näyttää palvelimen osoitteen, esimerkiksi `http://localhost:5241`. Avaa se selaimessa niin, että lopussa on /hello/Ada. Vastauksessa on tervehdys ja kellonaika.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 4. Tutki pyyntöä virheenkorjaimella {#breakpoint}

Jätä ohjelma käyntiin. Napsauta rivilläsi sanaa new ja aseta siihen keskeytyskohta painamalla F7. Lataa osoite selaimessa uudelleen: ohjelma pysähtyy, ja Paikalliset muuttujat -paneeli näyttää nimen. F5 lähettää vastauksen.

## 5. Kuvaile API muille {#openapi}

Avaa selaimessa /openapi/v1.json, kun ohjelma on käynnissä. Tämä asiakirja luettelee kaikki osoitteet parametreineen, ja muut työkalut voivat lukea sitä. Tiedostossa, jonka pääte on .http, on esimerkkipyyntöjä.

Merkitse sitten tämä vaihe tehdyksi.

## Lue lisää {#read-more}

- [Web projects](../../../manual/web-projects.md)
