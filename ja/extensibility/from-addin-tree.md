# AddIn ツリー API からの移行

バージョン 5.9.8 までの OpenDevelop のアドインは、SharpDevelop から引き継いだ API を使っていました。`AbstractMenuCommand` などのクラスを AddIn ツリーに配置する、手書きの `.addin` ファイルです。OpenDevelop 6.0.0 はこれを `OpenDevelop.Extensibility` に置き換え、非推奨にしました。

非推奨とは、これらのクラスが 6.0.0 にもまだ存在し、使っている箇所でコンパイラが警告 `OD0001` を報告するという意味です。これらを使って新しいアドインを作り始めないでください。また、既存のアドインは移行を計画してください。

その他の古い型の一部はなくなりました。6.0.0 では、OpenDevelop もその組み込みアドインも使っていなかった `ICSharpCode.SharpDevelop` アセンブリの 49 個の public 型を削除しました。使われていなかった NuGet エンジンや、古いクラス モデルの一部などです。これらの型を使うアドインは、6.0.0 ではコンパイルできなくなります。直接の代替はありません。下の表で目的の作業を探してください。

## 何が何に置き換わるか {#what-replaces-what}

| AddIn ツリー API | OpenDevelop.Extensibility |
|---|---|
| 手書きの `.addin` ファイル | `[Contribution]` クラス。ファイルはビルドが作成します |
| `AbstractCommand`、`AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`、`ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` と `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) と `ClientContextKey` |
| `IDoozer` | 直接の対応物はありません。`HostContribution` が、IDE の一部の拡張ポイントをインプロセスでのみカバーします。 |
| IDE とともに起動するコマンド | `CommandConfiguration` の `RunAtStartup` |
| パッド | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`、`IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| オプション パネル | [設定](settings.md)。独自のページには `OptionsPage` |

静的なサービス クラスも非推奨です。`Extensibility` は、どちらのホスティング モデルでも使えます。IDE のプロセスで実行され、`Extensibility` を持たないコードは、非推奨ではない `SD` のサービス オブジェクトを使えます。

| 静的クラス | 拡張機能のパーツ内 | インプロセスで `Extensibility` がない場合 |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Extensibility.Settings()` で読み取る `Setting` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`、`Build`、その他のビルド コマンド | `Workspaces().BuildAsync`、`RebuildAsync`、`CleanAsync` | `SD.BuildService` |
| `Execute`、`ExecuteWithoutDebugger` | `Workspaces().DebugAsync` または `RunAsync` | `SD.Debugger` |

## 2 段階で移行する {#move-in-two-steps}

一度にすべてを書き換える必要はありません。

1. **まずコントリビューションを変更します。** `.addin` ファイルとコマンド クラスを置き換え、`ExtensionConfiguration` で `RequiresInProcessHosting = true` を設定します。拡張機能は引き続き IDE のプロセスで実行されるので、既存のコードは IDE のサービスを使えます。
2. **次に IDE のプロセスから出ます。** IDE のサービス呼び出しを `Extensibility` に置き換え、`RequiresInProcessHosting` を削除します。インプロセスでしか動かないものが必要な場合は、この手順を省略してください。

## 注意点 {#what-to-watch-for}

- **スレッド:** `ExecuteCommandAsync` はバックグラウンド スレッドで実行されます。古いコマンドは UI スレッドで実行されていました。IDE 自身のオブジェクトを扱うインプロセスのコマンドは、`MainThreadCommand` から派生できます。
- **ユーザーのショートカット:** ユーザーが変更したショートカットは、コマンドの完全なクラス名に結び付いています。ショートカットを保つには、その名前を変えないでください。
- **項目の ID:** 他のアドインがあなたの項目の隣に項目を置いている場合は、`ItemId` で古い ID を保ってください。
- **ID:** 古いマニフェストの ID を `ExtensionMetadata` の第 1 引数として保ってください。そうすれば、ユーザーには 2 つ目のアドインではなく更新として届きます。
- **IDE の古いバージョン:** 移植したアドインは、5.9.8 以前では動作しません。そのユーザーのために、古い方式の最後のリリースを公開したままにしてください。
