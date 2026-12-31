<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Testar o seu código

Escreva testes, execute-os, veja um falhar e descubra porquê.

Este é o guia passo a passo **Testar o seu código** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um projeto de teste {#create}

Escolha "Ficheiro > Novo > Solução". Na janela, escolha "xUnit Test Project" com a linguagem C# ou Visual Basic e prima "Seguinte". Introduza o nome Shop.Tests, defina a versão do xUnit como v3 e crie a solução. A versão v2, mais antiga, não funciona no OpenDevelop.

## 2. Escrever dois testes {#write}

Abra UnitTest1.cs (UnitTest1.vb) e substitua o texto por estas linhas. AddTax é o código a testar; numa solução real está noutro projeto.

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

## 3. Executar os testes {#run}

Escolha "Análise > Teste > Executar todos os testes" ou utilize este botão. O OpenDevelop compila o projeto e executa os testes. O painel "Testes de unidade" mostra um círculo verde em cada teste que passou.

Botão no IDE: **Executar todos os testes**

## 4. Ver um teste falhar {#fail}

Em AddTax, troque o + por - e execute os testes outra vez. AddsTheTax fica com um círculo vermelho e o painel "Saída" indica que esperava 110 e obteve 90. Volte a pôr o +. Depois marque este passo como concluído.

## 5. Depurar um teste {#debug}

Defina um ponto de interrupção na linha com price \* percent. No painel "Testes de unidade", clique com o botão direito em AddsTheTax e escolha "Executar com o depurador". O programa para aí e pode ver os valores de price e percent.

## 6. Testar muitos valores de uma vez {#values}

Adicione estas linhas no fim da classe e execute os testes. Cada linha InlineData é um teste próprio.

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

Depois marque este passo como concluído.

## 7. Continuar a aprender {#more}

O manual explica como utilizar o painel com MSTest e NUnit e como alterar um projeto de teste mais antigo.

[Abrir o manual](../../../manual/unit-testing.md)
