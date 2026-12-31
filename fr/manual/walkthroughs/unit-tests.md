<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Tester votre code

Écrivez des tests, exécutez-les, voyez-en un échouer et trouvez pourquoi.

Ceci est la visite guidée **Tester votre code** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un projet de test {#create}

Choisissez Fichier > Nouveau > Solution. Dans la fenêtre, choisissez « Projet de test xUnit » (xUnit Test Project) avec le langage C# ou Visual Basic et appuyez sur « Suivant ». Entrez le nom Shop.Tests, réglez la version de xUnit sur v3 et créez la solution. L'ancienne version v2 ne peut pas s'exécuter dans OpenDevelop.

## 2. Écrire deux tests {#write}

Ouvrez UnitTest1.cs (UnitTest1.vb) et remplacez son texte par ces lignes. AddTax est le code à tester ; dans une vraie solution, il se trouve dans un autre projet.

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

## 3. Exécuter les tests {#run}

Choisissez Analyses > Test > Lancer tous les tests, ou utilisez ce bouton. OpenDevelop génère le projet et exécute les tests. Le volet « Tests unitaires » affiche un cercle vert pour chaque test réussi.

Bouton dans l'IDE : **Lancer tous les tests**

## 4. Voir échouer un test {#fail}

Dans AddTax, remplacez le + par un - et exécutez de nouveau les tests. AddsTheTax reçoit un cercle rouge, et le volet « Sortie » indique que 110 était attendu et que 90 a été obtenu. Remettez le +. Marquez ensuite cette étape comme terminée.

## 5. Déboguer un test {#debug}

Placez un point d'arrêt sur la ligne contenant price \* percent. Dans le volet « Tests unitaires », cliquez avec le bouton droit sur AddsTheTax et choisissez « Exécuter avec le débogueur ». Le programme s'y arrête, et vous pouvez regarder price et percent.

## 6. Tester plusieurs valeurs à la fois {#values}

Ajoutez ces lignes à la fin de la classe et exécutez les tests. Chaque ligne InlineData est un test à part entière.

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

Marquez ensuite cette étape comme terminée.

## 7. Continuer à apprendre {#more}

Le manuel explique comment utiliser le volet avec MSTest et NUnit, et comment modifier un ancien projet de test.

[Ouvrir le manuel](../../../manual/unit-testing.md)
