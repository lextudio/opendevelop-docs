<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Lue ja paranna koodia

Opi liikkumaan koodissa, nimeä metodi uudelleen kaikkialla ja anna editorin muuttaa koodia puolestasi.

Tämä on IDE:n opastus **Lue ja paranna koodia**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo ohjelma {#create}

Luo C#-konsoliohjelma ja korvaa tiedoston Program.cs teksti näillä riveillä:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Siirry määritelmään {#definition}

Pidä Ctrl painettuna ja napsauta Console-alkuisella rivillä sanaa Sum. Kohdistin siirtyy metodiin. F12 tekee saman.

Merkitse sitten tämä vaihe tehdyksi.

## 3. Etsi, missä jotakin käytetään {#references}

Vie kohdistin sanaan items ja paina Vaihto+F12. Hakutulokset-paneeli luettelee jokaisen käyttökohdan ratkaisussa. Kaksoisnapsautus vie sinne.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Nimeä metodi uudelleen {#rename}

Vie kohdistin sanaan Sum, paina Ctrl+R, Ctrl+R ja kirjoita Total. Myös kutsu muuttuu ratkaisun jokaisessa tiedostossa.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Käytä hehkulamppua {#bulb}

Vie kohdistin sanaan foreach. Hehkulamppu tulee näkyviin; napsauta sitä nähdäksesi, mitä editori voi muuttaa puolestasi, esimerkiksi muuntaa silmukan for-silmukaksi. Ctrl+Z kumoaa muutoksen.

Merkitse sitten tämä vaihe tehdyksi.

## 6. Siisti koodi {#format}

Poista välilyöntejä rivien alusta ja paina Ctrl+K, Ctrl+D. Editori palauttaa ne. Kohdassa Työkalut > Asetukset > Tekstieditori > Käyttäytyminen voit määrittää, että näin tehdään jokaisella tallennuksella.

Merkitse sitten tämä vaihe tehdyksi.

## Lue lisää {#read-more}

- [Koodin muokkaaminen](../editor.md)
