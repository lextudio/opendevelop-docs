<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Test koden din

Skriv tester, kjør dem, se en mislykkes og finn ut hvorfor.

Dette er gjennomgangen **Test koden din** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et testprosjekt {#create}

Velg "Fil > Ny > Løsning". I vinduet velger du "xUnit Test Project" med språket C# eller Visual Basic og trykker på "Neste". Skriv inn navnet Shop.Tests, sett xUnit-versjonen til v3 og opprett løsningen. Den eldre v2 kan ikke kjøres i OpenDevelop.

## 2. Skriv to tester {#write}

Åpne UnitTest1.cs (UnitTest1.vb) og erstatt teksten med disse linjene. AddTax er koden som skal testes; i en virkelig løsning ligger den i et annet prosjekt.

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

## 3. Kjør testene {#run}

Velg "Analyse > Test > Kjør alle tester", eller bruk denne knappen. OpenDevelop bygger prosjektet og kjører testene. Panelet "Enhetstester" viser en grønn sirkel for hver test som er bestått.

Knapp i IDE-en: **Kjør alle tester**

## 4. Se en test mislykkes {#fail}

Endre + til - i AddTax og kjør testene igjen. AddsTheTax får en rød sirkel, og panelet "Utdata" melder at testen forventet 110 og fikk 90. Endre - tilbake til +. Merk deretter trinnet som fullført.

## 5. Feilsøk en test {#debug}

Sett et stoppunkt på linjen med price \* percent. Høyreklikk på AddsTheTax i panelet "Enhetstester" og velg "Kjør med feilsøking". Programmet stopper der, og du kan se på price og percent.

## 6. Test mange verdier på én gang {#values}

Legg til disse linjene på slutten av klassen og kjør testene. Hver linje med InlineData er en egen test.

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

Merk deretter trinnet som fullført.

## 7. Lær mer {#more}

Håndboken forteller hvordan du bruker panelet med MSTest og NUnit, og hvordan du endrer et eldre testprosjekt.

[Åpne håndboken](../../../manual/unit-testing.md)
