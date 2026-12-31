<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Testa din kod

Skriv tester, kör dem, se ett misslyckas och ta reda på varför.

Det här är genomgången **Testa din kod** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett testprojekt {#create}

Välj "Arkiv > Nytt > Lösning". Välj "xUnit Test Project" med språket C# eller Visual Basic i fönstret och tryck på "Nästa". Ange namnet Shop.Tests, ställ in xUnit-versionen på v3 och skapa lösningen. Den äldre v2 kan inte köras i OpenDevelop.

## 2. Skriv två tester {#write}

Öppna UnitTest1.cs (UnitTest1.vb) och ersätt texten med de här raderna. AddTax är koden som ska testas; i en riktig lösning finns den i ett annat projekt.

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

## 3. Kör testerna {#run}

Välj "Analys > Test > Kör alla tester" eller använd den här knappen. OpenDevelop bygger projektet och kör testerna. Panelen "Enhetstester" visar en grön cirkel för varje test som har godkänts.

Knapp i IDE:n: **Kör alla tester**

## 4. Se ett test misslyckas {#fail}

Ändra + till - i AddTax och kör testerna igen. AddsTheTax får en röd cirkel, och panelen "Utdata" visar att testet förväntade sig 110 och fick 90. Ändra tillbaka - till +. Markera sedan steget som klart.

## 5. Felsök ett test {#debug}

Sätt en brytpunkt på raden med price \* percent. Högerklicka på AddsTheTax i panelen "Enhetstester" och välj "Kör med felsökare". Programmet stannar där och du kan titta på price och percent.

## 6. Testa många värden på en gång {#values}

Lägg till de här raderna i slutet av klassen och kör testerna. Varje rad med InlineData är ett eget test.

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

Markera sedan steget som klart.

## 7. Lär dig mer {#more}

Handboken berättar hur du använder panelen med MSTest och NUnit och hur du ändrar ett äldre testprojekt.

[Öppna handboken](../../../manual/unit-testing.md)
