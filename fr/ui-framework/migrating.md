# Migrer un programme WPF ou Windows Forms

Pour de nombreux programmes, la migration vers [OpenAvalon](openavalon.md) tient en une ligne du fichier projet. Cette page le fait dans OpenDevelop avec deux petits exemples. Les images viennent de macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Exécuter un programme WPF ou Windows Forms sur tous les systèmes](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Avant de commencer {#before-you-start}

- Utilisez OpenDevelop 6.0.0 ou plus récent.
- Validez votre travail, afin de pouvoir revenir en arrière.
- Le fichier projet doit être au format SDK : sa première ligne nomme un `Sdk`. [Convertissez d'abord un ancien projet](../manual/projects.md#sdk-style) sous Windows.
- Le projet doit cibler .NET 10 ou .NET 11. S'il cible le .NET Framework ou un .NET plus ancien, mettez-le d'abord à niveau sous Windows et vérifiez qu'il fonctionne toujours.
- Recherchez les éléments décrits dans [Ce qui demande plus de travail](#what-needs-more-work).

## WPF {#wpf}

L'exemple est [TipCalculator](../../ui-framework/samples/TipCalculator), une fenêtre avec une zone de texte, un curseur et une liaison de données.

### 1. Ouvrir le projet {#1-open-the-project}

Choisissez **Fichier > Ouvrir > Projet/Solution** et sélectionnez `TipCalculator.csproj`. Sous macOS et Linux, la vue de conception de `MainWindow.xaml` indique qu'elle ne peut pas afficher un projet pour le WPF de Microsoft :

![La vue de conception indique que le projet utilise Microsoft WPF, qui ne fonctionne que sous Windows](../../ui-framework/images/wpf-before.png)

**Construire > Construire la solution** échoue là aussi. Le volet **Liste d'erreurs** indique qu'un projet qui cible Windows ne peut pas être généré sur ce système d'exploitation. Sous Windows, les deux fonctionnent.

### 2. Changer le SDK {#2-change-the-sdk}

Faites un clic droit sur le projet dans le volet **Projets** et choisissez **Modifier le fichier projet**. Changez la première ligne et rien d'autre :

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Enregistrez le fichier. OpenDevelop recharge le projet.

![Le fichier projet avec la nouvelle première ligne, et les erreurs de la dernière génération en dessous](../../ui-framework/images/wpf-project-file.png)

Le framework cible reste `net10.0-windows`, et `UseWPF` reste aussi. Le programme s'exécute toujours sur tous les systèmes.

### 3. Générer et regarder la fenêtre {#3-build-and-look-at-the-window}

Choisissez **Construire > Construire la solution**. La première génération télécharge OpenAvalon. La vue de conception de `MainWindow.xaml` montre alors la fenêtre, et la ligne en dessous nomme OpenAvalon :

![La vue de conception montre la fenêtre de la calculatrice de pourboire](../../ui-framework/images/wpf-after.png)

### 4. L'exécuter {#4-run-it}

Choisissez **Déboguer > Exécuter sans débogueur**. Les fichiers XAML et C# sont toujours les mêmes qu'avant.

## Windows Forms {#windows-forms}

L'exemple est [Notes](../../ui-framework/samples/Notes), un formulaire avec une zone de texte, un bouton et une liste. Les étapes sont les mêmes, et c'est la même ligne :

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` et le framework cible restent tels quels.

Après la génération, la vue de conception montre le formulaire :

![La vue de conception montre le formulaire du programme de notes](../../ui-framework/images/winforms-after.png)

## Solutions à plusieurs projets {#solutions-with-several-projects}

Écrivez la version une seule fois, dans un fichier `global.json` du dossier de la solution :

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Les projets utilisent alors `Sdk="OpenAvalon.Sdk"` sans version. Si vous avez déjà un `global.json`, ajoutez-y la partie `msbuild-sdks`. Modifiez tous les projets qui utilisent WPF ou Windows Forms. Les projets qui n'utilisent ni l'un ni l'autre restent tels quels.

## Si l'éditeur affiche encore des erreurs {#if-the-editor-still-shows-errors}

Générez la solution. L'éditeur peut signaler comme erreurs les types du nouveau SDK et d'autres noms tant qu'une génération n'a pas téléchargé les packages et créé le code manquant.

## Ce qui demande plus de travail {#what-needs-more-work}

Un programme qui se génère n'est pas terminé. Ces éléments dépendent de Windows ; examinez-les un par un :

| Votre programme utilise | À quoi s'attendre |
|---|---|
| Des fonctions Windows via `DllImport`, des handles de fenêtre (`HWND`) ou COM | Elles n'existent pas sous macOS et Linux. Remplacez-les, ou ne les appelez que sous Windows. |
| `D3DImage`, Direct3D ou des contrôles natifs dans une fenêtre | Non portable. Prévoyez un remplacement. |
| L'impression dans un programme WPF | Utilise CUPS sous macOS et Linux. Testez-la avec vos propres documents. |
| L'impression dans un programme Windows Forms | Ne fonctionne que sous Windows. À partir de 12.0.0-preview.225, l'aperçu avant impression s'ouvre aussi sous macOS et Linux, mais son bouton **Print** y échoue. |
| `NotifyIcon`, une icône dans la zone de notification | Le programme s'exécute sous macOS et Linux, mais aucune icône n'y apparaît. N'en faites pas le seul moyen d'ouvrir ou de fermer une fenêtre. |
| `RenderTargetBitmap`, par exemple pour enregistrer une fenêtre sous forme d'image | A fonctionné dans un petit programme sous macOS. Testez-le sur les autres systèmes. |
| Lecteurs d'écran et autres outils d'accessibilité | Partiel sous Windows et macOS, et rien sous Linux pour l'instant. |
| Bibliothèques d'autres sociétés | Beaucoup fonctionnent sans modification. Testez chacune, surtout si elle appelle elle-même Windows. |
| Chemins de fichiers | Utilisez `Path.Combine`. Les noms de fichiers sont sensibles à la casse sur la plupart des systèmes Linux. |

[Ce qu'OpenAvalon fournit](openavalon.md#what-openavalon-provides) donne l'état de chaque élément.

Testez ensuite le programme sur chaque système que vous voulez prendre en charge.

Si quelque chose fonctionne avec la version de Microsoft et pas ici, veuillez [ouvrir une issue](README.md#getting-help) avec un petit programme qui le montre.

J'ai essayé les deux exemples dans une version de test de 6.0.0 sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE : avec .NET 11, ils se sont générés, ouverts dans le concepteur et ont démarré. Avec .NET 10, ils se sont générés et ont démarré. C'était avec 12.0.0-preview.220. Avec 12.0.0-preview.242, je les ai seulement générés. Je n'ai pas essayé Windows et Linux.
