# Tests unitaires

Le volet **Tests unitaires** trouve les tests de votre solution, les exécute et montre ceux qui ont réussi. Il est à gauche, à côté du volet **Projets**. S'il n'est pas visible, ouvrez-le depuis le menu **Affichage**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Tester votre code](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Utiliser Microsoft.Testing.Platform {#microsoft-testing-platform}

Le volet exécute les tests au moyen de [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), l'exécuteur de tests intégré au projet de test lui-même. L'ancien exécuteur VSTest n'est pas pris en charge. Cela a une conséquence pour les modèles de projet : les modèles **xUnit Test Project**, **MSTest Test Project** et **NUnit Test Project** du SDK .NET 10 créent des projets VSTest. Le volet répertorie leurs tests à partir du code source, mais il ne peut pas les exécuter et le signale, avec un lien vers cette section.

### Un nouveau projet {#a-new-project}

Les modèles des SDK .NET plus récents peuvent proposer le bon exécuteur en option dans la fenêtre Nouveau projet, comme un choix xUnit v3 ou une option d'exécuteur de tests pour MSTest et NUnit. Choisissez-le là. Les modèles .NET 10 n'ont pas cette option pour xUnit et NUnit ; modifiez donc le fichier projet après avoir créé le projet.

### Un projet VSTest existant {#an-existing-vstest-project}

Modifiez le fichier projet comme suit, et définissez `OutputType` sur `Exe` dans les trois cas :

- **xUnit :** référencez `xunit.v3` au lieu de `xunit`, et définissez `UseMicrosoftTestingPlatformRunner` sur `true`. Supprimez les références `Microsoft.NET.Test.Sdk` et `xunit.runner.visualstudio`.
- **MSTest :** définissez `EnableMSTestRunner` sur `true`.
- **NUnit :** définissez `EnableNUnitRunner` sur `true`.

Générez ensuite la solution. Le volet prend le projet en compte après la génération.

Dans OpenDevelop 6.0.0 et versions antérieures, le volet ne voit pas le changement tant que vous n'avez pas fermé la solution et rouvert.

## Exécuter des tests {#run-tests}

![Le volet Tests unitaires après une exécution réussie](../../manual/images/unit-tests.png)

Générez d'abord la solution, car le volet répertorie les tests de la dernière génération. Utilisez ensuite le menu **Analyses > Test** :

| Pour | Commande |
|---|---|
| Exécuter tous les tests de la solution | **Analyses > Test > Lancer tous les tests** |
| Exécuter les tests d'un projet | **Analyses > Test > Lancer les tests pour le projet courant** |
| Arrêter une exécution | **Analyses > Test > Arrêter les tests** |

Les mêmes commandes sont dans la barre d'outils du volet. Pour n'exécuter que certains tests, faites un clic droit sur un projet, une classe ou un test dans le volet et choisissez **Exécuter les tests**.

Un cercle vert est un test réussi et un rouge un test échoué. La ligne en bas du volet les compte. Le volet **Sortie**, dans sa catégorie **Tests unitaires**, contient le texte de l'exécution, avec une ligne par test.

## Déboguer un test {#debug-a-test}

Faites un clic droit sur un test dans le volet et choisissez **Exécuter avec le débogueur**. Le débogueur s'arrête aux points d'arrêt que vous avez définis, comme pour un programme, et à la ligne du test où une assertion échoue. Voir [Débogage](debugging.md).

## Aller à un test {#go-to-a-test}

Faites un clic droit sur un test dans le volet et choisissez **Aller à la définition** pour ouvrir son code source.

## Options {#options}

**Outils > Options > Outils > Tests unitaires** contient les options du volet.
