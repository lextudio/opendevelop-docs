<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Kokeile C#:ää heti

Suorita yksittäisiä C#-rivejä ilman projektia ja lähetä koodia tiedostosta.

Tämä on IDE:n opastus **Kokeile C#:ää heti**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Avaa C# Interactive {#open}

C# Interactive avautuu Terminaali-paneeliin ja suorittaa jokaisen rivin sitä mukaa kuin annat sen.

Painike IDE:ssä: **C# Interactive**

## 2. Katso arvoja {#values}

Kirjoita nämä rivit ja paina jokaisen jälkeen Enter:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

Toinen rivi näyttää 55. Kun lopussa ei ole puolipistettä, C# Interactive näyttää rivin arvon.

Merkitse sitten tämä vaihe tehdyksi.

## 3. Kirjoita funktio {#function}

Kirjoita nämä rivit. Keskeneräinen syöte jatkuu seuraavalla rivillä:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Viimeinen rivi näyttää "cba". Määrittelemäsi asiat ovat käytettävissä seuraavilla riveillä.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Lähetä koodia tiedostosta {#send}

Avaa C#-tiedosto, valitse muutama rivi ja paina Alt+Enter. C# Interactive suorittaa ne. Se ei tunne projektin muita tiedostoja eikä paketteja.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Tunne komennot {#commands}

\#help luettelee komennot, #reset unohtaa kaiken, Sarkain täydentää nimen, Alt+Ylänuoli tuo takaisin aiemman syötteen, ja Ctrl+C pysäyttää liian kauan kestävän koodin.

Merkitse sitten tämä vaihe tehdyksi.

## Lue lisää {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
