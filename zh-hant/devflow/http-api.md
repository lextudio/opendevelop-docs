# HTTP API

每個代理程式在 `/api/v1` 下回應相同的要求。表格取自代理程式的 README 和它的路由清單。如果某個要求為撰寫這些頁面而實際執行過，會有欄位或句子說明。範例使用[在你的應用程式中加入 DevFlow](add-to-your-app.md) 中的連接埠 9500。要求內容是 JSON，標頭為 `Content-Type: application/json`。

## 查看 {#look}

| 要求 | 回應 |
|---|---|
| `GET /agent/status`（已執行） | 架構、版本、連接埠，以及代理程式能做什麼。 |
| `GET /ui/tree`（已執行） | 以樹狀結構呈現的視窗及其控制項。每個節點有 `id`、`type`、`text`、`isVisible`、`isEnabled` 和 `bounds`。 |
| `GET /ui/elements/{id}` | 單一控制項。 |
| `GET /ui/screenshot`（在 OpenDevelop 中執行過） | 一張圖片。加上 `?id=<id>` 則是該 id 的視窗或控制項。 |
| `GET /ui/query-selector`、`GET /ui/hit-test`、`POST /ui/assert` | 用 CSS 樣式的選取器查詢控制項、尋找某一點上的控制項，以及檢查條件。 |
| `GET /network/requests` | 應用程式用 `DevFlowHttp.CreateClient()` 發出的 HTTP 要求。 |

開啟中的彈出視窗（例如功能表和下拉式清單）是樹狀結構中獨立的最上層 `PopupRoot` 型別節點。視窗的螢幕擷取不包含它們；請用彈出視窗自己的 `id` 要求。

## 操作 {#act}

| 要求 | 內容 |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`、`focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` 或 `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`、`drag`、`move`、`press`、`drag-move`、`release` | 以螢幕座標進行指標輸入。`drag` 以一個要求完成整個手勢；`press`、`drag-move` 和 `release` 把它拆開。 |
| `POST /ui/actions/keydown`、`keyup` | 按住和放開按鍵。 |
| `POST /ui/actions/batch` | 一個要求中包含多個動作。 |

`elementId` 也可以是控制項的名稱（如果它有名稱），例如 `NameBox`。為撰寫文件對 OpenDevelop 執行過的有：以 `elementId` 使用 `tap` 和 `fill`，以及用視窗的 `id` 擷取該視窗。沒有執行過的有：`clear`、`focus`、`key`、`scroll`、指標動作、`batch`、各查詢與 `assert`，以及網路清單。它們的要求內容見代理程式的 README。

## 自訂動作 {#custom-actions}

| 要求 | 作用 |
|---|---|
| `GET /invoke/actions` | 列出應用程式以 `[DevFlowAction]` 標記的動作及其參數。 |
| `POST /invoke/actions/{name}` | 呼叫其中一個。內容為 `{"args":[...]}`。回應包含 `success`、`returnValue` 和 `returnType`。 |

## 租約 {#lease}

在呼叫端持有**租約**之前，代理程式會拒絕任何變更應用程式的要求，例如點按或呼叫自訂動作。讀取類要求不需要租約。沒有租約時，回應狀態為 409，帶有 `"reason":"lease"` 和文字 "Another DevFlow session is driving this app"。

用你自選的名稱取得租約，並在每個變更類要求的 `X-DevFlow-Lease` 標頭中傳送同一名稱：

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

取得租約的回應顯示 `"youHold": true` 和 `"expiresInMs": 10000`。十秒內沒有任何要求，租約就會釋放，因此長時間暫停時需要傳送 `{"action":"heartbeat","leaseId":"my-script"}`。用 `{"action":"release",...}` 歸還。`{"action":"status"}` 可查詢目前由誰持有。第二個呼叫端只有加上 `"force": true` 才能從第一個手上奪走租約。

沒有任何人持有租約時，回應文字會誤導人：你沒有取得租約時也會出現同樣的文字。你自己的應用程式可以用 `AgentOptions.RequireMutationLease = false` 關閉這項檢查。

租約可避免兩個呼叫端（例如兩個指令碼）同時操作同一個應用程式。
