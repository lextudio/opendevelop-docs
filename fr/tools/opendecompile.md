# OpenDecompile {#opendecompile}

OpenDecompile ouvre des assemblys .NET et les affiche en C#. C'est l'add-in décompilateur d'OpenDevelop seul, sans l'IDE. Lisez d'abord [Outils autonomes](README.md) pour connaître son état : il n'a été construit et essayé que sous macOS avec une puce Apple, et rien n'est encore téléchargeable. L'icône vient de [Project Roma](https://github.com/lextudio/project-roma), sous licence MIT.

## Ce que vous pouvez faire {#what-you-can-do}

- Ouvrir un assembly et le parcourir dans le volet **Assemblys**.
- Le rechercher dans le volet **Rechercher** et trouver où quelque chose est utilisé dans le volet **Analyser**.
- Lire le code décompilé dans l'éditeur.
- Utiliser les menus **File**, **View** et **Window** du décompilateur.
- Choisir la langue de l'interface. Elle suit celle du système, comme dans l'IDE, et propose les mêmes langues.

Il fonctionne comme ILSpy : les assemblys forment une arborescence dans un volet qui leur est propre. Dans l'IDE, ce sont plutôt des projets, mais les fonctions sont les mêmes. [Utiliser OpenDevelop à la place d'ILSpy](../manual/ilspy.md) les décrit.

## Ce qu'il n'a pas {#what-it-does-not-have}

Il n'y a ni projets, ni générations, ni débogueur. L'éditeur de texte ne sert qu'à montrer le code.

## Non essayé {#not-tried}

- Windows et Linux.
- Tout ce que [cette page](../manual/ilspy.md#not-tried) répertorie comme non essayé.
