# Die HTTP-API

Jeder Agent beantwortet dieselben Anfragen unter `/api/v1`. Die Tabellen stammen aus der README des Agents und seiner Routenliste. Eine Spalte oder ein Satz sagt, wann eine Anfrage für diese Seiten ausgeführt wurde. Die Beispiele verwenden den Port 9500 aus [DevFlow zu Ihrer Anwendung hinzufügen](add-to-your-app.md). Bodys sind JSON mit dem Header `Content-Type: application/json`.

## Ansehen {#look}

| Anfrage | Antwort |
|---|---|
| `GET /agent/status` (ausgeführt) | Framework, Version, Port und was der Agent kann. |
| `GET /ui/tree` (ausgeführt) | Die Fenster und ihre Steuerelemente als Baum. Jeder Knoten hat eine `id`, einen `type`, `text`, `isVisible`, `isEnabled` und `bounds`. |
| `GET /ui/elements/{id}` | Ein Steuerelement. |
| `GET /ui/screenshot` (in OpenDevelop ausgeführt) | Ein Bild. Mit `?id=<id>` ist es das Fenster oder Steuerelement mit dieser ID. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Steuerelemente mit einem CSS-artigen Selektor suchen, das Steuerelement an einem Punkt finden und eine Bedingung prüfen. |
| `GET /network/requests` | Die HTTP-Anfragen, die die Anwendung mit `DevFlowHttp.CreateClient()` gestellt hat. |

Offene Popups, etwa Menüs und Dropdownlisten, sind im Baum eigene Knoten der obersten Ebene vom Typ `PopupRoot`. Ein Screenshot eines Fensters enthält sie nicht; fragen Sie das Popup über seine eigene `id` ab.

## Bedienen {#act}

| Anfrage | Body |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` oder `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Zeigereingaben an Bildschirmkoordinaten. `drag` führt eine ganze Geste in einer Anfrage aus; `press`, `drag-move` und `release` teilen sie auf. |
| `POST /ui/actions/keydown`, `keyup` | Eine Taste gedrückt halten und loslassen. |
| `POST /ui/actions/batch` | Mehrere Aktionen in einer Anfrage. |

Eine `elementId` kann auch der Name eines Steuerelements sein, das einen hat, zum Beispiel `NameBox`. Für die Dokumentation gegen OpenDevelop ausgeführt: `tap` und `fill` mit einer `elementId` sowie der Screenshot eines Fensters anhand seiner `id`. Nicht ausgeführt: `clear`, `focus`, `key`, `scroll`, die Zeigeraktionen, `batch`, die Abfragen und `assert` sowie die Netzwerkliste. Ihre Bodys stehen in der README des Agents.

## Benutzerdefinierte Aktionen {#custom-actions}

| Anfrage | Was sie tut |
|---|---|
| `GET /invoke/actions` | Listet die Aktionen, die die Anwendung mit `[DevFlowAction]` markiert hat, mit ihren Parametern. |
| `POST /invoke/actions/{name}` | Ruft eine auf. Body `{"args":[...]}`. Die Antwort enthält `success`, `returnValue` und `returnType`. |

## Lease {#lease}

Ein Agent lehnt jede Anfrage ab, die die Anwendung verändert, etwa ein Antippen oder den Aufruf einer benutzerdefinierten Aktion, bis der Aufrufer den **Lease** hält. Lesende Anfragen brauchen keinen. Ohne Lease ist die Antwort der Status 409 mit `"reason":"lease"` und dem Text „Another DevFlow session is driving this app“.

Beanspruchen Sie den Lease unter einem Namen Ihrer Wahl und senden Sie denselben Namen im Header `X-DevFlow-Lease` jeder verändernden Anfrage:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Die Antwort auf die Beanspruchung enthält `"youHold": true` und `"expiresInMs": 10000`. Der Lease wird nach zehn Sekunden ohne Anfrage freigegeben, daher braucht eine lange Pause `{"action":"heartbeat","leaseId":"my-script"}`. Geben Sie ihn mit `{"action":"release",...}` zurück. `{"action":"status"}` sagt, wer ihn hält. Ein zweiter Aufrufer kann dem ersten den Lease nur mit `"force": true` abnehmen.

Der Text der Antwort ist irreführend, wenn niemand den Lease hält: Er erscheint auch, wenn Sie keinen beansprucht haben. Ihre eigene Anwendung kann die Prüfung mit `AgentOptions.RequireMutationLease = false` abschalten.

Der Lease verhindert, dass zwei Aufrufer, zum Beispiel zwei Skripte, gleichzeitig dieselbe Anwendung bedienen.
