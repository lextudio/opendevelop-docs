# HTML IntelliSense

OpenDevelop avaa ja värittää HTML-tiedostot ilman mitään asetuksia. Täydennys, osoitusvihje, virheet, muotoilu ja jäsennys vaativat kaksi asiaa, joita OpenDevelop ei asenna:

1. [Node.js](https://nodejs.org).
2. npm-paketti `vscode-langservers-extracted`, joka sisältää HTML-kielipalvelimen.

Razor-tiedostot käyttävät samaa palvelinta HTML-osilleen. Niiden C#-tuki toimii ilman sitäkin.

## Asenna {#install}

Asenna Node.js ja suorita sitten:

```bash
npm install --global vscode-langservers-extracted
```

Käynnistä OpenDevelop uudelleen; se etsii molempia käynnistyessään.

## Jos palvelinta ei löydy {#if-it-is-not-found}

Työpöydältä käynnistämälläsi ohjelmalla voi olla eri `PATH` kuin terminaalillasi. Näin käy esimerkiksi `nvm`:n kanssa. Käynnistä joko OpenDevelop terminaalista, jossa `node` toimii, tai nimeä palvelin itse ennen käynnistämistä:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Windowsissa aseta muuttujaan `vscode-html-language-server.cmd`-tiedoston täydellinen polku. `OD_NODE_BIN` nimeää Node.js-ohjelman samalla tavalla.

OpenDevelopin loki kertoo, mikä puuttuu: `NodeMissing` tarkoittaa, että Node.js:ää ei löytynyt, ja `LanguageServerMissing`, että pakettia ei löytynyt.
