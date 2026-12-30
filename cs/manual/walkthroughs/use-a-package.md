<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Použijte balíček NuGet

Najděte knihovnu, kterou napsali jiní, přidejte ji do svého programu a použijte ji.

Toto je průvodce **Použijte balíček NuGet** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Vytvořte program {#create}

Vyberte Soubor > Nový > Řešení. V okně vyberte „Konzolová aplikace“ (Console App), zadejte název a vytvořte řešení.

## 2. Přidejte balíček {#add}

Na kartě „Dostupné“ vyhledejte Humanizer.Core a vyberte řádek „Humanizer Locale (en)“. Vpravo vidíte ID Humanizer.Core, kdo balíček napsal a jakou má licenci. Na řádku zvolte „Přidat“.

Tlačítko v IDE: **Spravovat balíčky**

## 3. Podívejte se, co se změnilo {#look}

Klikněte pravým tlačítkem na projekt a vyberte „Upravit soubor projektu“. Řádek s PackageReference uvádí balíček a jeho verzi. Každý, kdo projekt sestaví, dostane stejný balíček.

Potom tento krok označte jako hotový.

## 4. Použijte ho {#use}

Nahraďte text souboru Program.cs (Program.vb) těmito řádky:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Potom tento krok označte jako hotový.

## 5. Spusťte program {#run}

Stiskněte F5. Program vypíše "3 hours ago" a "5 cases".

## 6. Udržujte ho aktuální {#update}

„Spravovat balíčky“ uvádí balíčky projektu na kartě „Nainstalované“, kde je můžete i odebrat. Karta „Aktualizace“ ukazuje novější verze.

Potom tento krok označte jako hotový.

## Další informace {#read-more}

- [NuGet packages](../../../manual/packages.md)
