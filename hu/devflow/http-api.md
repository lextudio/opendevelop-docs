# A HTTP API

Minden ügynök ugyanazokra a kérésekre válaszol a `/api/v1` útvonal alatt. A táblázatok az ügynök README-fájljából és útvonallistájából származnak. Egy oszlop vagy mondat jelzi, ha egy kérést ezekhez a lapokhoz lefuttattunk. A példák [A DevFlow hozzáadása az alkalmazásához](add-to-your-app.md) című lap 9500-as portját használják. A törzsek JSON formátumúak, `Content-Type: application/json` fejléccel.

## Megtekintés {#look}

| Kérés | Válasz |
|---|---|
| `GET /agent/status` (lefuttatva) | Keretrendszer, verzió, port, és hogy mire képes az ügynök. |
| `GET /ui/tree` (lefuttatva) | Az ablakok és vezérlőik fa formájában. Minden csomópontnak van `id`, `type`, `text`, `isVisible`, `isEnabled` és `bounds` mezője. |
| `GET /ui/elements/{id}` | Egy vezérlő. |
| `GET /ui/screenshot` (OpenDevelopban lefuttatva) | Egy kép. `?id=<id>` esetén az adott azonosítójú ablak vagy vezérlő képe. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Vezérlők keresése CSS-stílusú szelektorral, a vezérlő megkeresése egy pontban, és egy feltétel ellenőrzése. |
| `GET /network/requests` | Azok a HTTP-kérések, amelyeket az alkalmazás a `DevFlowHttp.CreateClient()` segítségével küldött. |

A megnyitott előugró ablakok, például a menük és a legördülő listák, külön, `PopupRoot` típusú legfelső szintű csomópontok a fában. Az ablakról készült képernyőkép nem tartalmazza őket; az előugró ablakot a saját `id` értékével kérje le.

## Műveletek végrehajtása {#act}

| Kérés | Törzs |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` vagy `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Mutatóbevitel képernyő-koordinátákon. A `drag` egy teljes mozdulatot végez egyetlen kérésben; a `press`, a `drag-move` és a `release` ezt részekre bontja. |
| `POST /ui/actions/keydown`, `keyup` | Egy billentyű lenyomva tartása és felengedése. |
| `POST /ui/actions/batch` | Több művelet egyetlen kérésben. |

Az `elementId` lehet egy névvel rendelkező vezérlő neve is, például `NameBox`. A dokumentációhoz az OpenDevelopon lefuttattuk: a `tap` és a `fill` műveletet `elementId` megadásával, valamint egy ablak képernyőképét az `id` értéke alapján. Nem futtattuk le: `clear`, `focus`, `key`, `scroll`, a mutatóműveletek, `batch`, a lekérdezések és az `assert`, valamint a hálózati lista. Ezek törzse az ügynök README-fájljában található.

## Egyéni műveletek {#custom-actions}

| Kérés | Mit tesz |
|---|---|
| `GET /invoke/actions` | Felsorolja az alkalmazás `[DevFlowAction]` attribútummal megjelölt műveleteit a paramétereikkel. |
| `POST /invoke/actions/{name}` | Meghív egyet. A törzs: `{"args":[...]}`. A válaszban `success`, `returnValue` és `returnType` szerepel. |

## Bérlet (lease) {#lease}

Az ügynök minden olyan kérést elutasít, amely módosítja az alkalmazást, például egy koppintást vagy egy egyéni művelet hívását, amíg a hívó nem birtokolja a **bérletet** (lease). Az olvasó kérésekhez nincs rá szükség. Bérlet nélkül a válasz 409-es állapotkód `"reason":"lease"` értékkel és a „Another DevFlow session is driving this app” szöveggel.

Igényelje a bérletet egy tetszőleges névvel, és minden módosító kérés `X-DevFlow-Lease` fejlécében küldje el ugyanezt a nevet:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Az igénylésre adott válasz `"youHold": true` és `"expiresInMs": 10000` értéket tartalmaz. A bérlet tíz másodperc kérés nélkül töltött idő után felszabadul, ezért hosszabb szünethez `{"action":"heartbeat","leaseId":"my-script"}` szükséges. Visszaadni a `{"action":"release",...}` kéréssel lehet. A `{"action":"status"}` megmondja, ki birtokolja. Egy második hívó csak `"force": true` megadásával veheti el a bérletet az elsőtől.

A válasz szövege félrevezető, ha senki sem birtokolja a bérletet: akkor is megjelenik, ha Ön nem igényelte. A saját alkalmazása kikapcsolhatja az ellenőrzést az `AgentOptions.RequireMutationLease = false` beállítással.

A bérlet megakadályozza, hogy két hívó, például két parancsfájl, egyszerre működtesse ugyanazt az alkalmazást.
