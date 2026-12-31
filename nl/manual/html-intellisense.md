# HTML IntelliSense

OpenDevelop opent en kleurt HTML-bestanden zonder enige instelling. Voltooiing, knopinfo, fouten, opmaak en het overzicht hebben twee dingen nodig die OpenDevelop niet installeert:

1. [Node.js](https://nodejs.org).
2. Het npm-pakket `vscode-langservers-extracted`, dat de HTML-taalserver bevat.

Razor-bestanden gebruiken dezelfde server voor hun HTML-delen. Hun C#-ondersteuning werkt zonder.

## Installeren {#install}

Installeer Node.js en voer daarna uit:

```bash
npm install --global vscode-langservers-extracted
```

Start OpenDevelop opnieuw; het zoekt beide bij het starten.

## Als het niet wordt gevonden {#if-it-is-not-found}

Een programma dat u vanaf het bureaublad start, kan een ander `PATH` hebben dan uw terminal. Dat gebeurt bijvoorbeeld met `nvm`. Start OpenDevelop vanuit een terminal waarin `node` werkt, of noem zelf de server voordat u het start:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Stel op Windows de variabele in op het volledige pad van `vscode-html-language-server.cmd`. `OD_NODE_BIN` noemt op dezelfde manier het Node.js-programma.

Het logboek van OpenDevelop vermeldt wat ontbreekt: `NodeMissing` betekent dat Node.js niet is gevonden, en `LanguageServerMissing` dat het pakket niet is gevonden.
