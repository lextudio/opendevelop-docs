# OpenProbe {#openprobe}

OpenProbe profile les programmes .NET. C'est l'add-in Profileur d'OpenDevelop seul, sans l'IDE. Lisez d'abord [Outils autonomes](README.md) pour connaître son état : il n'a été construit et essayé que sous macOS avec une puce Apple, et rien n'est encore téléchargeable.

## Ce que vous pouvez faire {#what-you-can-do}

- **Profiler un programme :** démarrer un programme, avec ses arguments et son répertoire de travail, et l'enregistrer dès sa première instruction. Le programme est un exécutable, un hôte d'application ou une `.dll` .NET. Choisissez le profilage **CPU** ou **des allocations**. L'IDE a désormais aussi cette commande, sous **Analyses > Profileur**.
- **Attacher à un processus en cours d'exécution,** pour le profilage CPU ou des allocations.
- Utiliser un **port de diagnostic** pour attendre un programme que vous démarrez vous-même.
- Prendre un **instantané du tas** ou une **image mémoire** d'un processus.
- Ouvrir des fichiers `.nettrace`, `.gcdump` et d'image mémoire, et les lire avec Insights.

## Ce qu'il n'a pas {#what-it-does-not-have}

Les commandes qui nécessitent un projet ou le débogueur sont masquées dans OpenProbe. Dans l'IDE, **Profile Selected Tests** en est un exemple.

## Non essayé {#not-tried}

- Windows et Linux.
- Cette page n'indique pas quels programmes et runtimes il peut profiler. Je ne l'ai pas testé pour cette page.

## Voir aussi {#see-also}

- [AddIns supplémentaires](../manual/extra-addins.md) : le Profileur dans l'IDE et ce qui y fonctionne.
