# Automatizzare OpenDevelop

OpenDevelop ospita un agente DevFlow. Uno script può avviare l'IDE, aprire un progetto, compilarlo e leggere il risultato. La documentazione di OpenDevelop se ne serve per acquisire i propri screenshot e per verificare che ogni comando di menu e scorciatoia nominati nel manuale esistano. Gli script si trovano nella cartella `tests` del [repository della documentazione](https://github.com/lextudio/opendevelop-docs).

## Avviare l'IDE per uno script {#start-the-ide-for-a-script}

Avvia il programma con queste impostazioni:

| Impostazione | Perché |
|---|---|
| Variabile di ambiente `DEVFLOW_AGENT_PORT=<port>` | La porta dell'agente. Il valore predefinito è 9299. |
| Variabile di ambiente `OD_TEST_MODE=1` | Salta la schermata iniziale e le domande del primo avvio. |
| Argomento `-configdir:<folder>` | Una nuova cartella per le impostazioni, in modo che le tue non vengano né lette né modificate. |
| Argomento `-addindir:<folder>` | Carica un componente aggiuntivo in più da una cartella. Facoltativo. |

Scegli una porta libera, attendi che l'agente risponda a `GET /api/v1/agent/status` e aspetta qualche secondo in più: una richiesta durante l'avvio può bloccare l'IDE.

## Azioni dell'IDE {#actions-of-the-ide}

L'IDE offre più di 500 azioni personalizzate. `GET /api/v1/invoke/actions` le elenca. I loro nomi iniziano con `od.`. Alcune di quelle usate in queste pagine:

| Azione | Che cosa fa |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Aprono la finestra Nuovo progetto, la compilano e la confermano. |
| `od.open-solution`, `od.open-file` | Aprono una soluzione e un file. |
| `od.build-solution` | Compila e restituisce gli errori. |
| `od.run-project`, `od.run-output` | Eseguono il progetto di avvio e ne leggono l'output della console. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Debug. |
| `od.menu.describe-path` | Elenca le voci di menu sotto un percorso dell'albero dei componenti aggiuntivi, come `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Il riquadro Unit test. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Operano sui designer visuali. |

Un'azione si chiama con `POST /api/v1/invoke/actions/<name>` e il corpo `{"args":[...]}`. Nella risposta, controlla `success` e `returnValue`; il silenzio non significa che sia andata a buon fine.

L'albero di finestre e controlli dell'IDE è disponibile in `GET /api/v1/ui/tree`. I suoi limiti sono relativi al contenuto della finestra. I menu e gli altri popup sono nodi separati di tipo `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` acquisisce un'immagine di una finestra tramite il suo id. Su macOS mostra solo le finestre del programma stesso, e uno schermo bloccato produce immagini vuote.

## Il lease nell'IDE {#the-lease-in-the-ide}

L'IDE richiede il lease come qualsiasi altro agente: una richiesta che apporta modifiche senza un lease in tuo possesso riceve la risposta "Another DevFlow session is driving this app", anche quando nessun altro ne detiene uno. Vedi [L'API HTTP](http-api.md#lease). L'IDE disattiva il controllo solo quando si avvia con `OD_TEST_MODE=1`, come fanno gli script della documentazione, che quindi non richiedono mai un lease. Senza quella variabile, richiedi prima il lease.
