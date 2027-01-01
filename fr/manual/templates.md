# Types de projets et langages

**Fichier > Nouveau > Solution** ouvre la fenêtre Nouveau projet. Ses modèles viennent du SDK .NET sélectionné dans **Outils > Options > Général > .NET SDK** ; la liste est donc celle que `dotnet new list` affiche pour ce SDK. Les modèles que vous ajoutez avec `dotnet new install` apparaissent aussi.

La fenêtre comporte deux étapes : vous choisissez d'abord un modèle, puis vous nommez et configurez le projet. Cette page décrit la fenêtre d'OpenDevelop 6.0 sous macOS. Les versions antérieures n'avaient qu'une page.

## Étape 1 : choisir un modèle {#step-1-choose-a-template}

![La première étape de la fenêtre Nouveau projet, avec la recherche restreinte à Console App](../../manual/images/new-project.png)

Chaque modèle est répertorié avec son icône, sa description et une ligne avec ses langages et ses balises, comme `C# · F# · VB · Common · Console`. La ligne sous la liste indique combien de modèles sont affichés.

- **Zone de recherche.** Saisissez une partie d'un nom, un nom court, une description ou une balise, comme `console` ou `blazor`. La zone affiche le raccourci Ctrl+E, que je n'ai pas essayé. Avec `console`, la ligne indiquait « 1 of 238 template(s) match. » Quand l'IDE fonctionne dans une autre langue, les modèles du SDK ont des noms dans cette langue si le SDK les a. La zone ne trouve alors plus le nom anglais, mais toujours le nom court, comme `console`, `classlib`, `xunit` ou `webapi`.
- **Côté gauche.** **Type de projet** restreint la liste à un groupe : **Console**, **Bureau**, **Web**, **Mobile**, **Bibliothèque**, **Test**, **Cloud et services**, **AI** ou **Autres**. **Plateforme** la restreint aux modèles pour **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** ou **Tizen**. **Tous les types de projet** montre tout ; sur la version utilisée pour cette page, cela faisait 55 entrées. Après la création d'un projet, une entrée **Récents** en haut répertorie les modèles utilisés. La fenêtre mémorise aussi le groupe choisi en dernier.
- **Zone de langage.** La zone à côté du champ de recherche filtre par langage. Elle commence sur **Tous les langages**. Je n'ai pas pu vérifier les choix qu'elle propose, car l'outil de test ne peut pas lire sa liste ouverte.

Sélectionnez un modèle et choisissez **Suivant**.

## Étape 2 : configurer le projet {#step-2-set-up-the-project}

![La deuxième étape de la fenêtre Nouveau projet pour Console App](../../manual/images/new-project-configure.png)

Le titre nomme le modèle et son langage, par exemple « Configure your new project: Console App (C#) ».

1. Saisissez le **Nom du projet** et vérifiez l'**Emplacement**, surtout la première fois. Le **Nom de la solution** suit le nom du projet tant que vous ne le changez pas. La ligne en bas, **Create in**, montre le dossier qui sera créé.
2. Laissez **Créer un répertoire pour la solution** sélectionné pour placer le fichier solution dans son propre dossier.
3. **Langage** montre le langage du modèle, avec la version de .NET, par exemple `C# (.NET 10)`.
4. Définissez au besoin les **Options du modèle**. Ce sont les options du modèle lui-même. Console App, par exemple, propose **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** et **Enable native AOT publish**. **Options de modèle supplémentaires (avancé)** accepte toute autre option, telle que vous la saisiriez après `dotnet new`.
5. Choisissez **Créer**. Avec un nom de projet vide, le bouton est désactivé. **Précédent** revient à la première étape.

Quand j'ai choisi **Créer**, OpenDevelop a écrit `HelloWorld.slnx` et le dossier du projet. Avant d'ouvrir la solution, il m'a demandé si je faisais confiance au dossier ; voir [Votre premier projet](first-project.md#open-a-project-you-already-have).

## Projets qui ne sont pas des projets .NET {#folder-projects}

À partir de la version 6.0.1, Nouveau projet peut aussi créer un projet qu'une solution ne peut pas contenir, par exemple un projet Lazarus. OpenDevelop n'a pas lui-même de modèle de ce type ; il vient d'une extension, ou vous l'avez ajouté avec `dotnet new install`.

Pour un tel modèle, OpenDevelop n'écrit pas de solution et masque les champs de la solution. Le nouveau projet s'ouvre comme un dossier, comme avec [Ouvrir un dossier](projects.md#open-a-folder). Laissez **Créer un répertoire pour le projet** coché pour placer le projet dans un dossier à son nom ; sinon, les fichiers vont directement à l'emplacement choisi. Ces modèles ne sont pas proposés lorsque vous ajoutez un projet à une solution ouverte.

Si vous écrivez un tel modèle, donnez-lui la balise `"opens": "folder"` dans son `template.json`.

## Quel modèle pour quel travail {#which-template-for-which-job}

| Vous voulez | Cherchez |
|---|---|
| Un programme en ligne de commande | **Console App** |
| Une bibliothèque pour partager du code | **Bibliothèque de classes** |
| Une application de bureau Windows | **WPF Application** ou **Windows Forms App** ; voir [Frameworks d'interface utilisateur](../ui-framework/README.md) |
| Une application WPF pour Windows, macOS et Linux | **WPF Application (OpenAvalon)**. Essayé sous macOS : il se génère, démarre avec F5 et s'ouvre dans le concepteur |
| Un site ou un service web | Les modèles **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Des tests | Les projets de test **xUnit**, **MSTest** ou **NUnit** ; voir [Tests unitaires](unit-testing.md) |
| Une application pour téléphone ou multiplateforme | **.NET MAUI**, **Avalonia**, **Uno Platform** |

À partir de la version 6.0.1, sous macOS et Linux, les modèles WPF et Windows Forms de Microsoft figurent en dernier dans la liste, portent la mention **Windows uniquement** et indiquent le modèle OpenAvalon qui fonctionne partout. Quand vous y créez un tel projet, OpenDevelop demande s'il faut ajouter `EnableWindowsTargeting`, dont le projet a besoin pour se compiler hors de Windows. **Annuler** revient à la fenêtre.

Les concepteurs pour WPF et Windows Forms sont décrits dans [Concepteurs visuels](designers.md).
