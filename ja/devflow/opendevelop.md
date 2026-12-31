# OpenDevelop を自動操作する

OpenDevelop は DevFlow エージェントをホストしています。スクリプトから IDE を起動し、プロジェクトを開いてビルドし、結果を読み取れます。OpenDevelop のドキュメントでは、この仕組みでスクリーンショットを撮り、マニュアルに書かれたすべてのメニュー コマンドとショートカットが存在することを確認しています。スクリプトは[ドキュメント リポジトリ](https://github.com/lextudio/opendevelop-docs)の `tests` フォルダーにあります。

## スクリプト用に IDE を起動する {#start-the-ide-for-a-script}

次の設定でプログラムを起動します。

| 設定 | 理由 |
|---|---|
| 環境変数 `DEVFLOW_AGENT_PORT=<port>` | エージェントのポートです。既定値は 9299 です。 |
| 環境変数 `OD_TEST_MODE=1` | スプラッシュ画面と初回起動時の質問を省略します。 |
| 引数 `-configdir:<folder>` | 設定用の新しいフォルダーです。自分の設定は読み取られず、変更もされません。 |
| 引数 `-addindir:<folder>` | フォルダーからアドインをもう 1 つ読み込みます。省略できます。 |

空いているポートを選び、エージェントが `GET /api/v1/agent/status` に応答するまで待ってから、さらに数秒待ってください。起動中に要求を送ると、IDE がブロックされることがあります。

## IDE のアクション {#actions-of-the-ide}

IDE は 500 を超えるカスタム アクションを提供しています。`GET /api/v1/invoke/actions` で一覧を取得できます。名前は `od.` で始まります。これらのページで使ったものをいくつか紹介します。

| アクション | 動作 |
|---|---|
| `od.new-solution-dialog`、`od.new-solution-dialog.create` | [新しいプロジェクト] ウィンドウを開き、入力して送信します。 |
| `od.open-solution`、`od.open-file` | ソリューションとファイルを開きます。 |
| `od.build-solution` | ビルドして、エラーを返します。 |
| `od.run-project`、`od.run-output` | スタートアップ プロジェクトを実行し、そのコンソール出力を読み取ります。 |
| `od.debug.set-breakpoint`、`od.debug.start`、`od.debug.locals` | デバッグします。 |
| `od.menu.describe-path` | `/SharpDevelop/Workbench/MainMenu/Build` などのアドイン ツリー パスの下にあるメニュー項目を一覧表示します。 |
| `od.unit-test.tree`、`od.unit-test.run` | [単体テスト] パッド。 |
| `od.forms-designer.*`、`od.wpf-designer.*` | ビジュアル デザイナーを操作します。 |

アクションは、`POST /api/v1/invoke/actions/<name>` に本文 `{"args":[...]}` を指定して呼び出します。応答の `success` と `returnValue` を確認してください。何も返らなくても成功とは限りません。

IDE のウィンドウとコントロールのツリーは `GET /api/v1/ui/tree` で取得します。境界はウィンドウの内容を基準とした座標です。メニューなどのポップアップは、`PopupRoot` 型の別のノードです。`GET /api/v1/ui/screenshot?id=<id>` は、ID で指定したウィンドウの画像を撮ります。macOS ではプログラム自身のウィンドウしか写らず、画面がロックされていると空白の画像になります。

## IDE のリース {#the-lease-in-the-ide}

IDE は他のエージェントと同様にリースを要求します。自分が保持していないリースなしで変更の要求を送ると、他の誰も保持していなくても "Another DevFlow session is driving this app" という応答になります。[HTTP API](http-api.md#lease) を参照してください。IDE がこのチェックを無効にするのは、`OD_TEST_MODE=1` を指定して起動した場合だけです。ドキュメントのスクリプトはこの方法を使うため、リースを取得しません。この変数を指定しない場合は、先にリースを取得してください。
