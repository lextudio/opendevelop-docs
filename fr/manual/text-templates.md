# Modèles de texte (T4)

Un modèle T4 est un fichier d'extension `.tt` qui écrit un autre fichier : une classe, une liste de constantes, un fichier texte. L'AddIn **Text Templating** exécute de tels modèles dans OpenDevelop. Exécutez tous les modèles de la solution avec **Outils > Traiter les modèles T4...**

Ces étapes ont été essayées sous macOS (puce Apple) avec un projet Console App dans une version de test de 6.0.0. Je n'ai pas essayé la 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Générer du code avec un modèle](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Configurer un modèle {#set-up-a-template}

La commande n'exécute que les modèles dont l'élément de projet nomme un générateur. Pour obtenir un tel modèle, faites un clic droit sur le projet dans le volet **Projets**, choisissez **Ajouter > Nouvel élément** et sélectionnez **Text Template (.tt)**. OpenDevelop écrit alors le générateur dans le fichier projet. D'après le code du programme, **Ajouter > Nouveau fichier** ne le fait pas. Je n'ai essayé ni l'un ni l'autre.

J'ai écrit moi-même les lignes, comme Visual Studio les écrit :

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Sans l'élément `Generator`, la commande ignore le modèle, et le volet **Sortie** indique qu'il n'a pas d'outil personnalisé. Les générateurs sont `TextTemplatingFileGenerator`, qui exécute le modèle, et `TextTemplatingFilePreprocessor`, qui écrit une classe (voir plus bas).

Lors du test, les fichiers `.tt` et `.ttinclude` n'étaient pas répertoriés dans le volet Projets ; ouvrez-les avec **Fichier > Ouvrir**.

À partir de la 6.0.1, `$(TargetDir)` et `$(TargetPath)` dans un modèle désignent la sortie de génération du projet.

## Exécuter un modèle {#run-a-template}

Le modèle `Hello.tt` était :

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

J'ai généré le projet une fois, puis j'ai choisi **Outils > Traiter les modèles T4...** Le fichier `Hello.txt` est apparu à côté du modèle avec les lignes `Line 1`, `Line 2` et `Line 3`. Le texte de journal qu'OpenDevelop écrit dans sa console ne contenait aucune erreur. Le fichier de sortie commence par une marque d'ordre d'octet.

Notes du test :

- Le fichier de sortie prend l'extension de la directive `output`. Un modèle sans cette directive a écrit un fichier `.cs`, l'extension des fichiers de code du projet C#.
- Quand le modèle a écrit un fichier `.cs`, OpenDevelop l'a ajouté au fichier projet comme élément `Compile` avec `DependentUpon` sur le modèle et `AutoGen` à `True`, et le fichier est apparu dans le volet Projets.
- Un fichier `.ttinclude` a été lu avec `<#@ include file="Common.ttinclude" #>`, et un bloc de fonctionnalité de classe (`<#+ ... #>`) qu'il contenait a fonctionné : une valeur du fichier inclus est apparue dans la sortie.
- Le texte `$(ProjectName)` dans le corps du modèle a été écrit tel quel. D'après le code du programme, les espaces réservés de projet et de solution comme `$(ProjectDir)` sont remplacés dans les chemins des directives ; je n'ai essayé que le cas du texte.

## Enregistrer un modèle {#saving-a-template}

J'ai ouvert `Hello.tt`, changé `v1` en `v2` et enregistré le fichier. `Hello.txt` contenait alors `v2` sans que je relance la commande.

## Générer une classe qui s'exécute à l'exécution {#generate-a-class-that-runs-at-run-time}

Avec le générateur `TextTemplatingFilePreprocessor`, la sortie n'est pas le texte mais une classe C#. Pour un modèle `Pre.tt`, il a écrit `Pre.cs` avec l'espace de noms `T4Demo` et une classe `Pre`, avec une méthode `TransformText()` et une classe de base `PreBase`. Je n'ai pas compilé de programme qui l'appelle.

## Erreurs dans un modèle {#errors-in-a-template}

Un modèle avec une erreur de syntaxe (`<# int x = ; #>` à la ligne 2) n'écrit aucun fichier de sortie. L'enregistrement du modèle a ajouté une entrée dans la **Liste d'erreurs** : « Invalid expression term ';' », avec le fichier `Broken.tt`, la ligne 2 et la colonne 10. La catégorie **Outil personnalisé** du volet **Sortie** contenait le même message, après la ligne « Custom tool 'TextTemplatingFileGenerator' failed for » et le chemin du modèle.

Quand l'erreur se trouvait dans un fichier inclus (`<#@ include file="Common.ttinclude" #>`), l'entrée nommait `Common.ttinclude` et la ligne dans ce fichier. Après que j'ai corrigé l'erreur et réenregistré le modèle, l'entrée a disparu et le fichier de sortie a été écrit.

## Non essayé {#not-tried}

- Windows et Linux.
- Le modèle **Text Template (.tt)** de la fenêtre Nouvel élément, et les commandes du clic droit du volet Projets pour un modèle.
- Les modèles en Visual Basic, et les directives `assembly` et `parameter`.
- Un modèle dans un projet autre qu'une Console App.
