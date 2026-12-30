<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Vyzkoušejte C# hned

Spouštějte jednotlivé řádky C# bez projektu a odesílejte kód ze souboru.

Toto je průvodce **Vyzkoušejte C# hned** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Otevřete C# Interactive {#open}

C# Interactive se otevře v panelu „Terminál“ a spouští každý řádek hned po zadání.

Tlačítko v IDE: **C# Interactive**

## 2. Podívejte se na hodnoty {#values}

Zadejte tyto řádky a po každém stiskněte Enter:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

Druhý řádek ukáže 55. Když na konci není středník, C# Interactive ukáže hodnotu řádku.

Potom tento krok označte jako hotový.

## 3. Napište funkci {#function}

Zadejte tyto řádky. Zadání, které není úplné, pokračuje na dalším řádku:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Poslední řádek ukáže "cba". Co definujete, zůstane k dispozici pro další řádky.

Potom tento krok označte jako hotový.

## 4. Odešlete kód ze souboru {#send}

Otevřete soubor C#, vyberte několik řádků a stiskněte Alt+Enter. C# Interactive je spustí. Nezná ostatní soubory projektu ani jeho balíčky.

Potom tento krok označte jako hotový.

## 5. Poznejte příkazy {#commands}

\#help vypíše příkazy, #reset všechno zapomene, Tab doplní název, Alt+šipka nahoru vrátí dřívější zadání a Ctrl+C zastaví kód, který běží příliš dlouho.

Potom tento krok označte jako hotový.

## Další informace {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
