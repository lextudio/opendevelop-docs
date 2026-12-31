<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Uw code testen

Schrijf tests, voer ze uit, zie er een mislukken en zoek uit waarom.

Dit is de rondleiding **Uw code testen** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een testproject maken {#create}

Kies "Bestand > Nieuw > Oplossing". Kies in het venster "xUnit Test Project" met de taal C# of Visual Basic en druk op "Volgende". Voer de naam Shop.Tests in, stel de xUnit-versie in op v3 en maak de oplossing. De oudere v2 werkt niet in OpenDevelop.

## 2. Twee tests schrijven {#write}

Open UnitTest1.cs (UnitTest1.vb) en vervang de tekst door deze regels. AddTax is de code die u test; in een echte oplossing staat die in een ander project.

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

## 3. De tests uitvoeren {#run}

Kies "Analyse > Testen > Alle tests uitvoeren" of gebruik deze knop. OpenDevelop bouwt het project en voert de tests uit. Het venster "Unittests" toont een groene cirkel bij elke geslaagde test.

Knop in de IDE: **Alle tests uitvoeren**

## 4. Een test zien mislukken {#fail}

Verander in AddTax de + in een - en voer de tests opnieuw uit. AddsTheTax krijgt een rode cirkel en het venster "Uitvoer" meldt dat 110 werd verwacht en dat het 90 werd. Verander de - weer in een +. Markeer deze stap daarna als voltooid.

## 5. Een test debuggen {#debug}

Stel een onderbrekingspunt in op de regel met price \* percent. Klik in het venster "Unittests" met de rechtermuisknop op AddsTheTax en kies "Uitvoeren met foutopsporing". Het programma stopt daar en u kunt price en percent bekijken.

## 6. Veel waarden tegelijk testen {#values}

Voeg deze regels toe aan het eind van de klasse en voer de tests uit. Elke regel met InlineData is een aparte test.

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

Markeer deze stap daarna als voltooid.

## 7. Verder leren {#more}

De handleiding vertelt hoe u het venster met MSTest en NUnit gebruikt en hoe u een ouder testproject aanpast.

[Handleiding openen](../../../manual/unit-testing.md)
