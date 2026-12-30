<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Naučte se C#

Napište malý program, spusťte ho a sledujte ho krok za krokem.

Toto je průvodce **Naučte se C#** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Vytvořte konzolový program {#create}

Vyberte „Konzolová aplikace“ (Console App), zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Napište první řádky {#write}

Otevřete Program.cs z panelu „Projekty“ a nahraďte jeho text těmito řádky:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Spusťte program {#run}

Stiskněte F5. Program se v panelu „Terminál“ zeptá na vaše jméno. Klikněte tam, napište jméno a stiskněte Enter.

Tlačítko v IDE: **Spustit ladění**

## 4. Něco zopakujte {#loop}

Na konec přidejte cyklus a znovu stiskněte F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Změňte 3 na jiné číslo a podívejte se, co se stane. Potom tento krok označte jako hotový.

## 5. Sledujte program při práci {#breakpoint}

Kliknutím na okraj vlevo od řádku v cyklu nastavte zarážku a stiskněte F5. Program se tam zastaví. Ukažte na i nebo name, abyste viděli hodnotu, a stisknutím F5 pokračujte.

## 6. Učte se dál {#more}

Prohlídka jazyka C# od Microsoftu vysvětluje jazyk krok za krokem. Příklady si můžete vyzkoušet v tomto projektu.

[Otevřít prohlídku jazyka C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Další informace {#read-more}

- [Váš první projekt](../first-project.md)
- [Ladění](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
