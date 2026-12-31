# HTTP API

どのエージェントも、`/api/v1` の下の同じ要求に応答します。表は、エージェントの README とルート一覧をもとにしています。このドキュメントのために実際に要求を実行した場合は、列や文でそのことを示しています。例では、[アプリケーションに DevFlow を追加する](add-to-your-app.md)のポート 9500 を使います。本文は JSON で、ヘッダー `Content-Type: application/json` を付けます。

## 調べる {#look}

| 要求 | 応答 |
|---|---|
| `GET /agent/status` (実行済み) | フレームワーク、バージョン、ポート、エージェントにできること。 |
| `GET /ui/tree` (実行済み) | ウィンドウとそのコントロールをツリーで返します。各ノードには、`id`、`type`、`text`、`isVisible`、`isEnabled`、`bounds` があります。 |
| `GET /ui/elements/{id}` | 1 つのコントロール。 |
| `GET /ui/screenshot` (OpenDevelop で実行済み) | 画像。`?id=<id>` を付けると、その ID のウィンドウまたはコントロールの画像になります。 |
| `GET /ui/query-selector`、`GET /ui/hit-test`、`POST /ui/assert` | CSS 風のセレクターでコントロールを探し、指定した点にあるコントロールを見つけ、条件を確認します。 |
| `GET /network/requests` | アプリケーションが `DevFlowHttp.CreateClient()` を使って行った HTTP 要求。 |

メニューやドロップダウンなどの開いているポップアップは、ツリーでは `PopupRoot` 型の別の最上位ノードです。ウィンドウのスクリーンショットには含まれません。ポップアップは、その `id` を指定して取得してください。

## 操作する {#act}

| 要求 | 本文 |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`、`focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` または `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`、`drag`、`move`、`press`、`drag-move`、`release` | 画面座標でのポインター入力。`drag` は一連の操作を 1 回の要求で行い、`press`、`drag-move`、`release` はそれを分割します。 |
| `POST /ui/actions/keydown`、`keyup` | キーを押したままにする、離す。 |
| `POST /ui/actions/batch` | 1 回の要求で複数のアクション。 |

`elementId` には、名前を持つコントロールの名前 (例: `NameBox`) も指定できます。このドキュメントのために OpenDevelop で実行したもの: `elementId` を指定した `tap` と `fill`、`id` を指定したウィンドウのスクリーンショット。実行していないもの: `clear`、`focus`、`key`、`scroll`、ポインター操作、`batch`、クエリと `assert`、ネットワークの一覧。これらの本文はエージェントの README にあります。

## カスタム アクション {#custom-actions}

| 要求 | 動作 |
|---|---|
| `GET /invoke/actions` | アプリケーションが `[DevFlowAction]` を付けたアクションを、パラメーターとともに一覧表示します。 |
| `POST /invoke/actions/{name}` | アクションを 1 つ呼び出します。本文は `{"args":[...]}` です。応答には `success`、`returnValue`、`returnType` があります。 |

## リース {#lease}

エージェントは、タップやカスタム アクションの呼び出しなど、アプリケーションを変更する要求を、呼び出し元が**リース**を保持するまで拒否します。読み取りの要求には不要です。リースがない場合の応答は、ステータス 409、`"reason":"lease"`、テキスト "Another DevFlow session is driving this app" です。

好きな名前でリースを取得し、変更を行うすべての要求の `X-DevFlow-Lease` ヘッダーに同じ名前を指定します。

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

取得の応答には `"youHold": true` と `"expiresInMs": 10000` が含まれます。要求のない状態が 10 秒続くとリースは解放されるので、長く間を空ける場合は `{"action":"heartbeat","leaseId":"my-script"}` が必要です。返すときは `{"action":"release",...}` を使います。`{"action":"status"}` で、誰が保持しているかがわかります。別の呼び出し元が先の呼び出し元からリースを取れるのは、`"force": true` を指定した場合だけです。

誰もリースを保持していないときの応答のテキストは紛らわしいものです。自分が取得していない場合にも表示されます。自分のアプリケーションでは、`AgentOptions.RequireMutationLease = false` でこのチェックを無効にできます。

リースは、2 つの呼び出し元 (たとえば 2 つのスクリプト) が、同じアプリケーションを同時に操作するのを防ぎます。
