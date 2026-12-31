# はじめに

このガイドでは、コマンドを 1 つ持つ拡張機能を作成して実行し、次に何を読めばよいかを示します。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Write a simple add-in](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## 始める前に {#before-you-start}

必要なものは次のとおりです。

- OpenDevelop 6.0.0 以降 (API とそのビルド ツールを含みます)
- .NET 11 SDK

OpenDevelop のソース コードは必要ありません。

## プロジェクトを作成する {#create-the-project}

OpenDevelop で **[ファイル] > [新規作成] > [ソリューション]** を選び、**OpenDevelop Extension** テンプレートを選びます。次の 3 つのファイルが作成されます。

| ファイル | 目的 |
|---|---|
| プロジェクト ファイル | `OpenDevelopUseExtensibility` を設定し、ビルドに使うインストール済みの OpenDevelop を見つけます |
| `ExtensionEntryPoint.cs` | 拡張機能の名前、バージョン、発行者を指定します |
| `HelloCommand.cs` | **[ツール]** メニューのコマンドです |

[HelloCommand](../../extensibility/samples/HelloCommand) サンプルのコピーから始めることもできます。サンプルは共通のプロジェクト設定を [Directory.Build.props](../../extensibility/samples/Directory.Build.props) に置いているので、そのファイルもコピーしてください。

## コマンドを調べる {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` は、このクラスが IDE に何かを追加することをビルドに伝えます。
- `CommandConfiguration` は、コマンドの名前と表示場所を指定します。
- `ExecuteCommandAsync` は、ユーザーがコマンドを選んだときに実行されます。
- `Extensibility` は、API のすべての部分への入口です。`Shell()` はその領域の 1 つです。

マニフェストを書く必要はありません。ビルドが `[Contribution]` クラスから `.addin` ファイルを作成します。

## 実行してデバッグする {#run-and-debug-it}

OpenDevelop で **F5** を押します。拡張機能を読み込み、専用の構成を持つ 2 つ目の OpenDevelop が起動するため、通常の設定は影響を受けません。**[ツール] > [Say Hello]** を選んでください。テンプレートのコマンドも似た名前です。

IDE を使わない場合は、プロジェクトをビルドし、出力フォルダーを指定して OpenDevelop を起動します。

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Windows と Linux では、自分の OpenDevelop のパスを使ってください。

## うまく動かない場合 {#if-something-does-not-work}

| 症状 | 原因 |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop が既定の場所にありません。`OPENDEVELOP_APP_PATH` にその実行ファイルを設定してください。 |
| ビルドは OpenDevelop を見つけるが、`OpenDevelop.Extensibility` が見つからない | その OpenDevelop は古すぎます。6.0.0 以降をインストールしてください。 |
| メニューにコマンドがない | クラスに `[Contribution]` 属性がないか、構成に配置先がありません。 |

## 次のステップ {#next}

[拡張機能のしくみ](concepts.md)を読んでから、必要な部分のガイドを読んでください。
