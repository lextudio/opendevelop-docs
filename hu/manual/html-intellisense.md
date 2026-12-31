# HTML IntelliSense

Az OpenDevelop beállítás nélkül megnyitja és színezi a HTML-fájlokat. A kódkiegészítéshez, a rámutatáskor megjelenő súgóhoz, a hibákhoz, a formázáshoz és a vázlathoz két dolog kell, amelyet az OpenDevelop nem telepít:

1. [Node.js](https://nodejs.org).
2. A `vscode-langservers-extracted` npm-csomag, amely a HTML nyelvi kiszolgálót tartalmazza.

A Razor-fájlok a HTML-részeikhez ugyanezt a kiszolgálót használják. A C#-támogatásuk nélküle is működik.

## Telepítés {#install}

Telepítse a Node.js-t, majd futtassa:

```bash
npm install --global vscode-langservers-extracted
```

Indítsa újra az OpenDevelopot, amely induláskor mindkettőt keresi.

## Ha nem található {#if-it-is-not-found}

Az asztalról indított programnak más `PATH` változója lehet, mint a termináljának. Ez például `nvm` esetén fordul elő. Indítsa az OpenDevelopot olyan terminálból, amelyben a `node` működik, vagy indítás előtt maga nevezze meg a kiszolgálót:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Windowson állítsa a változót a `vscode-html-language-server.cmd` teljes elérési útjára. Az `OD_NODE_BIN` ugyanígy nevezi meg a Node.js programot.

Az OpenDevelop naplója megmondja, mi hiányzik: a `NodeMissing` azt jelenti, hogy a Node.js nem található, a `LanguageServerMissing` pedig azt, hogy a csomag nem található.
