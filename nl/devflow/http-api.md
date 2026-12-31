# De HTTP-API

Elke agent beantwoordt dezelfde aanvragen onder `/api/v1`. De tabellen komen uit de README van de agent en uit zijn lijst met routes. Een kolom of zin vermeldt wanneer een aanvraag voor deze pagina’s is uitgevoerd. De voorbeelden gebruiken poort 9500 uit [DevFlow aan uw toepassing toevoegen](add-to-your-app.md). Body’s zijn JSON met de header `Content-Type: application/json`.

## Kijken {#look}

| Aanvraag | Antwoord |
|---|---|
| `GET /agent/status` (uitgevoerd) | Framework, versie, poort en wat de agent kan. |
| `GET /ui/tree` (uitgevoerd) | De vensters en hun besturingselementen als boom. Elk knooppunt heeft een `id`, een `type`, `text`, `isVisible`, `isEnabled` en `bounds`. |
| `GET /ui/elements/{id}` | Eén besturingselement. |
| `GET /ui/screenshot` (uitgevoerd in OpenDevelop) | Een afbeelding. Met `?id=<id>` is het het venster of besturingselement met die id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Besturingselementen opzoeken met een selector in CSS-stijl, het besturingselement op een punt zoeken en een voorwaarde controleren. |
| `GET /network/requests` | De HTTP-aanvragen die de toepassing heeft gedaan met `DevFlowHttp.CreateClient()`. |

Geopende pop-ups, zoals menu’s en vervolgkeuzelijsten, zijn afzonderlijke knooppunten op het hoogste niveau van het type `PopupRoot` in de boom. Een schermafbeelding van een venster bevat ze niet; vraag de pop-up op met zijn eigen `id`.

## Handelen {#act}

| Aanvraag | Body |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` of `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Aanwijzerinvoer op schermcoördinaten. `drag` voert een heel gebaar in één aanvraag uit; `press`, `drag-move` en `release` splitsen het op. |
| `POST /ui/actions/keydown`, `keyup` | Een toets ingedrukt houden en loslaten. |
| `POST /ui/actions/batch` | Meerdere acties in één aanvraag. |

Een `elementId` kan ook de naam zijn van een besturingselement dat er een heeft, bijvoorbeeld `NameBox`. Voor de documentatie uitgevoerd tegen OpenDevelop: `tap` en `fill` met een `elementId`, en de schermafbeelding van een venster op basis van zijn `id`. Niet uitgevoerd: `clear`, `focus`, `key`, `scroll`, de aanwijzeracties, `batch`, de query’s en `assert`, en de netwerklijst. Hun body’s staan in de README van de agent.

## Aangepaste acties {#custom-actions}

| Aanvraag | Wat deze doet |
|---|---|
| `GET /invoke/actions` | Geeft een lijst van de acties die de toepassing met `[DevFlowAction]` heeft gemarkeerd, met hun parameters. |
| `POST /invoke/actions/{name}` | Roept er een aan. Body `{"args":[...]}`. Het antwoord bevat `success`, `returnValue` en `returnType`. |

## Lease {#lease}

Een agent weigert elke aanvraag die de toepassing wijzigt, zoals een tik of een aanroep van een aangepaste actie, totdat de aanroeper de **lease** heeft. Voor aanvragen die alleen lezen is geen lease nodig. Zonder lease is het antwoord status 409 met `"reason":"lease"` en de tekst "Another DevFlow session is driving this app".

Claim de lease met een naam naar keuze en stuur dezelfde naam mee in de header `X-DevFlow-Lease` van elke wijzigende aanvraag:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Het antwoord op de claim bevat `"youHold": true` en `"expiresInMs": 10000`. De lease wordt vrijgegeven na tien seconden zonder aanvraag, dus een lange pauze vereist `{"action":"heartbeat","leaseId":"my-script"}`. Geef hem terug met `{"action":"release",...}`. `{"action":"status"}` vertelt wie hem heeft. Een tweede aanroeper kan de lease alleen met `"force": true` van de eerste overnemen.

De tekst van het antwoord is misleidend wanneer niemand de lease heeft: hij verschijnt ook wanneer u er geen hebt geclaimd. Uw eigen toepassing kan de controle uitschakelen met `AgentOptions.RequireMutationLease = false`.

De lease voorkomt dat twee aanroepers, bijvoorbeeld twee scripts, tegelijk dezelfde toepassing bedienen.
