# OpenWharf {#openwharf}

OpenWharf gère les conteneurs. C'est l'add-in Container Manager d'OpenDevelop seul, sans l'IDE. Lisez d'abord [Outils autonomes](README.md) pour connaître son état : il n'a été construit et essayé que sous macOS avec une puce Apple, et rien n'est encore téléchargeable.

## Ce que vous pouvez faire {#what-you-can-do}

- Voir et gérer les conteneurs, images, volumes et réseaux.
- Voir l'espace qu'ils occupent et nettoyer ce dont vous n'avez plus besoin.
- Ouvrir un dossier avec des fichiers Dockerfile et Compose et les modifier dans l'éditeur de code. L'éditeur prend les mêmes noms de fichiers que [l'IDE](../manual/dockerfile.md#which-files).
- Suivre les lignes d'un Dockerfile ou d'un fichier Compose jusqu'aux images et conteneurs qu'elles nomment. Cela se fait avec des CodeLens au-dessus des lignes.

## Ce qu'il n'a pas {#what-it-does-not-have}

OpenWharf ne montre que les fenêtres dont ces tâches ont besoin : l'éditeur, la vue des dossiers, un terminal, les options et les thèmes. Il n'y a ni projets, ni générations, ni débogueur.

## Non essayé {#not-tried}

- Windows et Linux.
- Son comportement avec un moteur de conteneurs autre que celui que j'ai utilisé. Cette page n'indique pas encore de prérequis.

## Voir aussi {#see-also}

- [Coloration et complétion des Dockerfile](../manual/dockerfile.md) : la même prise en charge dans l'éditeur à l'intérieur de l'IDE.
