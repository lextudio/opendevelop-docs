---
description: Utilisez l'IDE gratuit OpenDevelop dans Chrome ou Edge sans l'installer. Ce qui fonctionne, ce qui ne fonctionne pas, où le navigateur conserve vos fichiers et comment ne pas les perdre.
---

# OpenDevelop dans le navigateur

La version web est l'IDE dans une page web : [ide.opendevelop.net](https://ide.opendevelop.net/). Il n'y a rien à installer, pas même .NET. L'éditeur, le compilateur et vos programmes s'exécutent dans le navigateur, sur votre ordinateur. [Créez un nouveau projet](#make-a-project) chaque fois que vous voulez essayer une idée. Vous pouvez aussi [ouvrir un dépôt GitHub](#open-a-repository) par son adresse.

::: warning Ceci est une préversion
C'est une version de développement. Elle peut être plus récente que la dernière version publiée et n'est pas aussi stable que la version de bureau. Conservez les projets importants dans [un dossier de votre ordinateur](#where-your-files-are) ou envoyez-les sur GitHub. Pour le travail quotidien, [installez OpenDevelop](installation.md).
:::

## Quand utiliser la version de bureau {#desktop-version}

La version web convient pour essayer à tout moment une idée dans un nouveau projet, pour explorer un dépôt et pour de petits programmes. [Installez la version de bureau](installation.md) lorsque vous voulez :

- exécuter des programmes ASP.NET Core ou des tests unitaires
- modifier le code pendant l'exécution du programme, avec le Rechargement à chaud
- publier un programme
- travailler avec des agents de codage dans le volet **Chat**, ou installer des AddIns
- utiliser un serveur Git autre que GitHub

[Ce tableau](../features/mobile-and-web.md#at-a-glance) compare toutes les versions, et [la liste ci-dessous](#what-does-not-work) donne les détails.

## Open source, sans serveur caché {#open-source}

- **Tout le monde peut obtenir le code.** OpenDevelop est open source sous licence MIT, version web comprise : voici [son code source](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) et voici [le site fini](https://github.com/lextudio/opendevelop-web). Vous pouvez le lire, le générer, le modifier et [le placer sur votre propre serveur](web-server.md). L'historique du dépôt du site nomme le commit d'OpenDevelop à partir duquel chaque mise à jour a été générée.
- **Tout le travail sur un programme, en une seule page.** Créez un projet ou clonez-en un, modifiez-le, concevez ses fenêtres, générez-le, exécutez-le, déboguez-le et envoyez vos changements. [Le tableau ci-dessous](#project-types) indique ce qui fonctionne pour chaque type de projet.
- **Tout s'exécute dans le bac à sable du navigateur.** L'IDE, les compilateurs et vos programmes sont du WebAssembly dans Chrome ou Edge. Il n'y a aucun compte chez nous.
- **Le serveur fait deux choses.** Il envoie les fichiers du site. Et quand vous utilisez Git avec GitHub, il transmet les requêtes de Git, parce que GitHub ne répond pas aux pages d'autres sites. Ce que vous clonez ou envoyez passe alors par lui, mais il n'a aucun code qui le stocke. La [page sur la confidentialité](../privacy.md#opendevelop-in-the-browser) indique ce que Cloudflare peut journaliser. Vous pouvez aussi lire [son programme](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Vous n'avez pas à nous croire sur parole. Ouvrez les outils de développement du navigateur et regardez l'onglet **Network**. En dehors du site lui-même, l'IDE contacte nuget.org et les sources de packages que vous avez ajoutées, lorsque vous recherchez ou restaurez des packages. Les requêtes de Git vont au site, à des adresses qui commencent par `/github/`. Un programme que vous exécutez peut contacter d'autres serveurs de lui-même. Voir la [page sur la confidentialité](../privacy.md#opendevelop-in-the-browser).

## Ce qu'il vous faut {#what-you-need}

- Un Chrome ou un Edge à jour sur un ordinateur, avec l'accélération graphique activée. Firefox, Safari et les téléphones ne fonctionnent pas.
- Un écran de 1440 × 900 ou plus. Pour les concepteurs, 1920 × 1080 est préférable. Ce sont les tailles après la mise à l'échelle de votre système : un écran de 2880 × 1800 à 200 % compte comme 1440 × 900. La page ne démarre pas sur un écran dont le plus petit côté est inférieur à 500.
- Une bonne connexion pour la première visite : environ 90 Mo avant que la fenêtre ne s'affiche, et environ 130 Mo de plus à l'ouverture du premier projet, pour le SDK .NET, la génération et le service C#. Ces chiffres sont calculés à partir des fichiers du site. Le navigateur conserve les fichiers ; les visites suivantes démarrent donc plus vite.

Sur un écran plus petit, faites de la place au concepteur : activez le [masquage automatique](windows.md) pour des volets comme **Sortie** et **Modifications Git**, ou fermez-les.

Si le navigateur ou l'écran ne peut pas exécuter OpenDevelop, la page indique ce qui manque avant le début du gros téléchargement et renvoie vers la version de bureau.

## Essayer une idée dans un nouveau projet {#make-a-project}

Quand vous voulez essayer quelque chose, créez un nouveau projet. Il n'exige ni connexion, ni installation, ni dossier de votre ordinateur. Choisissez le modèle qui convient :

| Pour essayer | Modèle |
|---|---|
| Un bout de code, un algorithme ou un package NuGet | **Console App** |
| Une fenêtre avec XAML | **OpenAvalon WPF Application** |
| Un formulaire avec des contrôles | **OpenAvalon Windows Forms App** |
| Du code que partagent plusieurs programmes | **Bibliothèque de classes** |

Chacun existe pour C#, Visual Basic et F#. [Ce tableau](#project-types) indique ce qui fonctionne pour chacun.

Pour un programme console, voici les étapes. Elles diffèrent de [celles de la version de bureau](first-project.md).

1. Choisissez **Fichier > Nouveau > Solution**, sélectionnez **Console App** et choisissez **Suivant**. Si la liste est courte, elle ne contient que les modèles déjà utilisés : choisissez **Tous les types de projet**.
2. Saisissez le nom `HelloWorld`. Conservez l'emplacement `/home/OpenDevelop Projects`, qui est dans le navigateur, ou saisissez un dossier de votre ordinateur sous `/folders` : voir [ci-dessous](#open-a-folder-of-your-computer).
3. Laissez **Créer un répertoire pour la solution** sélectionné et choisissez **Créer**. Un projet placé directement dans `/home` ou `/folders` ne se génère pas.
4. Avec le premier projet, la page télécharge le SDK .NET et affiche **Loading the .NET SDK…**. Attendez que le projet soit dans le volet **Projets**. Son fichier source principal s'ouvre alors.
5. Appuyez sur Ctrl+F5. Le programme est généré et s'exécute dans le volet **Terminal**, car il n'y a pas de fenêtre de console.
6. Appuyez sur F5 pour le déboguer. Le débogueur est conçu pour le navigateur, et il [en fait moins](#what-does-not-work) que celui de la version de bureau.

Chrome et Edge se réservent certains raccourcis, comme Ctrl+N, Ctrl+T et Ctrl+W. Utilisez les menus pour ces commandes.

Un projet WPF ou Windows Forms démarre de la même manière. Sa fenêtre ou son formulaire s'ouvre dans le concepteur, sauf pour un formulaire en F#, et [le programme s'exécute dans un onglet à part](#run-a-wpf-program).

Pour essayer un package, choisissez **Projet > Gestion des packages...**. Pour conserver le projet, [copiez-le sur votre disque ou envoyez-le](#where-your-files-are).

### Si vous apprenez le C# {#learn-csharp}

Vous pouvez écrire et exécuter votre premier programme sans configurer un ordinateur pour cela. Il ne vous faut ni Visual Studio, ni Visual Studio Code, ni SDK .NET, ni compte : ouvrez la page, créez une **Console App** et appuyez sur Ctrl+F5. La complétion, les marques d'erreur et un débogueur avec points d'arrêt sont là dès le départ. Cela aide aussi sur un ordinateur où vous ne pouvez pas installer de programmes, s'il a Chrome ou Edge.

Visual Studio Code a aussi une version web, mais elle est faite pour lire et modifier du code. Sa [documentation](https://code.visualstudio.com/docs/setup/vscode-web) indique que le terminal et le débogueur n'y sont pas disponibles, et recommande l'application de bureau, GitHub Codespaces ou un tunnel vers un autre ordinateur pour exécuter du code. OpenDevelop génère, exécute et débogue votre programme dans la page elle-même, sans aucun ordinateur derrière.

Avant de commencer, sachez ceci : la première visite est [un gros téléchargement](#what-you-need), et vos programmes ne sont que dans ce navigateur tant que vous ne les [enregistrez pas ailleurs](#where-your-files-are).

## Essayer un exemple {#try-a-sample}

1. Choisissez **Fichier > Ouvrir > Projet/Solution**. La fenêtre s'ouvre dans le dossier `samples`.
2. Ouvrez `Menu` et sélectionnez `Menu.csproj`. OpenDevelop demande si vous faites confiance au dossier ; choisissez **Approuver le dossier**.
3. Appuyez sur Ctrl+F5. Le programme est généré et s'exécute dans le volet **Terminal**, où il vous demande votre nom.
4. Pour le déboguer, posez un point d'arrêt dans `Program.cs` et appuyez sur F5. Voir [Débogage](debugging.md).

Les autres exemples sont `FSharp`, `VisualBasic` et `Mouse`.

## Ouvrir un dépôt GitHub {#open-a-repository}

### Depuis l'IDE {#from-the-ide}

1. Choisissez **Fichier > Ouvrir un dépôt GitHub**, ou le bouton de la Page de démarrage.
2. [Connectez-vous](#github-sign-in). La fenêtre répertorie alors vos dépôts.
3. Sélectionnez-en un, ou saisissez `owner/name` ou une adresse de github.com dans **Dépôt**. Vous pouvez choisir une autre branche.
4. Choisissez **Cloner**. OpenDevelop clone le dépôt avec ses sous-modules et l'ouvre.

### Par une adresse {#by-an-address}

Placez le propriétaire et le nom du dépôt après `https://ide.opendevelop.net/open/` :

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Ouvrez cette adresse dans Chrome ou Edge. Pendant le chargement de l'IDE, la page vous demande de vous connecter à GitHub. Choisissez **Se connecter** et autorisez l'application **OpenDevelop Web** dans la fenêtre qui s'ouvre. Voir [Se connecter à GitHub](#github-sign-in).
2. Le dépôt est cloné avec ses sous-modules, et la page montre la progression. **Annuler** l'arrête.
3. OpenDevelop demande si vous faites confiance au dossier. Il ouvre ensuite la solution. S'il n'y en a pas, il ouvre un projet ou le README.

Le clone est dans `/home/repos/<owner>/<repository>`, dans le navigateur. Si vous ouvrez de nouveau la même adresse, OpenDevelop ouvre ce clone avec vos changements et ne le télécharge pas à nouveau. Pour obtenir les nouveaux commits, utilisez `git pull`.

### Créer un lien vers votre propre dépôt {#link-to-your-repository}

Avec une telle adresse dans votre README, d'autres peuvent ouvrir votre projet sans rien installer. Copiez cette ligne et mettez le propriétaire et le nom de votre dépôt :

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Les visiteurs ont besoin de Chrome ou d'Edge sur un ordinateur et doivent se connecter à GitHub, même pour un dépôt public. Dites-le à côté du lien.
- Ouvrez d'abord le lien vous-même et générez le projet. [Tous les projets ne fonctionnent pas](#project-types).

## Utiliser Git {#git}

[Modifications Git et Git Workbench](git.md) fonctionnent comme dans la version de bureau : indexez, validez, comparez des fichiers et consultez l'historique. Vous pouvez aussi saisir des commandes `git` dans le volet **Terminal**. C'est [Git lui-même](https://github.com/lextudio/web-git), version 2.98, dans la page. Avant votre premier commit, indiquez à Git qui vous êtes, et utilisez le nom et l'adresse que les commits doivent afficher :

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Ensuite, dans le dossier du dépôt :

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Les branches, `merge`, `rebase`, `stash`, `tag`, `submodule` et les clones avec `--depth` fonctionnent aussi. Ce qui nécessite un autre programme ne fonctionne pas : les hooks, SSH, Git LFS, un pager et un éditeur. Donnez donc le message d'un commit avec `-m`.

Quand vous et quelqu'un d'autre avez tous deux fait des commits, `git pull` demande comment les réunir. Utilisez `git pull --rebase` ou `git pull --no-rebase`.

Pour utiliser Git dans un nouveau projet, saisissez `git init` dans son dossier. Les nouveaux projets n'ont pas de `.gitignore` ; créez-en un avec les lignes `bin/`, `obj/` et `.od/` avant le premier `git add .`.

- Seuls les dépôts de github.com fonctionnent, par HTTPS. Une adresse SSH de GitHub est utilisée comme une adresse HTTPS.
- Il n'y a pas de Git dans [un dossier de votre ordinateur](#open-a-folder-of-your-computer), parce que son `.git` reste hors de la page. Utilisez-y le Git de votre ordinateur.
- L'ensemble du dépôt doit tenir dans la mémoire du navigateur, et un envoi peut faire environ 100 Mo au plus.
- Un dépôt qui s'ouvre peut quand même ne pas se générer. Avec un projet Uno Platform, la restauration des packages a manqué de mémoire.

### Se connecter à GitHub {#github-sign-in}

Tout ce qui va vers GitHub nécessite une connexion : le clonage, même d'un dépôt public, `git pull` et `git push`. La page la demande quand elle est nécessaire, et vous vous connectez sur la page de GitHub elle-même. Vous pouvez aussi vous connecter vous-même : choisissez **Se connecter** à l'extrémité droite de la rangée des menus. Un tableau montre ce qui fonctionne sans connexion et avec une connexion. Ensuite, votre photo et votre nom s'y trouvent, avec un menu pour gérer l'accès et vous déconnecter.

**OpenDevelop Web** est une GitHub App, et le site ne conserve ni compte ni mot de passe. La connexion n'est que dans la mémoire de la page. Elle prend fin quand vous fermez ou rechargez la page, et au bout de huit heures au plus.

| Pour | Il vous faut |
|---|---|
| Cloner un dépôt public | La connexion |
| Cloner un dépôt privé | La connexion, et l'application installée pour ce dépôt |
| Envoyer (push) | La connexion, l'application installée pour ce dépôt et le droit d'y écrire |

Quand l'application n'est pas installée pour un dépôt, choisissez **Gérer l'accès aux dépôts** dans le menu sous votre nom. Le message d'erreur de `git` contient aussi l'adresse. GitHub vous permet de choisir les dépôts que l'application peut utiliser. Pour modifier le dépôt de quelqu'un d'autre, créez-en d'abord une copie (fork) sur GitHub, puis ouvrez votre copie.

Vous n'avez pas besoin de connexion pour les nouveaux projets, les dossiers de votre ordinateur, les commits, ni pour modifier, générer, exécuter et déboguer.

Les développeurs ont testé **Se connecter** et **Ouvrir un dépôt GitHub** avec un programme qui tient lieu de GitHub, pas encore avec GitHub lui-même.

## Quels projets fonctionnent {#project-types}

**Fichier > Nouveau > Solution** propose tous les types de ce tableau sauf les deux derniers. Une nouvelle application console ou bibliothèque est pour .NET 11, et un nouveau programme WPF pour .NET 10, sauf si vous choisissez un autre **Framework**. Les deux types s'exécutent.

| Projet | Modifier | Générer | Concevoir | Exécuter | Déboguer |
|---|---|---|---|---|---|
| **Console App** en C#, Visual Basic ou F# | Oui | Oui | | Oui, dans le volet **Terminal** | Oui |
| **Bibliothèque de classes** en C#, Visual Basic ou F# | Oui | Oui | | Depuis un programme qui l'utilise | Depuis un programme console qui l'utilise |
| **OpenAvalon WPF Application** en C# ou Visual Basic | Oui | Oui | Oui | Oui, dans [un onglet à part](#run-a-wpf-program) | [Oui](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** en F# | Oui | Oui | Non essayé | Oui, dans [un onglet à part](#run-a-wpf-program) | [Oui](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** en C# ou Visual Basic | Oui | Oui | [Oui](#design-a-form) | Oui, dans [un onglet à part](#run-a-wpf-program) | [Oui](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** en F# | Oui | Oui | Non, écrivez le formulaire dans le code | Oui, dans [un onglet à part](#run-a-wpf-program) | [Oui](#debug-a-wpf-program) |
| Projets de test (xUnit, NUnit, MSTest) | Oui | Oui | | Non | Non |
| ASP.NET Core et Node.js | En texte | Non | | Non | Non |

Vous pouvez ouvrir des projets existants des deux derniers types, mais utilisez la [version de bureau](installation.md) pour les exécuter.

## Concevoir un formulaire Windows Forms {#design-a-form}

Un nouveau projet Windows Forms ouvre son formulaire dans le [concepteur](designers.md#windows-forms-programs), avec le code source en dessous. Faites glisser des contrôles du volet **Boîte à outils** sur le formulaire, modifiez-les dans le volet **Propriétés** et double-cliquez sur un bouton pour écrire son gestionnaire de clic.

- **Générez une fois un nouveau projet.** D'ici là, une ligne sous le formulaire peut indiquer que le type `System.ComponentModel.Container` est introuvable. La génération la fait disparaître.
- Les contrôles de votre propre projet apparaissent aussi dans le formulaire après une génération.

## Exécuter un programme WPF ou Windows Forms {#run-a-wpf-program}

Appuyez sur Ctrl+F5 ou choisissez **Déboguer > Exécuter sans débogueur**. Le programme s'ouvre dans un nouvel onglet du navigateur.

- Si aucun onglet ne s'ouvre, le navigateur l'a bloqué. Cliquez sur le lien **Show** suivi du nom du programme, qui apparaît alors dans la page de l'IDE.
- Toutes les fenêtres du programme sont dans ce seul onglet. Le programme se termine quand vous fermez sa dernière fenêtre ou l'onglet.
- Les fichiers que le programme a modifiés reviennent à l'IDE quand il se termine ainsi. Si vous l'arrêtez depuis l'IDE, ces modifications sont perdues.
- Un onglet en arrière-plan reste immobile ; un programme que vous ne déboguez pas attend donc pendant que vous regardez l'IDE.
- La version d'OpenAvalon propre à la page dessine les fenêtres, et non la version que nomme votre projet.
- Pour Windows Forms, l'onglet est l'écran : chaque formulaire y a une barre de titre, et vous pouvez l'y déplacer, redimensionner, agrandir et réduire, mais pas l'en sortir. Le glisser-déposer fonctionne à l'intérieur du programme, pas depuis ou vers d'autres fenêtres.

### Déboguer un programme WPF ou Windows Forms {#debug-a-wpf-program}

Appuyez sur F5. Le programme s'ouvre dans une fenêtre de navigateur à part, afin que vous puissiez la placer à côté de l'IDE. Les points d'arrêt, les variables locales et le pas à pas fonctionnent comme dans un programme console, et la fenêtre du programme ne reçoit aucune saisie pendant que le programme est arrêté. Maj+F5 termine le programme et ferme sa fenêtre.

**Déboguer > Interrompre** n'arrête un tel programme que lorsqu'il se passe quelque chose dans sa fenêtre, par exemple quand vous cliquez sur un bouton.

Dans un projet F# pour WPF, une erreur dans le XAML n'apparaît que dans la sortie de la génération. Le volet **Liste d'erreurs** indique seulement que la génération a échoué.

## Ouvrir un dossier de votre ordinateur {#open-a-folder-of-your-computer}

1. Choisissez **Fichier > Ouvrir > Projet/Solution**, puis **Open a folder of this computer...**. Vous pouvez aussi déposer le dossier sur la page.
2. Le navigateur demande si la page peut voir et modifier les fichiers. Autorisez-le.
3. Le dossier est maintenant dans `/folders`, sous son propre nom. Ouvrez-y votre projet.

Ce que vous enregistrez est écrit sur votre disque, et ce que d'autres programmes y modifient arrive dans la page. Si un fichier a changé des deux côtés, OpenDevelop demande lequel conserver. Si vous supprimez plus de dix fichiers, il demande confirmation avant de les supprimer sur le disque.

- `bin`, `obj`, `.git` et `node_modules` ne sont pas échangés. Il n'y a donc [pas de Git](#git) dans un tel dossier.
- Un dossier peut contenir jusqu'à 20 000 fichiers et 1 Go. Les fichiers de plus de 100 Mo sont laissés de côté.
- À la visite suivante, le navigateur peut redemander l'autorisation.

## Où se trouvent vos fichiers {#where-your-files-are}

| Fichiers | Où | Quand ils disparaissent |
|---|---|---|
| Un dossier de votre ordinateur que vous avez ouvert | Sur votre disque | Comme avec tout autre programme |
| Tout le reste : nouveaux projets, clones de dépôts, packages, paramètres | Dans ce navigateur, sur cet ordinateur, pour cette adresse | Quand vous supprimez les données du navigateur pour `ide.opendevelop.net`, ou fermez une fenêtre privée |

**Effacer les données du site supprime vos projets et vos clones, avec tous les commits que vous n'avez pas envoyés.** Rien n'est stocké sur un serveur de notre part ; personne ne peut donc les récupérer, et un autre navigateur ou ordinateur ne les affiche pas. Envoyez vos commits avec `git push`, ou copiez à temps le projet sur votre disque. Pour déplacer un projet du navigateur vers votre disque, ouvrez un dossier de votre ordinateur et copiez le projet dans le volet **Terminal**, par exemple avec `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Utilisez un seul onglet. Un deuxième indique qu'OpenDevelop est ouvert dans un autre onglet et ne conserve pas vos modifications.

## Ce qui fonctionne {#what-works}

- Modifier du C# et du Visual Basic avec complétion et marques d'erreur. F# n'a que la coloration.
- Générer, exécuter et déboguer des programmes console en C#, Visual Basic et F#, avec points d'arrêt conditionnels, pas à pas, pile des appels, variables et exceptions.
- Concevoir des fenêtres WPF de projets qui utilisent [OpenAvalon](../ui-framework/use-openavalon.md), et [exécuter et déboguer ces programmes](#run-a-wpf-program) en C#, Visual Basic et F#. Le concepteur n'a pas été essayé avec des projets F#.
- [Concevoir des formulaires Windows Forms](#design-a-form) en C# et Visual Basic, et [exécuter et déboguer les programmes](#run-a-wpf-program) en C#, Visual Basic et F#, dans des projets qui utilisent OpenAvalon.
- [Cloner un dépôt GitHub](#open-a-repository) et [utiliser Git](#git) dans l'IDE et dans le volet **Terminal**.
- Restaurer des packages NuGet depuis nuget.org. Une autre source de packages ne fonctionne que si elle permet aux pages web de la lire (CORS).
- Examiner des assemblys avec le [décompilateur](assemblies.md). Pour obtenir le code, faites un clic droit sur le dossier **Code source** de l'assembly et choisissez **Télécharger le code source (.zip)**. Le fichier contient tous les fichiers C#, mais pas de fichier projet ni de ressources ; vous ne pouvez donc pas le générer tel quel.
- Utiliser le volet **Terminal** avec un petit ensemble de commandes, dont `dotnet build` et `dotnet run`. Saisissez `help` pour voir les autres.

## Ce qu'a la version de bureau et qui manque ici {#what-does-not-work}

- **Votre programme :** les programmes ASP.NET Core ne s'exécutent pas. Un programme ne peut pas en démarrer d'autres ni ouvrir des sockets réseau. Il n'y a pas de `dotnet publish` : pour publier un programme, utilisez la version de bureau. Les fichiers C# sans projet ne s'exécutent pas.
- **Débogueur :** pas de Rechargement à chaud, pas d'attachement, pas d'images mémoire, pas de **Set Next Statement**, pas de lambdas dans les espions, et pas de pas à pas dans du code sans symboles, comme .NET lui-même.
- **Tests :** le volet **Tests unitaires** ne les exécute pas.
- **Git :** le seul serveur est [GitHub](#git), et il n'y a ni hooks, ni SSH, ni Git LFS.
- **Outils :** pas de Chat, de C# et F# Interactive, d'outils Android et iOS, ni de serveurs de langage pour d'autres langages. Vous ne pouvez pas installer d'AddIns.
- **SDK :** la page a un seul SDK .NET 11. Vous ne pouvez pas en choisir un autre.

## Fichiers projet qui interrogent le système {#msbuild}

Un projet peut avoir des conditions sur le système d'exploitation et des étapes qui démarrent d'autres programmes. Dans la version web, MSBuild voit ceci :

| Expression | Valeur |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, aussi avec `'Linux'` ou `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Le séparateur de dossiers est `/`. Ne vous fiez pas ici à `$(NETCoreSdkRuntimeIdentifier)` : sa valeur ne dit rien du navigateur et peut changer.

Une condition comme `'$(OS)' != 'Windows_NT'` est donc vraie, mais il n'y a ni shell ni commande système. Une tâche `Exec`, ou une autre tâche qui démarre un programme comme Git ou npm, échoue avec l'erreur MSB6003, qui indique que `sh` n'a pas pu être exécuté. Avec `ContinueOnError="true"`, c'est un avertissement, et la génération continue.

Pour omettre une telle étape dans la version web uniquement, interrogez la présence du navigateur :

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Sur le bureau, l'étape s'exécute comme avant. J'ai vérifié les valeurs ci-dessus, cette condition et l'erreur sur le site public le 26 décembre 2026, avec le SDK .NET 11.0.101, et la condition aussi sous macOS, où l'étape s'exécute.

## N'exécutez que du code en lequel vous avez confiance {#only-run-code-that-you-trust}

Un programme n'obtient que les fichiers de la solution ouverte. Mais il s'exécute à la même adresse que l'IDE, et un code qu'il contient qui utilise les fonctions propres du navigateur peut lire et modifier tout ce que le navigateur conserve pour cette adresse : vos autres projets qui s'y trouvent et les paramètres. Examinez donc un projet venant de quelqu'un d'autre avant de l'exécuter, comme vous le feriez sur le bureau. Voir [Pourquoi OpenDevelop demande si vous faites confiance à un dossier](workspace-trust.md).

## S'il s'arrête {#if-it-stops}

- Quand OpenDevelop s'arrête à cause d'une erreur, la page redémarre d'elle-même. Si cela arrive deux fois en trois minutes, elle propose **Start again** et **Start with nothing open**.
- Les fichiers enregistrés sont conservés. Le texte que vous n'aviez pas enregistré revient aussi, même après la fermeture de l'onglet. Le texte qui n'a pas pu être récupéré est dans un dossier `/home/unsaved-` avec l'heure dans son nom.
- Quand il y a une nouvelle version du site, la page le signale. **Load it now** conserve vos fichiers.

## Utiliser votre propre serveur {#use-your-own-server}

Vous pouvez [placer la version web sur votre propre serveur](web-server.md), par exemple pour décider vous-même quand elle change.

## Licences et confidentialité {#licenses-and-privacy}

Voir les [licences](https://ide.opendevelop.net/licenses/) de tout ce que la page envoie. Git a sa propre licence, la GPL 2, et [son code source est public](https://github.com/lextudio/web-git) lui aussi. Voir aussi la [page sur la confidentialité](../privacy.md#opendevelop-in-the-browser).

## Ce qui a été essayé {#what-was-tried}

Le 23 décembre 2026, j'ai essayé une version de développement dans Chrome sous macOS : l'exemple, la génération, l'exécution et les points d'arrêt dans les trois langages, un dossier de l'ordinateur, le décompilateur, la mise à jour d'un package, les fichiers enregistrés après un rechargement et le deuxième onglet. Le 26 décembre 2026, j'ai essayé le site public sous macOS, dans un navigateur basé sur Chromium qui fait partie d'un autre programme : l'exemple C# avec un point d'arrêt et le pas à pas, un nouveau projet console, des commandes dans le volet **Terminal** et un nouveau projet WPF en C#. J'ai modifié sa fenêtre dans le XAML, vu le changement dans le concepteur, exécuté le programme et débogué avec un point d'arrêt dans le gestionnaire de clic d'un bouton. Les fichiers étaient toujours là après un rechargement. Ce navigateur ne peut pas ouvrir les dossiers de l'ordinateur et n'a pas ouvert l'onglet du programme de lui-même ; je n'ai donc pas essayé ces deux points sur le site public.

Les développeurs ont aussi exécuté et débogué un programme WPF en C# sur le site public, dans Ardia, un autre navigateur basé sur Chromium. En F#, ils ont exécuté et débogué un tel programme sur le site fini avant sa publication. Ils n'ont pas débogué de programme WPF en Visual Basic. Le reste de cette page provient du code source de la version web et de ses développeurs, dont les tests automatiques couvrent aussi le concepteur WPF et l'exécution d'un programme WPF. Edge, Windows et Linux n'ont pas été essayés. Le 27 décembre 2026, j'ai essayé la version suivante sur le site public dans le même navigateur : un dépôt public ouvert par son adresse, `git status`, `git log` et `git pull`, qui n'exigeait pas de connexion à ce moment-là, `dotnet build` et `dotnet run`, et un nouveau projet Windows Forms en C#, qui s'est généré et a affiché son formulaire. Plus tard ce jour-là, la connexion à GitHub a été activée, et j'ai vu la page la demander. Je ne me suis pas connecté.

Le soir de ce jour-là, j'ai essayé sur le site public la version avec le concepteur Windows Forms et Git lui-même : un nouveau projet Windows Forms en C# et un en Visual Basic, avec un bouton glissé depuis le volet **Boîte à outils**, et en Visual Basic son gestionnaire de clic. Dans un nouveau dépôt du navigateur, j'ai essayé des commits, un tag, `git stash` et `git rebase` dans le volet **Terminal**, un commit dans **Modifications Git** et **Git Workbench**. Je n'ai pas essayé `git push`, les sous-modules, les images dans un formulaire, les contrôles du projet dans un formulaire, le débogage d'un programme Windows Forms, le téléchargement du code décompilé, ni une connexion complète : ces parties suivent le code source et les tests des développeurs. Ils n'ont essayé la connexion et l'envoi qu'avec un GitHub simulé.

Les tailles d'écran viennent d'un test des développeurs du 28 décembre 2026 : un nouveau projet WPF avec tous les volets ouverts, sur le site public dans Ardia. Le concepteur Windows Forms et un fichier C# seul n'ont pas été testés à différentes tailles.
