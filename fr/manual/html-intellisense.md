# IntelliSense pour HTML

OpenDevelop ouvre et colore les fichiers HTML sans aucune configuration. La complétion, le survol, les erreurs, la mise en forme et la structure nécessitent deux choses qu'OpenDevelop n'installe pas :

1. [Node.js](https://nodejs.org).
2. Le package npm `vscode-langservers-extracted`, qui contient le serveur de langage HTML.

Les fichiers Razor utilisent le même serveur pour leurs parties HTML. Leur prise en charge de C# fonctionne sans lui.

## Installation {#install}

Installez Node.js, puis exécutez :

```bash
npm install --global vscode-langservers-extracted
```

Redémarrez OpenDevelop, qui recherche les deux à son démarrage.

## S'il n'est pas trouvé {#if-it-is-not-found}

Un programme que vous démarrez depuis le bureau peut avoir un `PATH` différent de celui de votre terminal. C'est le cas avec `nvm`, par exemple. Démarrez OpenDevelop depuis un terminal dans lequel `node` fonctionne, ou indiquez vous-même le serveur avant de le démarrer :

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Sous Windows, définissez la variable sur le chemin complet de `vscode-html-language-server.cmd`. `OD_NODE_BIN` désigne le programme Node.js de la même manière.

Le journal d'OpenDevelop indique ce qui manque : `NodeMissing` signifie que Node.js n'a pas été trouvé, et `LanguageServerMissing` que le package n'a pas été trouvé.
