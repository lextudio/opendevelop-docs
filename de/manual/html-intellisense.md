# HTML-IntelliSense

OpenDevelop öffnet und färbt HTML-Dateien ohne jede Einrichtung. Vervollständigung, Hover, Fehler, Formatierung und Gliederung brauchen zwei Dinge, die OpenDevelop nicht installiert:

1. [Node.js](https://nodejs.org).
2. Das npm-Paket `vscode-langservers-extracted`, das den HTML-Sprachserver enthält.

Razor-Dateien verwenden denselben Server für ihre HTML-Teile. Ihre C#-Unterstützung funktioniert auch ohne ihn.

## Installieren {#install}

Installieren Sie Node.js und führen Sie dann aus:

```bash
npm install --global vscode-langservers-extracted
```

Starten Sie OpenDevelop neu, das beim Start nach beiden sucht.

## Wenn er nicht gefunden wird {#if-it-is-not-found}

Ein vom Desktop aus gestartetes Programm kann einen anderen `PATH` haben als Ihr Terminal. Das passiert zum Beispiel mit `nvm`. Starten Sie OpenDevelop entweder aus einem Terminal, in dem `node` funktioniert, oder benennen Sie den Server selbst, bevor Sie es starten:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Unter Windows setzen Sie die Variable auf den vollständigen Pfad von `vscode-html-language-server.cmd`. `OD_NODE_BIN` benennt das Node.js-Programm auf dieselbe Weise.

Das Protokoll von OpenDevelop sagt, was fehlt: `NodeMissing` bedeutet, dass Node.js nicht gefunden wurde, und `LanguageServerMissing`, dass das Paket nicht gefunden wurde.
