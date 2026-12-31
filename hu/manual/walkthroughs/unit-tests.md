<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# A kód tesztelése

Írjon teszteket, futtassa őket, nézze meg, ahogy az egyik sikertelen, és derítse ki, miért.

Ez az IDE **A kód tesztelése** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Tesztprojekt létrehozása {#create}

Válassza a Fájl > Új > Megoldás parancsot. Az ablakban válassza az „xUnit Test Project” sablont C# vagy Visual Basic nyelvvel, és nyomja meg a „Tovább” gombot. Adja meg a Shop.Tests nevet, állítsa az xUnit verzióját v3-ra, és hozza létre a megoldást. A régebbi v2 nem futtatható az OpenDevelopban.

## 2. Két teszt írása {#write}

Nyissa meg a UnitTest1.cs (UnitTest1.vb) fájlt, és cserélje le a szövegét ezekre a sorokra. Az AddTax a tesztelendő kód; egy valódi megoldásban másik projektben van.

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

## 3. A tesztek futtatása {#run}

Válassza az Elemzés > Teszt > Az összes teszt futtatása parancsot, vagy használja ezt a gombot. Az OpenDevelop összeállítja a projektet, és futtatja a teszteket. Az „Egységtesztek” panel zöld kört mutat minden sikeres tesztnél.

Gomb az IDE-ben: **Az összes teszt futtatása**

## 4. Egy sikertelen teszt {#fail}

Az AddTax metódusban írja át a + jelet - jelre, és futtassa újra a teszteket. Az AddsTheTax piros kört kap, és a „Kimenet” panel szerint a várt érték 110, a kapott 90. Állítsa vissza a + jelet. Ezután jelölje késznek ezt a lépést.

## 5. Hibakeresés egy tesztben {#debug}

Állítson be töréspontot a price \* percent sorában. Az „Egységtesztek” panelen kattintson a jobb gombbal az AddsTheTax tesztre, és válassza a „Futtatás hibakeresővel” parancsot. A program ott megáll, és megnézheti a price és a percent értékét.

## 6. Sok érték tesztelése egyszerre {#values}

Írja be ezeket a sorokat az osztály végére, és futtassa a teszteket. Minden InlineData sor külön teszt.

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

Ezután jelölje késznek ezt a lépést.

## 7. További tanulás {#more}

A kézikönyv leírja, hogyan használhatja a panelt az MSTest és az NUnit keretrendszerrel, és hogyan alakíthat át egy régebbi tesztprojektet.

[Kézikönyv megnyitása](../../../manual/unit-testing.md)
