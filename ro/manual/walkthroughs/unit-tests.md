<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Testați codul

Scrieți teste, rulați-le, vedeți cum unul eșuează și aflați de ce.

Acesta este ghidul pas cu pas **Testați codul** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați un proiect de test {#create}

Alegeți „Fișier > Nou > Soluție”. În fereastră, alegeți „xUnit Test Project” cu limbajul C# sau Visual Basic și apăsați „Înainte”. Introduceți numele Shop.Tests, setați versiunea xUnit la v3 și creați soluția. Versiunea mai veche, v2, nu poate rula în OpenDevelop.

## 2. Scrieți două teste {#write}

Deschideți UnitTest1.cs (UnitTest1.vb) și înlocuiți textul cu aceste linii. AddTax este codul de testat; într-o soluție reală, el se află în alt proiect.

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

## 3. Rulați testele {#run}

Alegeți „Analiză > Test > Rulează toate testele” sau folosiți acest buton. OpenDevelop compilează proiectul și rulează testele. Panoul „Teste unitare” arată un cerc verde pentru fiecare test reușit.

Buton în IDE: **Rulează toate testele**

## 4. Vedeți un test care eșuează {#fail}

În AddTax, schimbați + cu - și rulați din nou testele. AddsTheTax primește un cerc roșu, iar panoul „Ieșire” spune că se aștepta 110 și s-a obținut 90. Puneți + la loc. Apoi marcați acest pas ca terminat.

## 5. Depanați un test {#debug}

Puneți un punct de întrerupere pe linia cu price \* percent. În panoul „Teste unitare”, faceți clic dreapta pe AddsTheTax și alegeți „Rulează cu depanatorul”. Programul se oprește acolo și puteți vedea valorile lui price și percent.

## 6. Testați mai multe valori deodată {#values}

Adăugați aceste linii la sfârșitul clasei și rulați testele. Fiecare linie InlineData este un test separat.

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

Apoi marcați acest pas ca terminat.

## 7. Învățați mai departe {#more}

Manualul spune cum să folosiți panoul cu MSTest și NUnit și cum să modificați un proiect de test mai vechi.

[Deschide manualul](../../../manual/unit-testing.md)
