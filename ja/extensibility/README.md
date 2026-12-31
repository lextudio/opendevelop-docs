# 拡張性

[OpenDevelop](https://github.com/lextudio/OpenDevelop) のアドインを書くための API、`OpenDevelop.Extensibility` のドキュメントとサンプルです。

API は全面的に非同期で、拡張機能は既定で専用のプロセスで実行されるため、IDE をクラッシュさせたり固まらせたりすることはありません。設計は Microsoft の VisualStudio.Extensibility モデルに従っていますが、別の API です。違いは [Visual Studio からの移行](from-visual-studio.md)で説明しています。

API は OpenDevelop 6.0.0 から利用できます。このバージョンでは、SharpDevelop から引き継いだ AddIn ツリー API (`AbstractMenuCommand`、`IConditionEvaluator`、`IDoozer` など) も非推奨になりました。そのようなアドインがある場合は、[AddIn ツリー API からの移行](from-addin-tree.md)を読んでください。

## ガイド {#guides}

### チュートリアル {#tutorial}

- [はじめに](getting-started.md): 最初の拡張機能を作成、実行、デバッグします。

### 操作ガイド {#how-to-guides}

- [コマンド](commands.md): メニュー、ツール バー、ショートカット、コンテキストです。
- [ソリューションとそのプロジェクト](projects.md): ソリューションを読み取り、変更し、ビルドして実行します。
- [エディターとドキュメント](editor.md): テキストの読み取りと変更です。
- [ツール ウィンドウとダイアログ](tool-windows.md): 独自のユーザー インターフェイスを表示します。
- [設定](settings.md): OpenDevelop が保存して表示するオプションです。
- [パッケージ化と公開](publishing.md): `.odaddin` パッケージをリリースします。
- [AddIn ツリー API からの移行](from-addin-tree.md): 既存の SharpDevelop や OpenDevelop のアドインを移植します。
- [Visual Studio からの移行](from-visual-studio.md): 名前と違いです。

### 解説 {#explanation}

- [拡張機能のしくみ](concepts.md): コントリビューション、プロセス、スナップショット、制約です。

### リファレンス {#reference}

[API リファレンス](../../extensibility/reference/README.md)には、すべての public 型が一覧されています。言語サーバー、デバッガー ビジュアライザー、エディターの余白、CodeLens、カスタム エディター、プロジェクト クエリなど、まだガイドのない領域も含まれます。

## サンプル {#samples}

| サンプル | 内容 |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | [ツール] メニューのコマンド、プロンプト、設定 |
| [InsertGuid](../../extensibility/samples/InsertGuid) | アクティブなドキュメントの編集、ショートカット、有効化の制約 |
| [WordCount](../../extensibility/samples/WordCount) | データ コンテキストとボタンを持つツール ウィンドウ |

インストール済みの OpenDevelop に対して、.NET 11 SDK でビルドします。

```bash
dotnet build extensibility/samples/Samples.slnx
```

OpenDevelop が既定の場所にない場合は、先に `OPENDEVELOP_APP_PATH` にその実行ファイルを設定してください。
