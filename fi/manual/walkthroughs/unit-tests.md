<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Testaa koodisi

Kirjoita testejä, suorita ne, katso yhden epäonnistuvan ja selvitä syy.

Tämä on IDE:n opastus **Testaa koodisi**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo testiprojekti {#create}

Valitse Tiedosto > Uusi > Ratkaisu. Valitse ikkunassa "xUnit Test Project" ja kieleksi C# tai Visual Basic ja paina "Seuraava". Anna nimeksi Shop.Tests, aseta xUnit-versioksi v3 ja luo ratkaisu. Vanhempaa v2:ta ei voi suorittaa OpenDevelopissa.

## 2. Kirjoita kaksi testiä {#write}

Avaa UnitTest1.cs (UnitTest1.vb) ja korvaa sen teksti näillä riveillä. AddTax on testattava koodi; oikeassa ratkaisussa se on toisessa projektissa.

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

## 3. Suorita testit {#run}

Valitse Analyysi > Testi > Suorita kaikki testit, tai käytä tätä painiketta. OpenDevelop koostaa projektin ja suorittaa testit. Paneeli "Yksikkötestit" näyttää vihreän ympyrän jokaisen läpäistyn testin kohdalla.

Painike IDE:ssä: **Suorita kaikki testit**

## 4. Katso testin epäonnistuvan {#fail}

Vaihda AddTax-metodissa + merkiksi - ja suorita testit uudelleen. AddsTheTax saa punaisen ympyrän, ja Tuloste-paneeli kertoo, että odotettiin arvoa 110 ja saatiin 90. Vaihda - takaisin. Merkitse sitten tämä vaihe tehdyksi.

## 5. Tutki testiä virheenkorjaimella {#debug}

Aseta keskeytyskohta riville, jolla on price \* percent. Napsauta AddsTheTax-testiä paneelissa "Yksikkötestit" hiiren kakkospainikkeella ja valitse "Suorita virheenkorjaimessa". Ohjelma pysähtyy siihen, ja voit katsoa price- ja percent-arvoja.

## 6. Testaa monta arvoa kerralla {#values}

Lisää nämä rivit luokan loppuun ja suorita testit. Jokainen InlineData-rivi on oma testinsä.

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

Merkitse sitten tämä vaihe tehdyksi.

## 7. Jatka oppimista {#more}

Käyttöohje kertoo, miten paneelia käytetään MSTestin ja NUnitin kanssa ja miten vanhempi testiprojekti muutetaan.

[Avaa käyttöohje](../../../manual/unit-testing.md)
