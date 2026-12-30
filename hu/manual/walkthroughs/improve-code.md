<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Kód olvasása és javítása

Igazodjon el a kódban, nevezzen át egy metódust mindenhol, és hagyja, hogy a szerkesztő módosítsa Ön helyett a kódot.

Ez az IDE **Kód olvasása és javítása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Program létrehozása {#create}

Hozzon létre egy C# konzolprogramot, és cserélje le a Program.cs szövegét ezekre a sorokra:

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

## 2. Ugrás a definícióhoz {#definition}

Tartsa lenyomva a Ctrl billentyűt, és kattintson a Sum szóra a Console szóval kezdődő sorban. A kurzor a metódushoz ugrik. A Ctrl+Enter ugyanezt teszi.

Ezután jelölje késznek ezt a lépést.

## 3. Hol használják? {#references}

Vigye a kurzort az items szóra, és nyomja le az F12 billentyűt. A „Keresési eredmények” panel felsorolja az összes használatot a megoldásban. Dupla kattintással oda ugorhat.

Ezután jelölje késznek ezt a lépést.

## 4. Metódus átnevezése {#rename}

Vigye a kurzort a Sum szóra, nyomja le a Ctrl+R billentyűkombinációt, és írja be: Total. A hívás is megváltozik, a megoldás minden fájljában.

Ezután jelölje késznek ezt a lépést.

## 5. A villanykörte használata {#bulb}

Vigye a kurzort a foreach szóra. Megjelenik egy villanykörte; kattintson rá, hogy lássa, mit módosíthat Ön helyett a szerkesztő, például for ciklussá alakíthatja a ciklust. A Ctrl+Z visszavonja a módosítást.

Ezután jelölje késznek ezt a lépést.

## 6. Rendrakás {#format}

Töröljön néhány szóközt a sorok elejéről, és nyomja le a Ctrl+Shift+I billentyűkombinációt. A szerkesztő visszateszi őket. Az Eszközök > Beállítások > Szövegszerkesztő > Viselkedés lapon beállíthatja, hogy ez minden mentéskor megtörténjen.

Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [Editing code](../../../manual/editor.md)
