<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Čtěte a vylepšujte kód

Zorientujte se v kódu, přejmenujte metodu všude najednou a nechte editor měnit kód za vás.

Toto je průvodce **Čtěte a vylepšujte kód** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Vytvořte program {#create}

Vytvořte konzolový program v C# a nahraďte text souboru Program.cs těmito řádky:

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

## 2. Přejděte k definici {#definition}

Podržte Ctrl a na řádku, který začíná na Console, klikněte na Sum. Kurzor přejde na metodu. Totéž udělá Ctrl+Enter.

Potom tento krok označte jako hotový.

## 3. Najděte, kde se něco používá {#references}

Umístěte kurzor na items a stiskněte F12. Panel „Výsledky hledání“ uvede každé použití v řešení. Dvojitým kliknutím tam přejdete.

Potom tento krok označte jako hotový.

## 4. Přejmenujte metodu {#rename}

Umístěte kurzor na Sum, stiskněte Ctrl+R a zadejte Total. Změní se i volání, a to v každém souboru řešení.

Potom tento krok označte jako hotový.

## 5. Použijte žárovku {#bulb}

Umístěte kurzor na foreach. Objeví se žárovka; klikněte na ni a uvidíte, co může editor změnit za vás, například převést cyklus na cyklus for. Ctrl+Z změnu vrátí.

Potom tento krok označte jako hotový.

## 6. Ukliďte {#format}

Odeberte několik mezer na začátku řádků a stiskněte Ctrl+Shift+I. Editor je vrátí. V Nástroje > Možnosti > Textový editor > Přizpůsobení můžete nastavit, aby se to dělo při každém uložení.

Potom tento krok označte jako hotový.

## Další informace {#read-more}

- [Editing code](../../../manual/editor.md)
