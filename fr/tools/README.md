---
title: 'Outils OpenDevelop : des applications autonomes basées sur l''IDE'
description: OpenWharf, OpenDecompile et OpenProbe sont des applications à usage unique qui exécutent une extension d'OpenDevelop sans l'IDE. Cette page indique ce qu'est chacune et dans quel état elle se trouve.
---

# Outils autonomes {#standalone-tools}

OpenWharf, OpenDecompile et OpenProbe sont de petites applications pour un seul travail chacune. Chacune est un add-in d'OpenDevelop qui se charge aussi dans l'IDE, démarré seul, avec son propre nom et sa propre icône et uniquement les fenêtres nécessaires. Vous n'avez pas besoin de l'IDE, et les applications ne partagent pas de paramètres avec lui.

| Application | Ce qu'elle fait |
|---|---|
| [OpenWharf](openwharf.md) | Gérer les conteneurs, images, volumes et réseaux, et modifier les fichiers Dockerfile et Compose |
| [OpenDecompile](opendecompile.md) | Ouvrir des assemblys .NET et les lire en C#, comme dans ILSpy |
| [OpenProbe](openprobe.md) | Profiler un programme .NET, prendre des instantanés du tas et des images mémoire, et ouvrir des captures |

## État de ces applications {#state-of-these-apps}

Ces applications sont nouvelles, et je ne les ai exécutées que localement :

- Elles n'ont été construites et essayées que sous macOS avec une puce Apple. Windows et Linux n'ont pas été essayés.
- Aucune version publiée ne les construit encore, et il n'y a rien à télécharger. Cette page l'indiquera quand cela changera.
- Une version construite occupe environ 180 à 200 Mo décompressée, car chaque application embarque son propre runtime .NET. Compressée, elle fait environ 50 Mo.

Les mêmes fonctionnalités sont dans OpenDevelop 6.0, sous forme d'add-ins. Les pages [Coloration et complétion des Dockerfile](../manual/dockerfile.md), [Utiliser OpenDevelop à la place d'ILSpy](../manual/ilspy.md) et [AddIns supplémentaires](../manual/extra-addins.md) les y décrivent.

## Comment elles sont faites {#how-they-are-made}

Une application de ce type est la fenêtre et le chargeur d'add-ins d'OpenDevelop avec un fichier de produit, qui nomme l'application, son icône et les parties de l'IDE qu'elle montre. Les fonctionnalités viennent de l'extension, la même que charge l'IDE. La conception est dans [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md), et elle est expérimentale. La boîte « À propos » de chaque application nomme OpenDevelop comme son hôte.
