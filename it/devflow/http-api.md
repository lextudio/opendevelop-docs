# L'API HTTP

Ogni agente risponde alle stesse richieste sotto `/api/v1`. Le tabelle provengono dal README dell'agente e dal suo elenco di route. Una colonna o una frase indica quando una richiesta è stata eseguita per queste pagine. Gli esempi usano la porta 9500 di [Aggiungere DevFlow alla tua applicazione](add-to-your-app.md). I corpi sono in JSON con l'intestazione `Content-Type: application/json`.

## Osservare {#look}

| Richiesta | Risposta |
|---|---|
| `GET /agent/status` (eseguita) | Framework, versione, porta e che cosa sa fare l'agente. |
| `GET /ui/tree` (eseguita) | Le finestre e i relativi controlli come albero. Ogni nodo ha un `id`, un `type`, `text`, `isVisible`, `isEnabled` e `bounds`. |
| `GET /ui/elements/{id}` | Un singolo controllo. |
| `GET /ui/screenshot` (eseguita in OpenDevelop) | Un'immagine. Con `?id=<id>` è la finestra o il controllo con quell'id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Cercare controlli con un selettore in stile CSS, trovare il controllo in un punto e verificare una condizione. |
| `GET /network/requests` | Le richieste HTTP che l'applicazione ha effettuato con `DevFlowHttp.CreateClient()`. |

I popup aperti, come menu ed elenchi a discesa, sono nodi di primo livello separati di tipo `PopupRoot` nell'albero. Uno screenshot di una finestra non li include; richiedi il popup con il suo `id`.

## Agire {#act}

| Richiesta | Corpo |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` o `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Input del puntatore in coordinate dello schermo. `drag` esegue un intero gesto in una sola richiesta; `press`, `drag-move` e `release` lo suddividono. |
| `POST /ui/actions/keydown`, `keyup` | Tenere premuto e rilasciare un tasto. |
| `POST /ui/actions/batch` | Più azioni in una sola richiesta. |

Un `elementId` può anche essere il nome di un controllo che ne ha uno, ad esempio `NameBox`. Eseguite su OpenDevelop per la documentazione: `tap` e `fill` con un `elementId`, e lo screenshot di una finestra tramite il suo `id`. Non eseguite: `clear`, `focus`, `key`, `scroll`, le azioni del puntatore, `batch`, le query e `assert`, e l'elenco di rete. I loro corpi sono nel README dell'agente.

## Azioni personalizzate {#custom-actions}

| Richiesta | Che cosa fa |
|---|---|
| `GET /invoke/actions` | Elenca le azioni che l'applicazione ha contrassegnato con `[DevFlowAction]`, con i relativi parametri. |
| `POST /invoke/actions/{name}` | Ne chiama una. Corpo `{"args":[...]}`. La risposta contiene `success`, `returnValue` e `returnType`. |

## Lease {#lease}

Un agente rifiuta qualsiasi richiesta che modifica l'applicazione, come un tocco o una chiamata a un'azione personalizzata, finché il chiamante non detiene il **lease**. Le richieste di lettura non ne hanno bisogno. Senza un lease la risposta è lo stato 409 con `"reason":"lease"` e il testo "Another DevFlow session is driving this app".

Richiedi il lease con un nome a tua scelta e invia lo stesso nome nell'intestazione `X-DevFlow-Lease` di ogni richiesta che apporta modifiche:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

La risposta alla richiesta contiene `"youHold": true` e `"expiresInMs": 10000`. Il lease viene rilasciato dopo dieci secondi senza richieste, quindi una pausa lunga richiede `{"action":"heartbeat","leaseId":"my-script"}`. Restituiscilo con `{"action":"release",...}`. `{"action":"status"}` indica chi lo detiene. Un secondo chiamante può sottrarre il lease al primo solo con `"force": true`.

Il testo della risposta è fuorviante quando nessuno detiene il lease: compare anche quando non ne hai richiesto uno. La tua applicazione può disattivare il controllo con `AgentOptions.RequireMutationLease = false`.

Il lease impedisce che due chiamanti, ad esempio due script, operino contemporaneamente sulla stessa applicazione.
