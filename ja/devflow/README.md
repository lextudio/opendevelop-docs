# DevFlow

DevFlow は、プログラムやスクリプトから、実行中のデスクトップ アプリケーションを調べて操作する仕組みです。コントロールのツリーの読み取り、スクリーンショットの撮影、クリック、入力、アプリケーションがこの目的で公開している関数の呼び出しができます。OpenDevelop はこれを使って自身をテストしており、自分のアプリケーションでも同じことができます。

## しくみ {#how-it-works}

DevFlow の**エージェント**を含むアプリケーションは、ローカル マシン上で小さな Web サーバーを起動します。サーバーは HTTP 要求に JSON で応答します。そのため、HTTP 要求を送れるものなら何でも利用できます。シェル スクリプト、テスト、AI コーディング アシスタントなどです。サーバーは `localhost` で待ち受けます。他のコンピューターからのアクセスは想定していません。

構成要素は次のとおりです。

| 要素 | 役割 |
|---|---|
| エージェント | アプリケーションに追加する NuGet パッケージです。Web サーバーをホストし、使っている UI フレームワークを理解します。 |
| HTTP API | エージェントが応答する要求です。[HTTP API](http-api.md) を参照してください。 |
| カスタム アクション | 呼び出し元が名前で実行できるように、自分のコードで印を付けた関数です。 |
| ドライバー | HTTP API 用の .NET クライアント ライブラリです。 |
| コマンド ライン ツール | API をラップした `devflow` コマンドです。UI フレームワークごとに専用のツールがあります。 |
| インスペクターとブローカー | 実行中のアプリケーションをブラウザーで表示する画面と、マシン上のエージェントを見つけるバックグラウンド サービスです。 |

各ページでは、要求ごとに、ドキュメント作成のために実行したかどうかを示しています。コマンド ライン ツール、インスペクター、ブローカーは、まったく試していません。

## エージェント {#the-agents}

UI フレームワークごとに 1 つのエージェント パッケージがあります。ソースは [ui-labs リポジトリ](https://github.com/lextudio/ui-labs)にあります。

| パッケージ | 対象 |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows フォーム |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows フォーム) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform と WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

どれも同じ要求に応答するため、1 つで動くスクリプトは、他でも動きます。

## 次に読むもの {#where-to-go-next}

- [アプリケーションに DevFlow を追加する](add-to-your-app.md): パッケージ、3 行のコード、最初の要求です。
- [HTTP API](http-api.md): すべての要求と、呼び出し元が何かを変更する前に必要なリースです。
- [OpenDevelop を自動操作する](opendevelop.md): スクリプト用に IDE を起動し、提供されているアクションを使います。
