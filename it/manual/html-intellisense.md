# IntelliSense per HTML

OpenDevelop apre e colora i file HTML senza alcuna configurazione. Completamento, descrizioni al passaggio del mouse, errori, formattazione e struttura richiedono due cose che OpenDevelop non installa:

1. [Node.js](https://nodejs.org).
2. Il pacchetto npm `vscode-langservers-extracted`, che contiene il server di linguaggio HTML.

I file Razor usano lo stesso server per le parti HTML. Il loro supporto C# funziona anche senza.

## Installazione {#install}

Installa Node.js, poi esegui:

```bash
npm install --global vscode-langservers-extracted
```

Riavvia OpenDevelop, che cerca entrambi all'avvio.

## Se non viene trovato {#if-it-is-not-found}

Un programma avviato dal desktop può avere un `PATH` diverso da quello del tuo terminale. Succede, ad esempio, con `nvm`. Avvia OpenDevelop da un terminale in cui `node` funziona, oppure indica tu il server prima di avviarlo:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Su Windows, imposta la variabile sul percorso completo di `vscode-html-language-server.cmd`. `OD_NODE_BIN` indica allo stesso modo il programma Node.js.

Il log di OpenDevelop dice che cosa manca: `NodeMissing` significa che Node.js non è stato trovato, `LanguageServerMissing` che non è stato trovato il pacchetto.
