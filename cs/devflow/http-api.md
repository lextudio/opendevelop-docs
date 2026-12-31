# Rozhraní HTTP API

Každý agent odpovídá na stejné požadavky pod `/api/v1`. Tabulky pocházejí ze souboru README agenta a z jeho seznamu tras. Sloupec nebo věta uvádí, kdy byl požadavek pro tyto stránky spuštěn. Příklady používají port 9500 ze stránky [Přidání DevFlow do aplikace](add-to-your-app.md). Těla jsou ve formátu JSON s hlavičkou `Content-Type: application/json`.

## Prohlížení {#look}

| Požadavek | Odpověď |
|---|---|
| `GET /agent/status` (spuštěno) | Framework, verze, port a to, co agent umí. |
| `GET /ui/tree` (spuštěno) | Okna a jejich ovládací prvky jako strom. Každý uzel má `id`, `type`, `text`, `isVisible`, `isEnabled` a `bounds`. |
| `GET /ui/elements/{id}` | Jeden ovládací prvek. |
| `GET /ui/screenshot` (spuštěno v OpenDevelopu) | Snímek. S parametrem `?id=<id>` jde o okno nebo ovládací prvek s tímto id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Vyhledání ovládacích prvků selektorem ve stylu CSS, nalezení ovládacího prvku v daném bodě a ověření podmínky. |
| `GET /network/requests` | Požadavky HTTP, které aplikace provedla pomocí `DevFlowHttp.CreateClient()`. |

Otevřená vyskakovací okna, například nabídky a rozevírací seznamy, jsou ve stromu samostatné uzly nejvyšší úrovně typu `PopupRoot`. Snímek okna je neobsahuje; o vyskakovací okno požádejte podle jeho vlastního `id`.

## Ovládání {#act}

| Požadavek | Tělo |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` nebo `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Vstup ukazatele na souřadnicích obrazovky. `drag` provede celé gesto v jednom požadavku; `press`, `drag-move` a `release` ho rozdělují. |
| `POST /ui/actions/keydown`, `keyup` | Podržení a uvolnění klávesy. |
| `POST /ui/actions/batch` | Několik akcí v jednom požadavku. |

Hodnotou `elementId` může být i název ovládacího prvku, který nějaký má, například `NameBox`. Pro dokumentaci bylo proti OpenDevelopu spuštěno: `tap` a `fill` s `elementId` a snímek okna podle jeho `id`. Spuštěno nebylo: `clear`, `focus`, `key`, `scroll`, akce ukazatele, `batch`, dotazy a `assert` a seznam síťových požadavků. Jejich těla jsou popsána v README agenta.

## Vlastní akce {#custom-actions}

| Požadavek | Co dělá |
|---|---|
| `GET /invoke/actions` | Vypíše akce, které aplikace označila atributem `[DevFlowAction]`, s jejich parametry. |
| `POST /invoke/actions/{name}` | Zavolá jednu z nich. Tělo `{"args":[...]}`. Odpověď obsahuje `success`, `returnValue` a `returnType`. |

## Rezervace (lease) {#lease}

Agent odmítne každý požadavek, který mění aplikaci, například klepnutí nebo volání vlastní akce, dokud volající nedrží **rezervaci (lease)**. Požadavky na čtení ji nepotřebují. Bez rezervace je odpovědí stav 409 s `"reason":"lease"` a textem „Another DevFlow session is driving this app“.

Rezervaci si vyžádejte pod názvem podle vlastního výběru a tentýž název posílejte v hlavičce `X-DevFlow-Lease` u každého požadavku, který něco mění:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Odpověď na žádost uvádí `"youHold": true` a `"expiresInMs": 10000`. Rezervace se uvolní po deseti sekundách bez požadavku, takže dlouhá pauza vyžaduje `{"action":"heartbeat","leaseId":"my-script"}`. Vraťte ji pomocí `{"action":"release",...}`. `{"action":"status"}` řekne, kdo ji drží. Druhý volající může rezervaci prvnímu převzít jen s `"force": true`.

Text odpovědi je zavádějící, když rezervaci nikdo nedrží: objeví se i tehdy, když jste si o ni nepožádali. Vaše aplikace může kontrolu vypnout pomocí `AgentOptions.RequireMutationLease = false`.

Rezervace brání tomu, aby dva volající, například dva skripty, ovládali tutéž aplikaci současně.
