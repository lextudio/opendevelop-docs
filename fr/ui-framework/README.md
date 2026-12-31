# Framework d'interface utilisateur

OpenAvalon apporte un modèle de programmation WPF familier aux cibles de bureau, mobiles et navigateur. OpenDevelop lui-même utilise OpenAvalon pour exécuter son IDE basé sur WPF sous Windows, macOS et Linux. Les packages OpenAvalon sont des préversions ; testez votre application sur chaque cible avant de planifier une version.

[Explorez OpenAvalon](/fr/openavalon/) pour savoir ce qu'il fournit sur chaque plateforme.

## Commencer ici {#start-here}

1. [Votre premier programme OpenAvalon](first-program.md) : créez un petit programme et exécutez-le sur votre système.
2. [Migrer un programme WPF ou Windows Forms](migrating.md) : modifiez un projet existant étape par étape.
3. [OpenAvalon](openavalon.md) : ce qu'il fournit, notamment la compilation XAML, les hôtes mobiles et navigateur, l'accessibilité et l'impression.
4. [Utiliser les packages OpenAvalon](use-openavalon.md) : ajoutez la source de packages et activez le générateur de source XAML.

## De quoi il est fait {#what-it-is-made-of}

OpenAvalon exécute les programmes WPF et Windows Forms sous Windows, macOS et Linux, et les programmes WPF sur iOS, Android et dans le navigateur, en WebAssembly. Un programme peut utiliser WPF, Windows Forms ou les deux. Le moteur graphique sous eux dessine avec Metal, Vulkan ou Direct3D 12, et dans le navigateur avec WebGPU. Vous ne choisissez normalement pas les parties vous-même : `OpenAvalon.Sdk` les apporte.

OpenAvalon est maintenu par LeXtudio, comme OpenDevelop. Son code propre utilise la [licence MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE) ; les [mentions de tiers](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) répertorient les projets qu'il inclut et leurs licences.

## D'où il vient {#where-it-comes-from}

OpenAvalon réunit le code de trois projets open source de Wiesław Šoltés : LibreWPF, LibreWinForms et ProGPU. Ils sont sous licence MIT, et nous en sommes reconnaissants. LeXtudio y ajoute son propre travail de conception et ses correctifs, intègre les nouveautés de ces projets, leur propose en retour ses modifications et publie des packages qui s'accordent entre eux.

## Comparaison avec WPF et Windows Forms de Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systèmes | Windows | Windows, macOS et Linux |
| État | Produit pris en charge | Préversion |
| Fait partie du SDK .NET | Oui | Non, le fichier projet nomme le package `OpenAvalon.Sdk` |
| Impression et accessibilité | Oui | Varient selon la distribution et la plateforme ; voir [OpenAvalon](openavalon.md) |

OpenDevelop fonctionne avec les deux. Pour un nouveau projet, envisagez de commencer avec `OpenAvalon.Sdk`, même quand le programme est d'abord destiné à Windows : c'est avec lui qu'il fonctionne le mieux avec OpenDevelop. Les modèles de projet sont inclus, la vue de conception fonctionne sous Windows, macOS et Linux, et le programme pourra s'exécuter sur les autres systèmes plus tard. [Votre premier programme OpenAvalon](first-program.md) montre comment commencer.

Choisissez la version de Microsoft s'il vous faut un produit pris en charge plutôt qu'une préversion. La vue de conception d'un projet qui l'utilise n'est disponible que sous Windows.

## Obtenir de l'aide {#getting-help}

Les questions, les idées et les rapports de bogues sont tous les bienvenus sous forme d'[issues GitHub dans OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), qu'ils concernent l'IDE ou OpenAvalon. Indiquez la version du package, le système d'exploitation et l'architecture, et joignez un petit programme qui reproduit le problème.
