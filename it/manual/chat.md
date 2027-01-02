# Chat e completamento del codice con IA

La finestra Chat fa parte di OpenDevelop. Non include un modello di IA. Funziona con gli strumenti da riga di comando Codex, Claude Code e OpenCode, che installi e a cui accedi tu stesso. Il componente aggiuntivo [Copilot CLI for Chat](#github-copilot) aggiunge GitHub Copilot. Ciò che invii, e il codice circostante, va al servizio dello strumento che usi, secondo le sue condizioni.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Configura la Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Aprila con **Visualizza > Chat**. Puoi scegliere il modello e, dove il modello li offre, lo sforzo di ragionamento e la modalità veloce. Mentre l'agente lavora puoi inviare un altro messaggio: può indirizzare la risposta, attendere in coda, oppure interrompere la risposta e partire subito.

Gli agenti possono leggere ciò che sa l'IDE: il documento aperto con le modifiche non salvate, l'**Elenco errori**, la soluzione, lo stack di chiamate e le variabili di un programma in pausa, e gli ultimi risultati dei test. In questo modo non possono avviare una compilazione o un'esecuzione di test. Ciò che un agente legge va al servizio del suo strumento, come i tuoi messaggi.

Puoi anche dare agli agenti i tuoi server MCP, una volta per tutti, in **Strumenti > Opzioni > Strumenti > Server MCP**. Un file `.mcp.json` nella cartella della soluzione aperta aggiunge i suoi server quando [consideri attendibile la cartella](workspace-trust.md). Non l'ho provato.

## GitHub Copilot {#github-copilot}

Il componente aggiuntivo **Copilot CLI for Chat**, da [Componenti aggiuntivi extra](extra-addins.md), aggiunge GitHub Copilot CLI agli agenti della finestra Chat. Installa Copilot CLI 1.0 o versione successiva con `npm install -g @github/copilot` e accedi con `copilot login`. Se OpenDevelop non lo trova, imposta la variabile `OD_COPILOT_BIN` sul suo percorso completo. Gli sviluppatori hanno installato il componente aggiuntivo in OpenDevelop 6.0.2 su Ubuntu e hanno trovato Copilot CLI nell'elenco degli agenti, contrassegnato come non installato. Non è stata provata nessuna conversazione con esso.

## Completamento del codice con IA {#ai-code-completion}

L'agente che scegli in Chat può suggerire codice in corrispondenza del cursore. Premi **Alt+\\** per chiedere un suggerimento e **Tab** per accettarlo. I suggerimenti mentre digiti sono disattivati per impostazione predefinita. Per usare un altro agente o modello per il completamento, apri **Strumenti > Opzioni > Editor di testo > Completamento IA**.

## Che cosa è stato provato {#what-was-tried}

Su macOS con Apple silicon, con una versione di prova della 6.0.0, tramite l'automazione dell'IDE: **Visualizza > Chat** è presente, e l'editor di un file C# offre la sorgente di completamento di Chat. Non ho inviato un messaggio né chiesto un suggerimento, quindi tutto il resto di questa pagina proviene dalle note di rilascio. Windows e Linux non sono stati provati.
