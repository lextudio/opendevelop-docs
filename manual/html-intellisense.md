# HTML IntelliSense

OpenDevelop opens and colors HTML files without any setup. Completion, hover, errors, formatting and the outline need two
things that OpenDevelop does not install:

1. [Node.js](https://nodejs.org).
2. The npm package `vscode-langservers-extracted`, which contains the HTML language server.

Razor files use the same server for their HTML parts. Their C# support works without it.

## Install {#install}

Install Node.js, then run:

```bash
npm install --global vscode-langservers-extracted
```

Restart OpenDevelop, which looks for both when it starts.

## If it is not found {#if-it-is-not-found}

A program that you start from the desktop may have a different `PATH` from your terminal. This happens with `nvm`, for
example. Either start OpenDevelop from a terminal in which `node` works, or name the server yourself before you start it:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

On Windows, set the variable to the full path of `vscode-html-language-server.cmd`. `OD_NODE_BIN` names the Node.js program
in the same way.

The log of OpenDevelop says what is missing: `NodeMissing` means that Node.js was not found, and `LanguageServerMissing` that
the package was not found.
