# HTTP-API-et

Alle agenter svarer på de samme forespørslene under `/api/v1`. Tabellene kommer fra README-filen til agenten og listen over ruter. En kolonne eller en setning sier når en forespørsel ble kjørt for disse sidene. Eksemplene bruker port 9500 fra [Legg til DevFlow i programmet ditt](add-to-your-app.md). Innholdet er JSON med headeren `Content-Type: application/json`.

## Se {#look}

| Forespørsel | Svar |
|---|---|
| `GET /agent/status` (kjørt) | Rammeverk, versjon, port og hva agenten kan gjøre. |
| `GET /ui/tree` (kjørt) | Vinduene og kontrollene deres som et tre. Hver node har en `id`, en `type`, `text`, `isVisible`, `isEnabled` og `bounds`. |
| `GET /ui/elements/{id}` | Én kontroll. |
| `GET /ui/screenshot` (kjørt i OpenDevelop) | Et bilde. Med `?id=<id>` er det vinduet eller kontrollen med denne id-en. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Slå opp kontroller med en velger i CSS-stil, finn kontrollen i et punkt, og kontroller en betingelse. |
| `GET /network/requests` | HTTP-forespørslene som programmet har sendt med `DevFlowHttp.CreateClient()`. |

Åpne sprettoppvinduer, for eksempel menyer og rullegardinlister, er egne noder av typen `PopupRoot` øverst i treet. Et skjermbilde av et vindu tar ikke med dem; be om sprettoppvinduet med dets egen `id`.

## Utfør {#act}

| Forespørsel | Innhold |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` eller `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Pekerinndata på skjermkoordinater. `drag` utfører en hel bevegelse i én forespørsel; `press`, `drag-move` og `release` deler den opp. |
| `POST /ui/actions/keydown`, `keyup` | Holde nede og slippe en tast. |
| `POST /ui/actions/batch` | Flere handlinger i én forespørsel. |

En `elementId` kan også være navnet på en kontroll som har et navn, for eksempel `NameBox`. Kjørt mot OpenDevelop for dokumentasjonen: `tap` og `fill` med en `elementId`, og skjermbildet av et vindu med `id`-en. Ikke kjørt: `clear`, `focus`, `key`, `scroll`, pekerhandlingene, `batch`, spørringene og `assert`, og nettverkslisten. Innholdet deres er beskrevet i README-filen til agenten.

## Egendefinerte handlinger {#custom-actions}

| Forespørsel | Hva den gjør |
|---|---|
| `GET /invoke/actions` | Viser handlingene som programmet har merket med `[DevFlowAction]`, med parameterne deres. |
| `POST /invoke/actions/{name}` | Kaller en av dem. Innhold `{"args":[...]}`. Svaret har `success`, `returnValue` og `returnType`. |

## Leie {#lease}

En agent avviser enhver forespørsel som endrer programmet, for eksempel et trykk eller et kall av en egendefinert handling, inntil den som kaller, har **leien**. Forespørsler som bare leser, trenger ingen. Uten leie er svaret status 409 med `"reason":"lease"` og teksten «Another DevFlow session is driving this app».

Gjør krav på leien med et navn du velger selv, og send det samme navnet i headeren `X-DevFlow-Lease` i alle forespørsler som endrer noe:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Svaret på kravet sier `"youHold": true` og `"expiresInMs": 10000`. Leien frigis etter ti sekunder uten en forespørsel, så en lang pause krever `{"action":"heartbeat","leaseId":"my-script"}`. Gi den tilbake med `{"action":"release",...}`. `{"action":"status"}` forteller hvem som har den. En annen som kaller, kan bare ta leien fra den første med `"force": true`.

Teksten i svaret er misvisende når ingen har leien: Den vises også når du ikke har gjort krav på en. Ditt eget program kan slå av kontrollen med `AgentOptions.RequireMutationLease = false`.

Leien hindrer at to som kaller, for eksempel to skript, betjener det samme programmet samtidig.
