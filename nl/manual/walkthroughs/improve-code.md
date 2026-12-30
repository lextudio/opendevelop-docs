<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Code lezen en verbeteren

Vind uw weg door code, hernoem een methode overal en laat de editor code voor u wijzigen.

Dit is de rondleiding **Code lezen en verbeteren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een programma maken {#create}

Maak een consoleprogramma in C# en vervang de tekst van Program.cs door deze regels:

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

## 2. Naar de definitie gaan {#definition}

Houd Ctrl ingedrukt en klik op Sum in de regel die met Console begint. De cursor gaat naar de methode. Ctrl+Enter doet hetzelfde.

Markeer deze stap daarna als voltooid.

## 3. Zoeken waar iets wordt gebruikt {#references}

Zet de cursor op items en druk op F12. Het venster "Zoekresultaten" toont elk gebruik in de oplossing. Dubbelklik op een resultaat om ernaartoe te gaan.

Markeer deze stap daarna als voltooid.

## 4. Een methode hernoemen {#rename}

Zet de cursor op Sum, druk op Ctrl+R en voer Total in. De aanroep verandert mee, in elk bestand van de oplossing.

Markeer deze stap daarna als voltooid.

## 5. De gloeilamp gebruiken {#bulb}

Zet de cursor op foreach. Er verschijnt een gloeilamp. Klik erop om te zien wat de editor voor u kan wijzigen, zoals de lus omzetten in een for-lus. Ctrl+Z maakt de wijziging ongedaan.

Markeer deze stap daarna als voltooid.

## 6. Opruimen {#format}

Verwijder enkele spaties aan het begin van regels en druk op Ctrl+Shift+I. De editor zet ze terug. Met "Extra > Opties > Tekstbewerker > Gedrag" kan dit elke keer gebeuren als u opslaat.

Markeer deze stap daarna als voltooid.

## Meer lezen {#read-more}

- [Editing code](../../../manual/editor.md)
