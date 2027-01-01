---
description: Ouvrez et générez des projets C++ et C++/CLI dans OpenDevelop sous Windows. Ce qu'il faut installer, comment le vérifier et ce que signifient les messages d'erreur.
---

# Projets C++

Sous Windows, l'AddIn **C++ Binding** ouvre et génère des projets C++ (`.vcxproj`). Cette page indique ce qu'il faut installer pour cela, comment OpenDevelop le trouve et comment trouver la panne quand un projet ne se charge ou ne se génère pas.

Il vous faut OpenDevelop 6.0.0 ou ultérieur et l'[AddIn](extra-addins.md). Les projets C++ ne peuvent pas être ouverts sous macOS et Linux.

## Ce qu'il vous faut {#what-you-need}

| Votre solution contient | À installer avec le Visual Studio Installer |
|---|---|
| Uniquement des projets C#, Visual Basic ou F# | Rien. Le SDK .NET suffit |
| Un projet C++ | La charge de travail **Desktop development with C++** |
| Un projet C++/CLI (généré avec `/clr`) | La même charge de travail, et le composant individuel **C++/CLI support** correspondant à votre version des outils de génération C++ |

Visual Studio et les **Build Tools for Visual Studio**, plus petits, les contiennent tous deux. OpenDevelop ne les fournit pas. Microsoft propose les deux sur sa [page de téléchargement](https://visualstudio.microsoft.com/downloads/), chacun avec ses propres [conditions de licence](https://visualstudio.microsoft.com/license-terms/). Les Build Tools seuls suffisent, y compris pour un projet C# pour .NET 11 qui utilise une bibliothèque C++/CLI. Pour ajouter quelque chose par la suite, voir [Modifier Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Choisissez ensuite **Fichier > Nouveau > Solution** et recherchez `C++`. Les modèles sont **C++ Console Program**, **C++ Static Library** et **C++/CLI Class Library**. Le nouveau projet s'ouvre avec son fichier source, `main.cpp` ou `MyClass.cpp`.

Les fichiers C et C++ reçoivent leurs couleurs de l'AddIn. Pour la complétion et les problèmes pendant la saisie, installez aussi le composant individuel **C++ Clang tools for Windows**, ou LLVM : l'AddIn utilise alors leur serveur de langage `clangd`. Redémarrez OpenDevelop ensuite. Sans `clangd`, il n'y a pas de complétion, les erreurs n'apparaissent qu'après une génération, et OpenDevelop ne dit pas pourquoi.

## Fonctionnement {#how-it-works}

Un fichier `.vcxproj` importe des fichiers de règles fournis uniquement avec les outils de génération C++. Sans eux, OpenDevelop ne peut même pas lire le projet. C'est pourquoi il ne s'ouvre pas, alors que vous n'avez pas lancé de génération.

| Projet | Ce qui le génère |
|---|---|
| Un projet C++ | `MSBuild.exe` des outils de génération C++ |
| Un projet .NET qui référence un projet C++, directement ou par d'autres | Le même `MSBuild.exe`, car la génération lit aussi le projet C++ |
| Tout autre projet .NET, y compris dans la même solution | Le SDK .NET que vous avez choisi dans **Outils > Options > .NET SDK**, ou le MSBuild de Visual Studio si vous l'avez [choisi](installation.md#build-tools) |

Un projet C# qui référence un projet C++ n'est donc pas nécessairement généré avec le SDK .NET des options. Pour la même raison, `dotnet build` échoue pour lui.

OpenDevelop demande à `vswhere`, un programme du Visual Studio Installer, les installations présentes sur votre ordinateur. Par défaut, il prend la plus récente qui contient tout ce qu'il faut. Une version finale passe avant une préversion. Vous pouvez aussi en sélectionner une, ou un dossier, dans **Outils > Options > .NET SDK**, voir [Build Tools sous Windows](installation.md#build-tools). L'AddIn suit ce choix avec OpenDevelop 6.0.1 ou version ultérieure.

## Trouver la panne {#find-the-fault}

Effectuez ces vérifications dans cet ordre. Les commandes sont destinées à PowerShell.

### 1. Y a-t-il une installation ? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Ceci répertorie les dossiers de toutes les installations. Si la liste est vide ou si `vswhere.exe` n'existe pas, rien n'a été installé avec le Visual Studio Installer. Un dossier copié depuis un autre ordinateur n'est pas trouvé.

### 2. Contient-elle les outils de génération C++ ? {#check-the-tools}

Placez un dossier de la liste dans la première ligne :

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Les trois doivent afficher `True` pour au moins une installation. Sinon, ajoutez la charge de travail **Desktop development with C++** dans le Visual Studio Installer.

### 3. Contient-elle C++/CLI ? {#check-cpp-cli}

Uniquement pour les projets générés avec `/clr` :

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Pour les autres plateformes, écrivez `x86` ou `arm64` à la place de `x64`. Le chemin contient la version des outils de génération C++. Si vous avez plusieurs versions, le fichier est nécessaire pour celle qui génère votre projet.

### 4. Le projet se génère-t-il en dehors d'OpenDevelop ? {#build-outside}

Générez le même projet avec le même programme :

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

La deuxième ligne concerne un projet C# qui référence le projet C++.

- **Cela échoue ici aussi :** la panne est dans le projet ou dans les outils installés. Le message est le même que dans n'importe quel autre outil ; vous pouvez donc le rechercher.
- **Cela fonctionne ici, mais pas dans OpenDevelop :** veuillez [le signaler](https://github.com/lextudio/OpenDevelop/issues), avec le texte du volet **Sortie**.

### 5. Après avoir installé quelque chose {#after-an-installation}

Fermez la solution et rouvrez-la. Si OpenDevelop n'avait trouvé aucun outil auparavant, il les recherche de nouveau ; vous n'avez donc pas besoin de le redémarrer. S'il avait déjà trouvé une installation, il continue de l'utiliser : redémarrez OpenDevelop pour utiliser un Visual Studio plus récent installé ultérieurement, ou [sélectionnez-le dans les options](installation.md#build-tools).

## Messages {#messages}

### « C++ projects need the C++ build tools, which were not found » {#build-tools-not-found}

Le projet n'a pas été chargé. OpenDevelop n'a trouvé aucune installation possédant le compilateur C++, ses fichiers de règles et `MSBuild.exe`.

1. Installez la charge de travail **Desktop development with C++** avec le Visual Studio Installer.
2. Rouvrez la solution.
3. Si le message réapparaît, effectuez la [première](#check-the-installation) et la [deuxième vérification](#check-the-tools).

### « The project uses C++/CLI, whose support was not found » {#cli-support-not-found}

Les outils de génération C++ sont présents, mais la partie pour `/clr` manque pour la plateforme que vous générez.

1. Dans le Visual Studio Installer, choisissez **Modifier**, puis **Composants individuels**.
2. Recherchez `C++/CLI` et sélectionnez la prise en charge correspondant à la version de vos outils de génération C++.
3. Générez de nouveau. Si le message réapparaît, effectuez la [troisième vérification](#check-cpp-cli). Regardez la version dans le chemin.

### MSB4278 {#msb4278}

Ce message indique qu'un fichier importé n'existe pas et semble faire partie d'un composant de Visual Studio. Le SDK .NET a essayé de lire un projet C++. Vous le voyez quand vous utilisez `dotnet build` pour un projet C++ ou pour un projet qui en référence un. Utilisez `MSBuild.exe` comme à la [quatrième vérification](#build-outside).

S'il apparaît dans OpenDevelop lui-même, vérifiez que vous avez la version 6.0.0 ou ultérieure.

### NETSDK1145 {#netsdk1145}

Ce message indique qu'un pack du SDK .NET manque. Avec un projet C++, la raison habituelle est la plateforme : sans plateforme, le projet C++ est considéré comme un projet Win32, et le SDK .NET n'a pas de tel pack pour lui. Indiquez la plateforme, par exemple `-p:Platform=x64`.

OpenDevelop indique lui-même la plateforme. Si vous voyez le message là, ou s'il persiste avec une plateforme, cherchez une seconde raison : Microsoft indique qu'il provient souvent d'un SDK .NET plus récent que celui de Visual Studio, dans les projets C++/CLI. Sa [page sur NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) indique que faire.

## Ce qui ne fonctionne pas {#limits}

- Les projets C++ ne fonctionnent que sous Windows.
- Vous ne pouvez pas déboguer un programme C++ simple avec F5. Exécutez-le avec Ctrl+F5. Vous pouvez déboguer la [bibliothèque C++ d'un programme C#](debugging.md#native-code).
- Une nouvelle solution C++ peut s'ouvrir avec un onglet indiquant qu'elle a été créée avec une version antérieure. Il n'y a rien à mettre à niveau : fermez l'onglet.
- C++/CLI sert aux bibliothèques. .NET ne prend pas en charge les programmes C++/CLI.
- L'éditeur C# complète les types d'une bibliothèque C++/CLI après que vous l'avez générée une première fois.

Les développeurs ont essayé sous Windows un projet C# pour .NET 11 avec une référence à un projet C++/CLI, avec les Build Tools 2026 18.11 et le SDK .NET 11.0.100, sans Visual Studio. Il s'est généré, exécuté et arrêté à des points d'arrêt dans le code C# avec F5, et l'éditeur C# a complété les types de la bibliothèque. Les versions plus anciennes n'ont pas été essayées. Ils ont aussi généré un programme console et une bibliothèque statique en Debug et en Release, exécuté le programme et double-cliqué sur des erreurs de compilation dans la **Liste d'erreurs**. Avec l'AddIn de la version `v6.0.0-rc12`, ils ont généré le programme console sur un ordinateur sans `clangd` : les couleurs et la **Liste d'erreurs** fonctionnaient. Le reste de cette page, `clangd` compris, provient du code source de l'AddIn. Je ne l'ai pas essayé moi-même.
