<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Läs och förbättra kod

Hitta i koden, byt namn på en metod överallt och låt redigeraren ändra kod åt dig.

Det här är genomgången **Läs och förbättra kod** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett program {#create}

Skapa ett konsolprogram i C# och ersätt texten i Program.cs med de här raderna:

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

## 2. Gå till definitionen {#definition}

Håll ned Ctrl och klicka på Sum på raden som börjar med Console. Markören går till metoden. Ctrl+Retur gör samma sak.

Markera sedan steget som klart.

## 3. Hitta var något används {#references}

Placera markören på items och tryck på F12. Panelen "Sökresultat" listar alla ställen i lösningen där det används. Dubbelklicka på ett av dem för att gå dit.

Markera sedan steget som klart.

## 4. Byt namn på en metod {#rename}

Placera markören på Sum, tryck på Ctrl+R och ange Total. Anropet ändras också, i alla filer i lösningen.

Markera sedan steget som klart.

## 5. Använd glödlampan {#bulb}

Placera markören på foreach. En glödlampa visas. Klicka på den för att se vad redigeraren kan ändra åt dig, till exempel göra om loopen till en for-loop. Ctrl+Z ångrar ändringen.

Markera sedan steget som klart.

## 6. Städa upp {#format}

Ta bort några blanksteg i början av rader och tryck på Ctrl+Skift+I. Redigeraren sätter tillbaka dem. "Verktyg > Inställningar > Textredigerare > Beteende" kan göra detta varje gång du sparar.

Markera sedan steget som klart.

## Läs mer {#read-more}

- [Editing code](../../../manual/editor.md)
