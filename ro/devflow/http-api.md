# API-ul HTTP

Fiecare agent răspunde la aceleași cereri sub `/api/v1`. Tabelele provin din README-ul agentului și din lista lui de rute. O coloană sau o propoziție spune când o cerere a fost rulată pentru aceste pagini. Exemplele folosesc portul 9500 din [Adăugați DevFlow la aplicația dumneavoastră](add-to-your-app.md). Corpurile sunt în format JSON, cu antetul `Content-Type: application/json`.

## Examinați {#look}

| Cerere | Răspuns |
|---|---|
| `GET /agent/status` (rulată) | Framework-ul, versiunea, portul și ce poate face agentul. |
| `GET /ui/tree` (rulată) | Ferestrele și controalele lor, sub formă de arbore. Fiecare nod are un `id`, un `type`, `text`, `isVisible`, `isEnabled` și `bounds`. |
| `GET /ui/elements/{id}` | Un singur control. |
| `GET /ui/screenshot` (rulată în OpenDevelop) | O captură. Cu `?id=<id>` este fereastra sau controlul cu acel id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Caută controale cu un selector în stil CSS, găsește controlul aflat într-un punct și verifică o condiție. |
| `GET /network/requests` | Cererile HTTP pe care aplicația le-a făcut cu `DevFlowHttp.CreateClient()`. |

Ferestrele pop-up deschise, cum ar fi meniurile și listele derulante, sunt noduri separate de nivel superior, de tip `PopupRoot`, în arbore. O captură a unei ferestre nu le include; cereți pop-up-ul prin `id`-ul lui.

## Acționați {#act}

| Cerere | Corp |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` sau `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Intrare de la pointer la coordonate de ecran. `drag` face un gest întreg într-o singură cerere; `press`, `drag-move` și `release` îl împart. |
| `POST /ui/actions/keydown`, `keyup` | Ține apăsată și eliberează o tastă. |
| `POST /ui/actions/batch` | Mai multe acțiuni într-o singură cerere. |

Un `elementId` poate fi și numele unui control care are unul, de exemplu `NameBox`. Rulate pe OpenDevelop pentru documentație: `tap` și `fill` cu un `elementId` și captura unei ferestre după `id`-ul ei. Nerulate: `clear`, `focus`, `key`, `scroll`, acțiunile de pointer, `batch`, interogările și `assert`, și lista de rețea. Corpurile lor sunt în README-ul agentului.

## Acțiuni personalizate {#custom-actions}

| Cerere | Ce face |
|---|---|
| `GET /invoke/actions` | Listează acțiunile pe care aplicația le-a marcat cu `[DevFlowAction]`, cu parametrii lor. |
| `POST /invoke/actions/{name}` | Apelează una. Corp `{"args":[...]}`. Răspunsul are `success`, `returnValue` și `returnType`. |

## Lease {#lease}

Un agent refuză orice cerere care modifică aplicația, cum ar fi o atingere sau un apel al unei acțiuni personalizate, până când apelantul deține **lease-ul**. Cererile de citire nu au nevoie de el. Fără lease, răspunsul este starea 409 cu `"reason":"lease"` și textul „Another DevFlow session is driving this app”.

Revendicați lease-ul cu un nume ales de dumneavoastră și trimiteți același nume în antetul `X-DevFlow-Lease` al fiecărei cereri care modifică ceva:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Răspunsul la revendicare spune `"youHold": true` și `"expiresInMs": 10000`. Lease-ul este eliberat după zece secunde fără nicio cerere, așa că o pauză lungă necesită `{"action":"heartbeat","leaseId":"my-script"}`. Returnați-l cu `{"action":"release",...}`. `{"action":"status"}` spune cine îl deține. Un al doilea apelant poate prelua lease-ul de la primul numai cu `"force": true`.

Textul răspunsului este înșelător atunci când nimeni nu deține lease-ul: apare și când nu ați revendicat unul. Propria aplicație poate dezactiva verificarea cu `AgentOptions.RequireMutationLease = false`.

Lease-ul împiedică doi apelanți, de exemplu două scripturi, să opereze aceeași aplicație în același timp.
