<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Otestujte svůj kód

Napište testy, spusťte je, podívejte se, jak jeden selže, a zjistěte proč.

Toto je průvodce **Otestujte svůj kód** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte testovací projekt {#create}

Vyberte Soubor > Nový > Řešení. V okně vyberte „Projekt testů xUnit“ (xUnit Test Project) s jazykem C# nebo Visual Basic a stiskněte „Další“. Zadejte název Shop.Tests, nastavte verzi xUnit na v3 a vytvořte řešení. Starší v2 v OpenDevelopu spustit nelze.

## 2. Napište dva testy {#write}

Otevřete UnitTest1.cs (UnitTest1.vb) a nahraďte jeho text těmito řádky. AddTax je testovaný kód; ve skutečném řešení je v jiném projektu.

C#:

```csharp
public class PriceTests
{
    static int AddTax(int price, int percent) => price + price * percent / 100;

    [Fact]
    public void AddsTheTax() => Assert.Equal(110, AddTax(100, 10));

    [Fact]
    public void WithoutTaxThePriceStays() => Assert.Equal(100, AddTax(100, 0));
}
```

Visual Basic:

```vb
Imports Xunit

Public Class PriceTests
    Shared Function AddTax(price As Integer, percent As Integer) As Integer
        Return price + price * percent \ 100
    End Function

    <Fact>
    Public Sub AddsTheTax()
        Assert.Equal(110, AddTax(100, 10))
    End Sub

    <Fact>
    Public Sub WithoutTaxThePriceStays()
        Assert.Equal(100, AddTax(100, 0))
    End Sub
End Class
```

## 3. Spusťte testy {#run}

Vyberte Analýza > Test > Spustit všechny testy, nebo použijte toto tlačítko. OpenDevelop sestaví projekt a spustí testy. Panel „Testy jednotek“ ukáže zelený kruh u každého testu, který prošel.

Tlačítko v IDE: **Spustit všechny testy**

## 4. Podívejte se, jak test selže {#fail}

V AddTax změňte + na - a spusťte testy znovu. AddsTheTax dostane červený kruh a panel „Výstup“ sdělí, že se očekávalo 110 a výsledek byl 90. Změňte - zpátky. Potom tento krok označte jako hotový.

## 5. Laďte test {#debug}

Nastavte zarážku na řádek s price \* percent. V panelu „Testy jednotek“ klikněte pravým tlačítkem na AddsTheTax a vyberte „Spustit s laděním“. Program se tam zastaví a můžete si prohlédnout price a percent.

## 6. Otestujte mnoho hodnot najednou {#values}

Přidejte tyto řádky na konec třídy a spusťte testy. Každý řádek s InlineData je samostatný test.

C#:

```csharp
    [Theory]
    [InlineData(50, 55)]
    [InlineData(200, 220)]
    public void WorksForManyPrices(int price, int expected) => Assert.Equal(expected, AddTax(price, 10));
```

Visual Basic:

```vb
    <Theory>
    <InlineData(50, 55)>
    <InlineData(200, 220)>
    Public Sub WorksForManyPrices(price As Integer, expected As Integer)
        Assert.Equal(expected, AddTax(price, 10))
    End Sub
```

Potom tento krok označte jako hotový.

## 7. Učte se dál {#more}

Manuál říká, jak panel používat s MSTest a NUnit a jak upravit starší testovací projekt.

[Otevřít manuál](../../../manual/unit-testing.md)
