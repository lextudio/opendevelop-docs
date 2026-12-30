<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Les og forbedre kode

Finn fram i koden, gi en metode nytt navn overalt og la redigeringsprogrammet endre kode for deg.

Dette er gjennomgangen **Les og forbedre kode** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Opprett et program {#create}

Opprett et konsollprogram i C# og erstatt teksten i Program.cs med disse linjene:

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

## 2. Gå til definisjonen {#definition}

Hold nede Ctrl og klikk på Sum i linjen som begynner med Console. Markøren går til metoden. Ctrl+Enter gjør det samme.

Merk deretter trinnet som fullført.

## 3. Finn hvor noe brukes {#references}

Sett markøren på items og trykk på F12. Panelet "Søkeresultater" viser alle steder i løsningen der det brukes. Dobbeltklikk på et av dem for å gå dit.

Merk deretter trinnet som fullført.

## 4. Gi en metode nytt navn {#rename}

Sett markøren på Sum, trykk på Ctrl+R og skriv inn Total. Kallet endres også, i alle filene i løsningen.

Merk deretter trinnet som fullført.

## 5. Bruk lyspæren {#bulb}

Sett markøren på foreach. En lyspære vises. Klikk på den for å se hva redigeringsprogrammet kan endre for deg, for eksempel gjøre løkken om til en for-løkke. Ctrl+Z angrer endringen.

Merk deretter trinnet som fullført.

## 6. Rydd opp {#format}

Fjern noen mellomrom i begynnelsen av linjer og trykk på Ctrl+Shift+I. Redigeringsprogrammet setter dem tilbake. "Verktøy > Alternativer > Tekstredigeringsprogram > Oppførsel" kan gjøre dette hver gang du lagrer.

Merk deretter trinnet som fullført.

## Les mer {#read-more}

- [Editing code](../../../manual/editor.md)
