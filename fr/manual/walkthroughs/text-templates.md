<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Générer du code avec un modèle

Laissez un modèle T4 écrire du code qu'il serait fastidieux d'écrire à la main.

Ceci est la visite guidée **Générer du code avec un modèle** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un programme {#create}

Choisissez Fichier > Nouveau > Solution. Dans la fenêtre, choisissez « Application console » (Console App), entrez un nom et créez la solution.

## 2. Écrire le modèle {#template}

Cliquez avec le bouton droit sur le projet dans le volet « Projets » et choisissez Ajouter > Nouvel élément. Choisissez « Text Template (.tt) », nommez-le Planets.tt et remplacez le texte du fichier par ces lignes :

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Le texte entre \<# et #> est du code C# qui s'exécute. Tout le reste va dans le résultat.

Enregistrez le fichier, puis marquez cette étape comme terminée.

## 3. Exécuter le modèle {#process}

La commande exécute tous les modèles de la solution et écrit Planets.cs à côté de Planets.tt. L'enregistrement du modèle fait la même chose.

Bouton dans l'IDE : **Traiter les modèles T4**

## 4. Utiliser le code généré {#use}

Remplacez le texte de Program.cs par cette ligne et appuyez sur F5. Le programme affiche Earth :

```csharp
Console.WriteLine(Planets.Earth);
```

Ajoutez une planète au modèle et enregistrez-le, et la classe l'a aussi. Ne modifiez jamais Planets.cs à la main.

## En savoir plus {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
