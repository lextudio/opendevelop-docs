# HTTP API

모든 에이전트는 `/api/v1` 아래의 같은 요청에 응답합니다. 표는 에이전트의 README와 경로 목록에서 가져왔습니다. 열이나 문장에는 이 페이지를 위해 실행해 본 요청인지가 표시되어 있습니다. 예제는 [애플리케이션에 DevFlow 추가하기](add-to-your-app.md)의 9500 포트를 사용합니다. 본문은 `Content-Type: application/json` 헤더가 있는 JSON입니다.

## 조회 {#look}

| 요청 | 응답 |
|---|---|
| `GET /agent/status`(실행해 봄) | 프레임워크, 버전, 포트, 에이전트가 할 수 있는 일. |
| `GET /ui/tree`(실행해 봄) | 창과 컨트롤을 담은 트리. 각 노드에는 `id`, `type`, `text`, `isVisible`, `isEnabled`, `bounds`가 있습니다. |
| `GET /ui/elements/{id}` | 컨트롤 하나. |
| `GET /ui/screenshot`(OpenDevelop에서 실행해 봄) | 사진. `?id=<id>`를 붙이면 해당 id의 창이나 컨트롤입니다. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | CSS 스타일 선택자로 컨트롤을 조회하고, 특정 지점의 컨트롤을 찾고, 조건을 검사합니다. |
| `GET /network/requests` | 애플리케이션이 `DevFlowHttp.CreateClient()`로 보낸 HTTP 요청. |

메뉴나 드롭다운처럼 열려 있는 팝업은 트리에서 `PopupRoot` 형식의 별도 최상위 노드입니다. 창의 스크린샷에는 포함되지 않으므로 팝업 자체의 `id`로 요청하세요.

## 조작 {#act}

| 요청 | 본문 |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` 또는 `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | 화면 좌표의 포인터 입력. `drag`는 한 번의 요청으로 전체 제스처를 수행하고, `press`, `drag-move`, `release`는 이를 나눕니다. |
| `POST /ui/actions/keydown`, `keyup` | 키를 누르고 있거나 놓습니다. |
| `POST /ui/actions/batch` | 한 번의 요청으로 여러 작업을 수행합니다. |

`elementId`는 이름이 있는 컨트롤의 이름일 수도 있습니다(예: `NameBox`). 문서를 위해 OpenDevelop을 대상으로 실행해 본 것은 `elementId`를 사용한 `tap`과 `fill`, 그리고 `id`로 지정한 창의 스크린샷입니다. `clear`, `focus`, `key`, `scroll`, 포인터 작업, `batch`, 조회와 `assert`, 네트워크 목록은 실행해 보지 않았습니다. 본문 형식은 에이전트 README에 있습니다.

## 사용자 지정 작업 {#custom-actions}

| 요청 | 하는 일 |
|---|---|
| `GET /invoke/actions` | 애플리케이션이 `[DevFlowAction]`으로 표시한 작업을 매개 변수와 함께 나열합니다. |
| `POST /invoke/actions/{name}` | 작업 하나를 호출합니다. 본문은 `{"args":[...]}`입니다. 응답에는 `success`, `returnValue`, `returnType`이 있습니다. |

## 리스 {#lease}

에이전트는 호출자가 **리스(lease)**를 보유할 때까지, 탭이나 사용자 지정 작업 호출처럼 애플리케이션을 변경하는 요청을 모두 거부합니다. 읽기 요청에는 필요하지 않습니다. 리스가 없으면 응답은 상태 409이며, `"reason":"lease"`와 "Another DevFlow session is driving this app"이라는 텍스트가 있습니다.

원하는 이름으로 리스를 요청하고, 변경 요청마다 `X-DevFlow-Lease` 헤더에 같은 이름을 보냅니다.

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

요청의 응답에는 `"youHold": true`와 `"expiresInMs": 10000`이 있습니다. 요청이 없으면 10초 후에 리스가 해제되므로, 오래 쉬는 경우에는 `{"action":"heartbeat","leaseId":"my-script"}`가 필요합니다. 반환할 때는 `{"action":"release",...}`를 사용합니다. `{"action":"status"}`는 누가 보유하고 있는지 알려 줍니다. 두 번째 호출자는 `"force": true`를 지정해야만 첫 번째 호출자에게서 리스를 가져올 수 있습니다.

응답 텍스트는 아무도 리스를 보유하지 않을 때 오해를 부릅니다. 리스를 요청하지 않은 경우에도 같은 텍스트가 나타나기 때문입니다. 자신의 애플리케이션에서는 `AgentOptions.RequireMutationLease = false`로 검사를 끌 수 있습니다.

리스는 두 호출자(예: 두 스크립트)가 같은 애플리케이션을 동시에 조작하지 못하게 합니다.
