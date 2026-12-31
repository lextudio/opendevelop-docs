<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Przetestuj swój kod

Napisz testy, uruchom je, zobacz, jak jeden się nie powiedzie, i sprawdź dlaczego.

To jest przewodnik **Przetestuj swój kod** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz projekt testowy {#create}

Wybierz Plik > Nowy > Rozwiązanie. W oknie wybierz „xUnit — projekt testowy” (xUnit Test Project) z językiem C# lub Visual Basic i naciśnij „Dalej”. Podaj nazwę Shop.Tests, ustaw wersję xUnit na v3 i utwórz rozwiązanie. Starsza wersja v2 nie działa w OpenDevelop.

## 2. Napisz dwa testy {#write}

Otwórz UnitTest1.cs (UnitTest1.vb) i zastąp jego tekst tymi wierszami. AddTax to testowany kod; w prawdziwym rozwiązaniu znajduje się w innym projekcie.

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

## 3. Uruchom testy {#run}

Wybierz Analiza > Test > Uruchom wszystkie testy albo użyj tego przycisku. OpenDevelop zbuduje projekt i uruchomi testy. Panel „Testy jednostkowe” pokazuje zielone kółko przy każdym teście, który się powiódł.

Przycisk w środowisku IDE: **Uruchom wszystkie testy**

## 4. Zobacz test, który się nie powiedzie {#fail}

W AddTax zmień + na - i ponownie uruchom testy. AddsTheTax dostanie czerwone kółko, a panel „Dane wyjściowe” poinformuje, że test oczekiwał 110, a otrzymał 90. Zmień - z powrotem na +. Następnie oznacz ten krok jako wykonany.

## 5. Debuguj test {#debug}

Ustaw punkt przerwania w wierszu z price \* percent. W panelu „Testy jednostkowe” kliknij AddsTheTax prawym przyciskiem myszy i wybierz „Uruchom z debugerem”. Program zatrzyma się w tym miejscu i możesz obejrzeć price i percent.

## 6. Przetestuj wiele wartości naraz {#values}

Dodaj te wiersze na końcu klasy i uruchom testy. Każdy wiersz InlineData to osobny test.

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

Następnie oznacz ten krok jako wykonany.

## 7. Ucz się dalej {#more}

Podręcznik mówi, jak używać panelu z MSTest i NUnit oraz jak zmienić starszy projekt testowy.

[Otwórz podręcznik](../../../manual/unit-testing.md)
