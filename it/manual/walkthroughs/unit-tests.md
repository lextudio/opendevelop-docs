<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Testa il tuo codice

Scrivi dei test, eseguili, guardane uno fallire e scopri perché.

Questa è la guida passo passo **Testa il tuo codice** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un progetto di test {#create}

Scegli File > Nuovo > Soluzione. Nella finestra, scegli "Progetto di test xUnit" (xUnit Test Project) con il linguaggio C# o Visual Basic e premi "Avanti". Inserisci il nome Shop.Tests, imposta la versione di xUnit su v3 e crea la soluzione. La versione v2, più vecchia, non può essere eseguita in OpenDevelop.

## 2. Scrivi due test {#write}

Apri UnitTest1.cs (UnitTest1.vb) e sostituisci il testo con queste righe. AddTax è il codice da testare; in una soluzione reale si trova in un altro progetto.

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

## 3. Esegui i test {#run}

Scegli Analisi > Test > Esegui tutti i test, oppure usa questo pulsante. OpenDevelop compila il progetto ed esegue i test. Il riquadro "Unit test" mostra un cerchio verde per ogni test superato.

Pulsante nell’IDE: **Esegui tutti i test**

## 4. Guarda un test fallire {#fail}

In AddTax, cambia il + in un - ed esegui di nuovo i test. AddsTheTax riceve un cerchio rosso, e il riquadro "Output" dice che si aspettava 110 e ha ottenuto 90. Rimetti il +. Poi segna questo passaggio come completato.

## 5. Esegui il debug di un test {#debug}

Imposta un punto di interruzione nella riga con price \* percent. Nel riquadro "Unit test", fai clic con il pulsante destro su AddsTheTax e scegli "Esegui con debugger". Il programma si ferma lì, e puoi guardare price e percent.

## 6. Testa molti valori in una volta {#values}

Aggiungi queste righe alla fine della classe ed esegui i test. Ogni riga InlineData è un test a sé.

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

Poi segna questo passaggio come completato.

## 7. Continua a imparare {#more}

Il manuale spiega come usare il riquadro con MSTest e NUnit e come modificare un progetto di test più vecchio.

[Apri il manuale](../../../manual/unit-testing.md)
