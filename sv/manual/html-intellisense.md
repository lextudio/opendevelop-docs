# HTML IntelliSense

OpenDevelop öppnar och färgar HTML-filer utan någon konfiguration. Komplettering, information vid hovring, fel, formatering och disposition kräver två saker som OpenDevelop inte installerar:

1. [Node.js](https://nodejs.org).
2. npm-paketet `vscode-langservers-extracted`, som innehåller HTML-språkservern.

Razor-filer använder samma server för sina HTML-delar. Deras C#-stöd fungerar utan den.

## Installera {#install}

Installera Node.js och kör sedan:

```bash
npm install --global vscode-langservers-extracted
```

Starta om OpenDevelop, som letar efter båda när det startar.

## Om den inte hittas {#if-it-is-not-found}

Ett program som du startar från skrivbordet kan ha en annan `PATH` än din terminal. Det händer till exempel med `nvm`. Starta antingen OpenDevelop från en terminal där `node` fungerar, eller namnge servern själv innan du startar det:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

På Windows sätter du variabeln till den fullständiga sökvägen till `vscode-html-language-server.cmd`. `OD_NODE_BIN` namnger Node.js-programmet på samma sätt.

OpenDevelops logg säger vad som saknas: `NodeMissing` betyder att Node.js inte hittades, och `LanguageServerMissing` att paketet inte hittades.
