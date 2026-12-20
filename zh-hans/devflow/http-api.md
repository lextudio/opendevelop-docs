# HTTP API

每个代理都在 `/api/v1` 下响应相同的请求。表格来自代理的 README 和它的路由列表。某一列或某句话会说明该请求是否为这些页面实际运行过。示例使用[把 DevFlow 添加到你的应用程序](add-to-your-app.md)里的端口 9500。请求体是 JSON，带请求头 `Content-Type: application/json`。

## 查看 {#look}

| 请求 | 返回 |
|---|---|
| `GET /agent/status`（已运行） | 框架、版本、端口，以及代理能做什么。 |
| `GET /ui/tree`（已运行） | 窗口及其控件组成的树。每个节点有 `id`、`type`、`text`、`isVisible`、`isEnabled` 和 `bounds`。 |
| `GET /ui/elements/{id}` | 单个控件。 |
| `GET /ui/screenshot`（在 OpenDevelop 中运行过） | 一张图片。带 `?id=<id>` 时是该 id 对应的窗口或控件。 |
| `GET /ui/query-selector`、`GET /ui/hit-test`、`POST /ui/assert` | 用 CSS 风格的选择器查找控件、查找某个点上的控件，以及检查某个条件。 |
| `GET /network/requests` | 应用程序用 `DevFlowHttp.CreateClient()` 发出的 HTTP 请求。 |

打开的弹出窗口（例如菜单和下拉列表）在树里是类型为 `PopupRoot` 的独立顶层节点。窗口截图不包含它们；请用它自己的 `id` 单独请求。

## 操作 {#act}

| 请求 | 请求体 |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`、`focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` 或 `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`、`drag`、`move`、`press`、`drag-move`、`release` | 在屏幕坐标处的指针输入。`drag` 在一个请求里完成整个手势；`press`、`drag-move` 和 `release` 把它分步执行。 |
| `POST /ui/actions/keydown`、`keyup` | 按住和松开按键。 |
| `POST /ui/actions/batch` | 一个请求里执行多个操作。 |

`elementId` 也可以是带名称的控件的名称，例如 `NameBox`。为撰写本文档对 OpenDevelop 运行过的有：带 `elementId` 的 `tap` 和 `fill`，以及按 `id` 截取窗口。没有运行过：`clear`、`focus`、`key`、`scroll`、指针操作、`batch`、查询和 `assert`，以及网络请求列表。它们的请求体见代理的 README。

## 自定义动作 {#custom-actions}

| 请求 | 作用 |
|---|---|
| `GET /invoke/actions` | 列出应用程序用 `[DevFlowAction]` 标记的动作及其参数。 |
| `POST /invoke/actions/{name}` | 调用一个动作。请求体为 `{"args":[...]}`。返回值包含 `success`、`returnValue` 和 `returnType`。 |

## 租约 {#lease}

在调用方持有**租约**之前，代理会拒绝任何改动应用程序的请求，例如点击或调用自定义动作。读取请求不需要租约。没有租约时返回状态码 409，带 `"reason":"lease"` 和文本 "Another DevFlow session is driving this app"。

用你自选的名称申领租约，并在每个改动请求的请求头 `X-DevFlow-Lease` 里发送同一个名称：

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

申领请求的回应里有 `"youHold": true` 和 `"expiresInMs": 10000`。十秒没有请求，租约就会释放，所以长时间停顿需要发送 `{"action":"heartbeat","leaseId":"my-script"}`。用 `{"action":"release",...}` 归还租约。`{"action":"status"}` 可以查看由谁持有。第二个调用方只有带上 `"force": true` 才能从第一个手里拿走租约。

当没有人持有租约时，回应里的文字容易让人误解：你只是还没申领时也会出现它。你自己的应用程序可以用 `AgentOptions.RequireMutationLease = false` 关闭这项检查。

租约用来防止两个调用方（例如两个脚本）同时操作同一个应用程序。
