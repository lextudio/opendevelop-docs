# 拡張機能のしくみ

API の大部分は、5 つの考え方で説明できます。

## 1. コントリビューションは登録ではなく宣言する {#1-contributions-are-declared-not-registered}

拡張機能は、`[Contribution]` を付けたクラスと静的プロパティで構成されます。コマンド、ツール ウィンドウ、設定などです。必ず 1 つのクラスが `Extension` から派生し、拡張機能全体を記述します。

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

第 1 引数は拡張機能の ID です。OpenDevelop は更新の判定に使うので、すべてのバージョンで同じにしてください。

ビルドは構成を読み取り、`.addin` マニフェストに書き出します。そのため OpenDevelop は、あなたのコードを読み込まずにメニュー項目を表示できます。この結果、構成はビルド時に評価されるので、実行時にしかわからないものに依存してはいけません。

## 2. 拡張機能は専用のプロセスで動く {#2-an-extension-runs-in-its-own-process}

既定では、OpenDevelop は、コントリビューションのいずれかが初めて使われたときに、拡張機能を別のプロセスで起動します。拡張機能がクラッシュしても、IDE は動き続けます。

`ExtensionConfiguration` の `RequiresInProcessHosting = true` は、プロジェクトの種類やデザイナー ビューなど、IDE のプロセス内でしか動かないものが必要な場合にのみ設定してください。その場合、この保護はなくなります。

API はどちらの場合も同じです。

## 3. すべてが非同期 {#3-everything-is-asynchronous}

IDE への呼び出しはすべて `Task` を返し、最後のパラメーターに `CancellationToken` を受け取ります。コードはバックグラウンド スレッドで実行され、IDE の UI スレッドで実行されることはありません。

- 受け取ったトークンは、そのまま渡してください。
- `.Result` や `.Wait()` でブロックしないでください。

## 4. スナップショットを受け取り、変更はバッチで行う {#4-you-get-snapshots-and-you-change-things-in-batches}

API は IDE の生きたオブジェクトを渡しません。読み取るのは*スナップショット*、つまりある時点のドキュメントやプロジェクトの変化しないコピーです。何かを変更するには、そのスナップショットを参照する*バッチ*を送ります。

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

スナップショットを取得した後にユーザーが何か入力した場合、バッチ全体が失敗し、何も変更されません。`response.Succeeded` を確認し、意味がある場合は新しいスナップショットを取得して再試行してください。

## 5. 制約はデータ {#5-constraints-are-data}

`EnabledWhen` と `VisibleWhen` は、コマンドを使える条件を決めます。これらはあなたのコードではなく、IDE が自分で評価する記述です。そのため、拡張機能を読み込む必要はありません。

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

制約は `&`、`|`、`!` で組み合わせます。テストできる値は `ClientContextKey` に一覧されています。

## API の領域 {#the-areas-of-the-api}

コントリビューション内では、`Extensibility` から次の領域にアクセスできます。

| 領域 | 用途 |
|---|---|
| `Shell()` | プロンプト、ダイアログ、ファイル ピッカー、進行状況、クリップボード、ツール ウィンドウ |
| `Documents()` | ファイルを開く、保存する、閉じる、ドキュメントのイベント |
| `Editor()` | 開いているエディターのテキスト、選択範囲、オプション、編集 |
| `Workspaces()` | [ソリューションとそのプロジェクト](projects.md) |
| `Views()` | [出力] パッドのチャネル |
| `Languages()` | 診断と言語サーバー |
| `Settings()` | 設定の読み書き |
| `Configuration()` | 拡張機能が自分用に保存するデータ |

## 独自のサービス {#your-own-services}

サービスを登録するには、`Extension` クラスの `InitializeServices` をオーバーライドします。コントリビューションは、コンストラクターでサービスを受け取ります。

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## バージョン {#versions}

API には、OpenDevelop のバージョンとは独立した、独自のバージョン (*コントラクト バージョン*) があります。新しいマイナー バージョンは API への追加だけを行います。新しいメジャー バージョンでは、API の一部が削除または変更される可能性があります。拡張機能は、メジャー バージョンが同じで、ビルド時以上のマイナー バージョンを持つすべての OpenDevelop で動作します。それ以外の場合、OpenDevelop は拡張機能を無効にし、理由をユーザーに伝えます。そのため、サポートしたい最も古い OpenDevelop に対してビルドしてください。

この約束は、次のものには適用されません。

- 後述の[試験段階の API](#experimental-api)
- `HostContribution` で名前を指定するクラスなど、IDE 自体のクラス。これらは `RequiresInProcessHosting` を持つ拡張機能向けで、OpenDevelop のバージョンごとに変わる可能性があります。
- テキストとして書く名前: `CommandPlacement.AtPath` のパスや、`Icons.16x16.FindIcon` などの画像リソース。可能な場合は `CommandPlacement.KnownPlacements` と `ImageMoniker.KnownValues` を使ってください。

### 試験段階の API {#experimental-api}

一部の型とメンバーには、互換性の保証がありません。使うとコンパイラがエラーを報告し、[API リファレンス](../../extensibility/reference/README.md)では **Experimental** の印を付けて一覧に載せています。

| エラー | 対象 |
|---|---|
| `ODEXT001` | ビジュアル デザイナーを追加する `OpenDevelop.Extensibility.Designers`。形がまだ変わるため、OpenDevelop 自身のデザイナーだけが使っています。 |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` とその他の少数のメンバー。IDE 自身が実装して呼び出すもので、拡張機能には不要です。 |
| `ODEXT003` | OpenDevelop 独自の API で、VisualStudio.Extensibility に相当するものがないもの。形はまだ確定していません。 |

これらは、マイナー バージョンを含むどのバージョンでも、変更されたり削除されたりする可能性があります。デザイナーを配布したい場合は、[Issue を開いて](https://github.com/lextudio/OpenDevelop/issues)、必要なものを教えてください。
