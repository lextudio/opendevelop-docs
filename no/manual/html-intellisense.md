# HTML IntelliSense

OpenDevelop åpner og farger HTML-filer uten noe oppsett. Fullføring, informasjon ved pekeren, feil, formatering og disposisjonen trenger to ting som OpenDevelop ikke installerer:

1. [Node.js](https://nodejs.org).
2. npm-pakken `vscode-langservers-extracted`, som inneholder HTML-språkserveren.

Razor-filer bruker den samme serveren til HTML-delene. C#-støtten virker uten den.

## Installere {#install}

Installer Node.js, og kjør deretter:

```bash
npm install --global vscode-langservers-extracted
```

Start OpenDevelop på nytt, det leter etter begge når det starter.

## Hvis den ikke blir funnet {#if-it-is-not-found}

Et program du starter fra skrivebordet, kan ha en annen `PATH` enn terminalen din. Dette skjer for eksempel med `nvm`. Start enten OpenDevelop fra en terminal der `node` virker, eller oppgi serveren selv før du starter det:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

På Windows setter du variabelen til den fullstendige banen til `vscode-html-language-server.cmd`. `OD_NODE_BIN` navngir Node.js-programmet på samme måte.

Loggen til OpenDevelop sier hva som mangler: `NodeMissing` betyr at Node.js ikke ble funnet, og `LanguageServerMissing` at pakken ikke ble funnet.
