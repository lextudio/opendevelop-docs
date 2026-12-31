---
title: Vitrine OpenAvalon
description: Des applications réelles créées avec OpenAvalon, la distribution open source de WPF et de Windows Forms, comme un IDE et un concepteur de flux de travail.
---

# Vitrine OpenAvalon

Ces applications utilisent OpenAvalon. Toutes deux ont commencé comme des programmes WPF pour Windows, et toutes deux sont open source ; vous pouvez donc lire comment elles ont procédé.

| Application | Ce que c'est | Avant | Avec OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Un IDE pour C# et .NET | SharpDevelop, pour Windows | Windows, macOS et Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Un concepteur de flux de travail | .NET Framework 4.5.2, pour Windows | .NET 10, pour Linux, macOS et Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/fr/) est l'IDE qui poursuit SharpDevelop, développé par LeXtudio. SharpDevelop ne fonctionnait que sous Windows. Avec OpenAvalon, le même type d'interface WPF fonctionne sous Windows, macOS et Linux : ancrage, éditeur de code, concepteurs, débogueur, terminal et de nombreuses fenêtres Outil.

![OpenDevelop avec son concepteur WPF](../../manual/images/designer.png)

C'est aussi le plus grand test d'OpenAvalon : [ses propres tests démarrent le véritable IDE et le pilotent](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Fonctionnalités](../features/README.md) · [Code source](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) d'Andrei Oros montre comment intégrer un concepteur pour Windows Workflow Foundation dans votre propre application. L'original de 2014 nécessite le .NET Framework et Windows. En décembre 2026, son auteur l'a porté vers .NET 10 et OpenAvalon, avec [CoreWF](https://github.com/UiPath/CoreWF) comme runtime de flux de travail.

![Rehosted Workflow Designer, arrêté à un point d'arrêt dans un organigramme](/openavalon/showcase/rehosted-workflow-designer.png)

*Image : Andrei Oros, issue du dépôt du projet, [licence MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Plus qu'avant :** la nouvelle version peut déboguer un flux de travail, avec des points d'arrêt, le pas à pas et une pile des appels. L'original ne le pouvait pas.
- **L'open source aide :** le concepteur de flux de travail de Microsoft n'a jamais été porté. Celui-ci est basé sur le concepteur des [add-ins d'OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Où il fonctionne :** Linux, macOS et Windows, comme le dit son auteur dans la description du projet.

[Code source](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Ce qui a changé par rapport à la version Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Montrez votre application {#show-your-application}

Utilisez-vous OpenAvalon, ou portez-vous un programme vers lui ? Les demandes de tirage (pull requests) qui ajoutent d'autres applications à cette page sont les bienvenues, même pour un travail pas encore terminé.

Modifiez [cette page](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) dans le [dépôt de la documentation](https://github.com/lextudio/opendevelop-docs) et indiquez :

- ce qu'est l'application, avec un lien vers elle
- sur quoi elle fonctionnait auparavant, et sur quels systèmes vous l'avez essayée avec OpenAvalon
- ce qui ne fonctionne pas encore, si vous connaissez quelque chose

Vous pouvez ajouter une image que nous pouvons montrer, dans `public/openavalon/showcase/`. L'anglais suffit ; nous traduisons le texte en chinois.

Si vous préférez ne pas faire de demande de tirage, [ouvrez une issue](https://github.com/lextudio/openavalon/issues) avec les mêmes informations.

Pour porter un programme WPF à vous, commencez par [Migrer un programme WPF ou Windows Forms](../ui-framework/migrating.md).
