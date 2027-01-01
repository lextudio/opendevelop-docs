---
description: Téléchargez et installez OpenDevelop sous Windows, macOS ou Ubuntu, et choisissez le runtime et le SDK .NET dont il a besoin.
---

# Installer OpenDevelop

Pour essayer OpenDevelop sans rien installer, ouvrez la [version web](web.md) dans Chrome ou Edge. C'est une préversion, qui
n'est pas aussi stable que la version à installer.

## Ce dont vous avez besoin {#what-you-need}

- Un ordinateur sous Windows, macOS ou Ubuntu. Consultez [Systèmes pris en charge](#supported-systems). Des versions pour [tablettes Android](../features/mobile-and-web.md#on-an-android-tablet) et [iPad](../features/mobile-and-web.md#on-the-ipad) arrivent bientôt.
- Le [runtime .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), qui exécute OpenDevelop lui-même.
- Un SDK .NET, qui génère vos projets. Le programme d'installation du SDK contient le runtime correspondant : le SDK .NET 11 couvre donc les deux.
  Les nouveaux projets ciblent .NET 10 si son runtime est installé lui aussi, sinon la version la plus récente dont vous disposez.
- Pour les projets que vous avez déjà : ils doivent être [de type SDK](projects.md#sdk-style). Les fichiers projet plus anciens ne sont pas pris en charge.

## Systèmes pris en charge {#supported-systems}

| Système | Processeur | Prise en charge |
|---|---|---|
| Windows | x64, ARM64 | Officielle |
| macOS | Puce Apple | Officielle |
| Ubuntu 26.04 ou version ultérieure | x64, ARM64 | Officielle |
| Autres distributions Linux | x64, ARM64 | Au mieux |

**Officielle** signifie que nous générons et testons OpenDevelop pour ce système, et que nous travaillons sur les défauts qui s'y produisent.

**Au mieux** signifie qu'OpenDevelop peut y fonctionner, mais que nous ne le testons pas. La distribution doit disposer de glibc 2.43 ou d'une version ultérieure. Vous pouvez
signaler un défaut, mais nous ne promettons pas de correction. Si le défaut se produit aussi sous Ubuntu, indiquez-le dans votre rapport.

Ce que ce manuel dit de l'IDE sous Linux s'applique à Ubuntu.

## Télécharger et démarrer {#download-and-start}

Téléchargez le fichier destiné à votre système depuis la [page des versions](https://github.com/lextudio/OpenDevelop/releases), et lisez les
problèmes connus dans les notes de version.

**Windows.** Extrayez `OpenDevelop-win.7z`. Windows 11 ouvre lui-même les fichiers `.7z` ; les versions antérieures ont besoin de 7-Zip. Exécutez
`OpenDevelop.exe`, ou `OpenDevelopARM64.exe` sur une machine ARM64.

Les versions publiées contiennent aussi `OpenDevelop-setup.exe` pour Windows 11. Ce programme télécharge
OpenDevelop, demande un dossier et l'y installe. Il prend la dernière version publiée. Un dossier de votre profil utilisateur ne nécessite pas de droits d'administrateur. Le programme d'installation n'installe pas .NET : il vous avertit
si le runtime est absent. Consultez
[Lancer OpenDevelop sous Windows (en anglais)](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) si l'IDE ne démarre pas.

**macOS.** Ouvrez `OpenDevelop-macos.dmg` et copiez OpenDevelop dans le dossier Applications. La première fois, macOS demande s'il faut ouvrir un programme venant d'Internet : choisissez **Ouvrir**. À partir de la version 6.0.0, OpenDevelop est signé et Apple l'a vérifié.

Si macOS refuse d'ouvrir une version plus ancienne, retirez la marque de quarantaine et redémarrez-la :

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu et autres distributions Linux.** Extrayez `OpenDevelop-linux-x64.tar.xz` ou `OpenDevelop-linux-arm64.tar.xz` et exécutez le fichier `OpenDevelop` qui s'y trouve.
S'il ne démarre pas, consultez [Lancer OpenDevelop sous Linux (en anglais)](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) pour
connaître les bibliothèques nécessaires.

À partir de la 6.0.1, le script de démarrage `OpenDevelop` trouve aussi un SDK .NET qui n'est pas dans votre `PATH`, par exemple dans `~/.dotnet`. S'il ne trouve aucun runtime .NET 11, il indique quoi installer.

Les boîtes de dialogue qui ouvrent ou enregistrent des fichiers et des dossiers utilisent `zenity` ou `kdialog`. Si aucun des deux n'est installé, ces boîtes de dialogue n'apparaissent pas.
Sous Ubuntu, installez-en un avec `sudo apt install zenity`.

## Choisir le SDK .NET {#choose-the-net-sdk}

OpenDevelop compile, débogue et teste vos projets avec le SDK sélectionné dans **Outils > Options > Général > .NET SDK**. Par
défaut, c'est le SDK installé pour l'ensemble du système.

La page énumère les SDK qu'OpenDevelop trouve, jusqu'au SDK .NET 11. Pour en utiliser un autre, par exemple un SDK plus récent ou un SDK que vous
avez extrait dans un dossier, choisissez **Ajouter un chemin personnalisé...**.

### Outils de génération sous Windows {#build-tools}

Sous Windows, la même page comporte le groupe **Outils de génération**. Il indique quel programme génère vos projets .NET :

- **Générer les projets .NET avec l'interface CLI .NET**, la valeur par défaut.
- **Générer les projets .NET avec le MSBuild de Visual Studio**. La restauration, la génération, la régénération, le nettoyage et la publication s'exécutent alors avec ce programme, avec le SDK choisi ci-dessus. La publication n'a pas été essayée avec ce choix.

En dessous, vous choisissez le Visual Studio ou les Build Tools à utiliser : **Automatique**, qui prend le plus récent, une entrée de la liste, ou un dossier que vous sélectionnez. Les [projets C++](cpp-projects.md), et les projets qui en référencent un, en ont toujours besoin, quel que soit le choix fait plus haut. Si celui que vous avez sélectionné n'existe plus, un message s'affiche. OpenDevelop n'en prend pas un autre à la place. Un changement s'applique immédiatement, sans redémarrage.

Avec MSBuild, notez ce qui suit :

- Les projets F# ont besoin du compilateur F#, que vous ajoutez avec Visual Studio Installer. Sans lui, utilisez l'interface CLI .NET.
- Si le Visual Studio est trop ancien pour le SDK choisi, OpenDevelop prend dans le même dossier le plus récent des SDK antérieurs que ce Visual Studio peut utiliser et qui est assez récent pour vos projets. S'il n'y en a pas, ou si `global.json` fixe le SDK, un message le signale. Ce cas n'a pas été essayé.
- Un projet qui utilise OpenAvalon a besoin de la version d'OpenAvalon fournie avec OpenDevelop 6.0.1, ou d'une version ultérieure. Les versions plus anciennes ne se génèrent pas avec MSBuild.
- Un projet avec des ressources dans une deuxième langue peut s'arrêter sur `MSB3086`. Voir [Dépannage](troubleshooting.md#al-exe).

## Mises à jour {#updates}

**Aide > Rechercher des mises à jour** cherche une version plus récente. Pour effectuer la mise à jour, téléchargez la nouvelle version et remplacez l'ancienne. Vos
paramètres sont conservés dans un dossier de votre compte d'utilisateur, et non dans le dossier du programme.

::: tip Si vous avez une version candidate de 6.0.0
**Rechercher des mises à jour** propose la dernière version dans la RC9 et les suivantes. Dans la RC8 et les précédentes, la commande indique que vous avez la dernière version : téléchargez-la vous-même depuis la [page des versions](https://github.com/lextudio/OpenDevelop/releases).
:::

Si vous avez installé OpenDevelop sous Windows avec `OpenDevelop-setup.exe`, exécutez-le de nouveau pour effectuer la mise à jour. Vous pouvez supprimer OpenDevelop dans
**Paramètres > Applications** de Windows.

## Langue de l'IDE {#language-of-the-ide}

Choisissez la langue des menus et des fenêtres dans **Outils > Options > Général > Langue de l'interface**. Outre l'anglais, il y en a 21 :
chinois (simplifié et traditionnel), tchèque, néerlandais, finnois, français, allemand, hongrois, italien, japonais, coréen, norvégien,
polonais, portugais (Portugal et Brésil), roumain, russe, espagnol (Espagne et Mexique), suédois et turc.

À partir d'OpenDevelop 6.0.2, vous pouvez aussi utiliser le bouton de langue à l'extrémité droite de la ligne de menus, à gauche de **Se connecter** ou de votre compte GitHub. Il liste les langues sous leur propre nom, avec une coche devant la langue actuelle, et votre choix s'applique immédiatement. Ce bouton est destiné à la souris. Au clavier, utilisez la page d'options.

De nombreux textes sont des traductions faites par une IA qu'aucun
locuteur natif n'a encore lues. Dites-nous ce qui ne va pas dans
l'[issue consacrée à votre langue](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Étape suivante : [Votre premier projet](first-project.md).
