<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ihren Code testen

Schreiben Sie Tests, führen Sie sie aus, sehen Sie einen fehlschlagen und finden Sie heraus, warum.

Dies ist die Einführung **Ihren Code testen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Testprojekt erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe. Wählen Sie im Fenster „xUnit-Testprojekt“ (xUnit Test Project) mit der Sprache C# oder Visual Basic und drücken Sie „Weiter“. Geben Sie den Namen Shop.Tests ein, stellen Sie die xUnit-Version auf v3 und erstellen Sie die Projektmappe. Die ältere v2 kann in OpenDevelop nicht ausgeführt werden.

## 2. Zwei Tests schreiben {#write}

Öffnen Sie UnitTest1.cs (UnitTest1.vb) und ersetzen Sie den Text durch diese Zeilen. AddTax ist der zu testende Code; in einer echten Projektmappe liegt er in einem anderen Projekt.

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

## 3. Die Tests ausführen {#run}

Wählen Sie Analyse > Test > Alle Tests ausführen, oder verwenden Sie diese Schaltfläche. OpenDevelop erstellt das Projekt und führt die Tests aus. Der Bereich „Unit-Tests“ zeigt für jeden bestandenen Test einen grünen Kreis.

Schaltfläche in der IDE: **Alle Tests ausführen**

## 4. Einen Test fehlschlagen sehen {#fail}

Ändern Sie in AddTax das + in ein - und führen Sie die Tests erneut aus. AddsTheTax bekommt einen roten Kreis, und der Bereich „Ausgabe“ meldet, dass 110 erwartet und 90 erhalten wurde. Ändern Sie das - wieder zurück. Markieren Sie diesen Schritt dann als erledigt.

## 5. Einen Test debuggen {#debug}

Setzen Sie einen Haltepunkt in die Zeile mit price \* percent. Klicken Sie im Bereich „Unit-Tests“ mit der rechten Maustaste auf AddsTheTax und wählen Sie „Mit Debugger starten“. Das Programm hält dort an, und Sie können sich price und percent ansehen.

## 6. Viele Werte auf einmal testen {#values}

Fügen Sie diese Zeilen am Ende der Klasse ein und führen Sie die Tests aus. Jede Zeile mit InlineData ist ein eigener Test.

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

Markieren Sie diesen Schritt dann als erledigt.

## 7. Weiterlernen {#more}

Das Handbuch beschreibt, wie Sie den Bereich mit MSTest und NUnit verwenden und wie Sie ein älteres Testprojekt umstellen.

[Handbuch öffnen](../../../manual/unit-testing.md)
