<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Edistynyt virheenkorjaus

Ehdot, lokipisteet, poikkeukset, säikeet, Hot Reload ja muuta.

Tämä on IDE:n opastus **Edistynyt virheenkorjaus**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Valmistele ohjelma {#prepare}

Luo C#-konsoliohjelma ja korvaa tiedoston Program.cs teksti näillä riveillä:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Pysähdy vain, kun sillä on väliä {#condition}

Aseta keskeytyskohta napsauttamalla marginaalia total += Square(i) -rivin vasemmalla puolella ja napsauta sitten sitä hiiren kakkospainikkeella. Valitse "Ehdollinen", kirjoita i == 50 ja paina F5. Ohjelma pysähtyy vain 50. kierroksella.

## 3. Tarkastele ja muuta arvoja {#inspect}

Vie kohdistin sanaan total ja paina Vaihto+F9. Pikatarkkailu näyttää sen arvon ja laskee myös lausekkeita, kuten total / i. Paikalliset muuttujat -paneelissa (Näytä > Virheenkorjaus > Paikalliset muuttujat) voit antaa i:lle toisen arvon, jolla ohjelma jatkaa.

## 4. Askella sinne, minne haluat {#step}

F11 siirtyy Square-metodiin, Vaihto+F11 palaa sieltä ja F10 ohittaa kutsun. Napsauta riviä hiiren kakkospainikkeella ja valitse "Suorita kohdistimeen asti" päästäksesi sinne kerralla tai "Aseta nykyinen lause" jatkaaksesi sieltä suorittamatta välissä olevia rivejä.

## 5. Kirjoita tulosteeseen pysähtymisen sijaan {#log}

Napsauta keskeytyskohtaa hiiren kakkospainikkeella, tyhjennä ehto, valitse "Loki" ja kirjoita tämä teksti:

```text
{i}: {total}
```

Paina F5. Ohjelma ei pysähdy, ja Tuloste-paneeli näyttää jokaisen kierroksen arvot.

## 6. Pysähdy poikkeuksiin {#exceptions}

Virheenkorjain pysähtyy poikkeukseen, jota kukaan ei käsittele, ja näyttää kortin, jossa on sen tyyppi ja viesti. Jos haluat pysähtyä myös käsiteltyihin, ota käyttöön "Keskeytä käsitellyissä poikkeuksissa" kohdassa Työkalut > Asetukset > Virheenkorjaus. "Valitse poikkeukset" määrää, mihin niistä.

## 7. Tarkastele säikeitä ja tehtäviä {#threads}

Kun ohjelma on keskeytetty, Näytä > Virheenkorjaus sisältää paneelit tähän: Rinnakkaiset pinot piirtää kaikkien säikeiden kutsut yhteen kuvaan, Tehtävät luettelee keskeneräiset asynkroniset työt ja Säikeet antaa vaihtaa säikeeseen tai jäädyttää sen.

## 8. Muuta koodia ohjelman ollessa käynnissä {#hot-reload}

Lopeta ohjelma ja korvaa Square-metodin yläpuolella olevat rivit näillä:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Paina F5. Muuta sitten n \* n muotoon n + n ja valitse Virheenkorjaus > Ota Hot Reload -muutokset käyttöön. Käynnissä oleva ohjelma tulostaa uuden tuloksen.

## 9. Tutki jo käynnissä olevaa ohjelmaa virheenkorjaimella {#attach}

Virheenkorjaus > Liity prosessiin yhdistää käynnissä olevaan .NET-ohjelmaan, ja "Irrota" antaa sen jatkaa. Virheenkorjaus > Tallenna vedos nimellä säilyttää keskeytetyn ohjelman tilan tiedostoon, jonka "Avaa muistivedos virheenkorjaimessa" avaa myöhemmin.

## 10. Jatka tästä {#more}

Käyttöohje kuvaa virheenkorjaimen kaikki ikkunat ja komennot.

[Avaa käyttöohje](../debugging.md)
