<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Ensimmäinen verkkosivusi

Kirjoita pieni verkkopalvelin ja avaa sen sivu selaimessa.

Tämä on IDE:n opastus **Ensimmäinen verkkosivusi**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo verkkoprojekti {#create}

Valitse "ASP.NET Core Empty", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Kirjoita sivu {#write}

Avaa Program.cs Projektit-paneelista. Korvaa rivi, jossa on app.MapGet, tällä:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Suorita ohjelma {#run}

Paina F5. Verkkopalvelin käynnistyy, ja sivusi avautuu selaimessa.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 4. Lisää toinen osoite {#address}

Pysäytä ohjelma painamalla Vaihto+F5 ja lisää tämä rivi app.Run-rivin yläpuolelle:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Paina uudelleen F5 ja lisää selaimen osoitteen loppuun /time. Joka kerta kun lataat sivun, se näyttää uuden kellonajan. Merkitse sitten tämä vaihe tehdyksi.

## Lue lisää {#read-more}

- [Web projects](../../../manual/web-projects.md)
