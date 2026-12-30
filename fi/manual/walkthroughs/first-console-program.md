<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Ensimmäinen konsoliohjelmasi

Kirjoita peli, jossa arvataan luku, pelaa sitä ja katso sen sisään.

Tämä on IDE:n opastus **Ensimmäinen konsoliohjelmasi**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo konsoliohjelma {#create}

Valitse "Console App", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Kirjoita peli {#write}

Avaa Program.cs Projektit-paneelista ja korvaa sen teksti näillä riveillä:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Luku väliltä 1–10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Liian pieni" : guess > secret ? "Liian suuri" : "Oikein!");
}
```

## 3. Suorita ohjelma {#run}

Paina F5. Ohjelma kysyy lukua Terminaali-paneelissa. Napsauta sitä, kirjoita luku ja paina Enter, kunnes luku on oikea.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 4. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia sen rivin vasemmalla puolella, jossa on int.TryParse, ja paina F5. Ohjelma pysähtyy tälle riville. Vie osoitin kohtaan secret, niin tiedät luvun ennen arvaamista. F5 jatkaa, F10 siirtyy seuraavalle riville.

## Lue lisää {#read-more}

- [Ensimmäinen projektisi](../first-project.md)
- [Virheenkorjaus](../debugging.md)
