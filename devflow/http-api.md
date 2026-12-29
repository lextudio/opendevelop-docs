# The HTTP API

Every agent answers the same requests under `/api/v1`. The tables come from the agent's README and its route list. A column or
sentence says when a request was run for these pages. The examples use the port 9500 of
[Add DevFlow to your application](add-to-your-app.md). Bodies are JSON with the header `Content-Type: application/json`.

## Look {#look}

| Request | Answer |
|---|---|
| `GET /agent/status` (run) | Framework, version, port, and what the agent can do. |
| `GET /ui/tree` (run) | The windows and their controls as a tree. Each node has an `id`, a `type`, `text`, `isVisible`, `isEnabled` and `bounds`. |
| `GET /ui/elements/{id}` | One control. |
| `GET /ui/screenshot` (run in OpenDevelop) | A picture. With `?id=<id>` it is the window or control with that id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Look up controls with a CSS-style selector, find the control at a point, and check a condition. |
| `GET /network/requests` | The HTTP requests that the application made with `DevFlowHttp.CreateClient()`. |

Open popups, such as menus and drop-downs, are separate top-level nodes of type `PopupRoot` in the tree. A screenshot of a
window does not include them; ask for the popup by its own `id`.

## Act {#act}

| Request | Body |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` or `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Pointer input at screen coordinates. `drag` does a whole gesture in one request; `press`, `drag-move` and `release` split it. |
| `POST /ui/actions/keydown`, `keyup` | Hold and release a key. |
| `POST /ui/actions/batch` | Several actions in one request. |

An `elementId` can also be the name of a control that has one, for example `NameBox`. Run against OpenDevelop for the
documentation: `tap` and `fill` with an `elementId`, and the screenshot of a window by its `id`. Not run: `clear`, `focus`, `key`,
`scroll`, the pointer actions, `batch`, the queries and `assert`, and the network list. Their bodies are in the agent README.

## Custom actions {#custom-actions}

| Request | What it does |
|---|---|
| `GET /invoke/actions` | Lists the actions that the application marked with `[DevFlowAction]`, with their parameters. |
| `POST /invoke/actions/{name}` | Calls one. Body `{"args":[...]}`. The answer has `success`, `returnValue` and `returnType`. |

## Lease {#lease}

An agent refuses any request that changes the application, such as a tap or a call to a custom action, until
the caller holds the **lease**. Reading requests need none. Without a lease the answer is status 409 with
`"reason":"lease"` and the text "Another DevFlow session is driving this app".

Claim the lease with a name of your choice, and send the same name in the header `X-DevFlow-Lease` of every changing request:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

The claim answer says `"youHold": true` and `"expiresInMs": 10000`. The lease is released after ten seconds without a
request, so a long pause needs `{"action":"heartbeat","leaseId":"my-script"}`. Give it back with `{"action":"release",...}`.
`{"action":"status"}` tells who holds it. A second caller can take the lease from the first only with `"force": true`.

The text of the answer is misleading when nobody holds the lease: it also appears when you have not claimed one. Your own
application can turn the check off with `AgentOptions.RequireMutationLease = false`.

The lease keeps two callers, for example two scripts, from operating the same application at the same time.
