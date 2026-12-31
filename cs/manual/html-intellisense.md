# HTML IntelliSense

OpenDevelop otevírá a obarvuje soubory HTML bez jakéhokoli nastavení. Doplňování, informace po najetí myší, chyby, formátování a osnova potřebují dvě věci, které OpenDevelop neinstaluje:

1. [Node.js](https://nodejs.org).
2. Balíček npm `vscode-langservers-extracted`, který obsahuje jazykový server HTML.

Soubory Razor používají pro své části HTML tentýž server. Jejich podpora C# funguje i bez něj.

## Instalace {#install}

Nainstalujte Node.js a potom spusťte:

```bash
npm install --global vscode-langservers-extracted
```

Restartujte OpenDevelop, který obojí hledá při spuštění.

## Když se nenajde {#if-it-is-not-found}

Program spuštěný z pracovní plochy může mít jinou proměnnou `PATH` než váš terminál. To se stává například s `nvm`. Buď spusťte OpenDevelop z terminálu, ve kterém `node` funguje, nebo před spuštěním server pojmenujte sami:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Ve Windows nastavte proměnnou na úplnou cestu k `vscode-html-language-server.cmd`. `OD_NODE_BIN` stejným způsobem pojmenovává program Node.js.

Protokol OpenDevelopu uvádí, co chybí: `NodeMissing` znamená, že nebyl nalezen Node.js, a `LanguageServerMissing`, že nebyl nalezen balíček.
