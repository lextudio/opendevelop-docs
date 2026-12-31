# Coloration et complétion des Dockerfile

Cela fait partie de l'AddIn Container Manager, l'un des [AddIns supplémentaires](extra-addins.md), et nécessite OpenDevelop 6.0.0 ou plus récent.

OpenDevelop colore les Dockerfile avec le seul AddIn. La complétion, le survol, les problèmes, la mise en forme et la structure nécessitent un serveur de langage, qu'OpenDevelop n'installe pas. Vous n'avez pas besoin de Docker.

## Quels fichiers {#which-files}

L'AddIn prend en charge ces noms, quelle que soit la casse :

- `Dockerfile` et `Dockerfile.*`
- `Containerfile` et `Containerfile.*`
- `*.dockerfile` et `*.containerfile`

Un fichier dont l'extension appartient à un autre langage reste à ce langage. `Dockerfile.cs` est un fichier C#.

## Ce que vous apporte le serveur de langage {#what-the-language-server-gives-you}

Avec le serveur de langage, un Dockerfile dispose de ceci :

- Les problèmes, dans la **Liste d'erreurs** et sous forme de soulignements ondulés. Ils disparaissent dès que le texte est corrigé.
- La complétion, sur demande et pendant la saisie.
- Le survol.
- Aller à la définition. Sur `COPY --from=build`, il mène à l'étape nommée `build`.
- La mise en forme, qui indente les lignes de continuation.
- La coloration sémantique.
- Le volet **Structure du document**.
- Renommer. Placez le point d'insertion sur un nom d'étape et appuyez sur Ctrl+R, ou utilisez le menu **Rechercher**. La déclaration et ses utilisations, comme `COPY --from=...`, changent ensemble. Le nouveau nom ne peut contenir `-` ou `.` que si l'ancien en contient.
- Les correctifs rapides. L'ampoule au point d'insertion propose les correctifs du serveur, par exemple mettre `from` en majuscules.

Trouver les références n'est pas disponible, car ce serveur ne le propose pas.

## Installer le serveur de langage {#install-the-language-server}

Il vous faut deux choses :

1. [Node.js](https://nodejs.org).
2. Le package npm `dockerfile-language-server-nodejs`, dont la commande est `docker-langserver`. C'est le [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server), sous licence MIT.

Installez Node.js, puis exécutez :

```bash
npm install --global dockerfile-language-server-nodejs
```

Ensuite, rouvrez un Dockerfile. Vous n'avez pas besoin de redémarrer OpenDevelop.

## Où OpenDevelop cherche {#where-opendevelop-looks}

OpenDevelop recherche le serveur dans cet ordre et s'arrête au premier endroit qui le contient :

1. La variable d'environnement `OD_DOCKERFILE_LSP_BIN`, qui contient le chemin complet du serveur. Quand elle est définie, rien d'autre n'est parcouru.
2. Le `PATH`.
3. Sous macOS et Linux : `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` et les versions de `nvm`. Sous Windows : `%APPDATA%\npm` et `Program Files\nodejs`.

OpenDevelop exécute le serveur avec le `node` qu'il trouve à côté. `nvm` fonctionne donc, et vous n'avez pas besoin de démarrer OpenDevelop depuis un terminal.

## S'il n'est pas trouvé {#if-it-is-not-found}

L'ouverture d'un Dockerfile ajoute alors un message, et non une erreur, à la **Liste d'erreurs**. Sa source est **Container Manager**, et il indique si c'est Node.js ou le package npm qui manque. La coloration fonctionne toujours.

Choisissez **Ouvrir le lien d'aide** dans le menu contextuel du message pour arriver sur cette page. Installez ce qui manque, comme ci-dessus, et rouvrez un Dockerfile.

## Ce qui a été essayé {#what-was-tried}

Sous macOS avec une puce Apple, avec `dockerfile-language-server-nodejs` 0.15.0 trouvé dans le `PATH`, dans l'IDE : les problèmes, la complétion, le survol, Aller à la définition, la mise en forme, la coloration sémantique et le volet **Structure du document** fonctionnaient, y compris dans un fichier nommé `Dockerfile.dev`. L'ampoule a appliqué un correctif dans l'éditeur. Une étape a été renommée à sa déclaration et à son utilisation. Ce renommage est passé par le service de langage ; la boîte de dialogue de renommage elle-même n'a pas été essayée. Le message d'un serveur manquant, son lien et la détection du serveur sans redémarrage ont été essayés avec un substitut du serveur.

Sous Linux, seuls les tests de la recherche du serveur ont réussi, dans un conteneur. L'IDE n'y a pas été essayé. Sous Windows, les développeurs ont vu les couleurs, mais personne n'a essayé le serveur de langage.
