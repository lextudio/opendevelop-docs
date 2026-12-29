<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Traduire un programme

Gardez les textes d'un programme dans leur propre fichier et traduisez-les dans le Traducteur.

Ceci est la visite guidée **Traduire un programme** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un programme {#create}

Choisissez Fichier > Nouveau > Solution. Dans la fenêtre, choisissez « Application console » (Console App), entrez un nom et créez la solution.

## 2. Placer les textes dans un fichier {#texts}

Cliquez avec le bouton droit sur le projet, choisissez Ajouter > Nouvel élément et créez un fichier de ressources vide nommé Text.resx. Ouvrez-le comme texte et ajoutez ces lignes au-dessus de \</root> :

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Marquez ensuite cette étape comme terminée.

## 3. Ajouter une langue {#language}

Créez un deuxième fichier de ressources vide nommé Text.fr.resx. Les lettres avant .resx indiquent la langue ; fr désigne le français.

Marquez ensuite cette étape comme terminée.

## 4. Traduire {#translate}

Ouvrez Text.fr.resx et choisissez son onglet « Traducteur ». Greeting y figure comme « Non traduit ». Sélectionnez-le, écrivez la traduction et enregistrez le fichier :

```text
Bonjour, {0} !
```

Si vous omettez la partie entre accolades, le Traducteur signale un problème.

Marquez ensuite cette étape comme terminée.

## 5. Utiliser la traduction {#run}

Remplacez le texte de Program.cs (Program.vb) par ces lignes et appuyez sur F5. Le programme salue en français :

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Sans la ligne contenant CurrentUICulture, un programme suit la langue du système.

## 6. Continuer à apprendre {#more}

Un projet de traduction affiche les textes de nombreux fichiers dans une seule liste, garde les termes identiques et enregistre qui a vérifié un texte.

[Ouvrir le manuel](../../../manual/translation-projects.md)

## En savoir plus {#read-more}

- [Translate .resx files](../../../manual/translator.md)
