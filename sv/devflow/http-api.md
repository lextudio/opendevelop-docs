# HTTP-API:et

Varje agent svarar på samma förfrågningar under `/api/v1`. Tabellerna kommer från agentens README och dess lista över rutter. En kolumn eller mening anger när en förfrågan har körts för dessa sidor. Exemplen använder port 9500 från [Lägg till DevFlow i ditt program](add-to-your-app.md). Brödtexterna är JSON med rubriken `Content-Type: application/json`.

## Titta {#look}

| Förfrågan | Svar |
|---|---|
| `GET /agent/status` (körd) | Ramverk, version, port och vad agenten kan göra. |
| `GET /ui/tree` (körd) | Fönstren och deras kontroller som ett träd. Varje nod har ett `id`, en `type`, `text`, `isVisible`, `isEnabled` och `bounds`. |
| `GET /ui/elements/{id}` | En kontroll. |
| `GET /ui/screenshot` (körd i OpenDevelop) | En bild. Med `?id=<id>` visar den fönstret eller kontrollen med det id:t. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Slå upp kontroller med en väljare i CSS-stil, hitta kontrollen vid en punkt och kontrollera ett villkor. |
| `GET /network/requests` | De HTTP-förfrågningar som programmet har gjort med `DevFlowHttp.CreateClient()`. |

Öppna popupfönster, såsom menyer och listrutor, är separata noder på toppnivå av typen `PopupRoot` i trädet. En skärmbild av ett fönster innehåller dem inte; begär popupfönstret med dess eget `id`.

## Agera {#act}

| Förfrågan | Brödtext |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` eller `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Pekarinmatning vid skärmkoordinater. `drag` gör en hel gest i en förfrågan; `press`, `drag-move` och `release` delar upp den. |
| `POST /ui/actions/keydown`, `keyup` | Håll ned och släpp en tangent. |
| `POST /ui/actions/batch` | Flera åtgärder i en förfrågan. |

Ett `elementId` kan också vara namnet på en kontroll som har ett, till exempel `NameBox`. Körda mot OpenDevelop för dokumentationen: `tap` och `fill` med ett `elementId`, och skärmbilden av ett fönster med dess `id`. Inte körda: `clear`, `focus`, `key`, `scroll`, pekaråtgärderna, `batch`, frågorna och `assert`, samt nätverkslistan. Deras brödtexter finns i agentens README.

## Anpassade åtgärder {#custom-actions}

| Förfrågan | Vad den gör |
|---|---|
| `GET /invoke/actions` | Listar de åtgärder som programmet har markerat med `[DevFlowAction]`, med deras parametrar. |
| `POST /invoke/actions/{name}` | Anropar en. Brödtext `{"args":[...]}`. Svaret har `success`, `returnValue` och `returnType`. |

## Lån (lease) {#lease}

En agent avvisar alla förfrågningar som ändrar programmet, till exempel ett tryck eller ett anrop av en anpassad åtgärd, tills anroparen innehar **lånet** (lease). Förfrågningar som bara läser behöver inget. Utan lån blir svaret status 409 med `"reason":"lease"` och texten "Another DevFlow session is driving this app".

Ta lånet med ett namn som du väljer, och skicka samma namn i rubriken `X-DevFlow-Lease` i varje förfrågan som ändrar något:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Svaret på anspråket säger `"youHold": true` och `"expiresInMs": 10000`. Lånet släpps efter tio sekunder utan förfrågningar, så en lång paus kräver `{"action":"heartbeat","leaseId":"my-script"}`. Lämna tillbaka det med `{"action":"release",...}`. `{"action":"status"}` talar om vem som har det. En andra anropare kan ta lånet från den första endast med `"force": true`.

Svarets text är vilseledande när ingen har lånet: den visas också när du inte har tagit något. Ditt eget program kan stänga av kontrollen med `AgentOptions.RequireMutationLease = false`.

Lånet hindrar två anropare, till exempel två skript, från att styra samma program samtidigt.
