# 単体テスト

**[単体テスト]** パッドは、ソリューション内のテストを見つけて実行し、どれが成功したかを表示します。左側の **[プロジェクト]** パッドの隣にあります。表示されていない場合は、**[表示]** メニューから開きます。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Test your code](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Microsoft.Testing.Platform を使う {#microsoft-testing-platform}

パッドは、テスト プロジェクト自体に組み込まれたテスト ランナーである [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro) を通じてテストを実行します。古い VSTest ランナーはサポートされていません。これはプロジェクト テンプレートに影響します。.NET 10 SDK の **xUnit Test Project**、**MSTest Test Project**、**NUnit Test Project** テンプレートは VSTest プロジェクトを作ります。パッドはソースからテストを一覧表示しますが、実行できず、このセクションへのリンクとともにその旨を表示します。

### 新しいプロジェクト {#a-new-project}

新しい .NET SDK のテンプレートは、xUnit v3 の選択肢や MSTest と NUnit のテスト ランナー オプションなど、適切なランナーを [新しいプロジェクト] ウィンドウのオプションとして提供することがあります。そこで選んでください。.NET 10 のテンプレートには xUnit と NUnit のそのようなオプションがないため、プロジェクト作成後にプロジェクト ファイルを変更します。

### 既存の VSTest プロジェクト {#an-existing-vstest-project}

次のようにプロジェクト ファイルを変更し、3 つの場合すべてで `OutputType` を `Exe` にします。

- **xUnit:** `xunit` の代わりに `xunit.v3` を参照し、`UseMicrosoftTestingPlatformRunner` を `true` にします。`Microsoft.NET.Test.Sdk` と `xunit.runner.visualstudio` の参照を削除します。
- **MSTest:** `EnableMSTestRunner` を `true` にします。
- **NUnit:** `EnableNUnitRunner` を `true` にします。

次にソリューションをビルドします。ビルド後にパッドがプロジェクトを認識します。

OpenDevelop 6.0.0 以前では、ソリューションを閉じて開き直すまで、パッドは変更を認識しません。

## テストを実行する {#run-tests}

![実行に成功した後の [単体テスト] パッド](../../manual/images/unit-tests.png)

パッドは前回のビルドのテストを一覧表示するため、まずソリューションをビルドします。次に **[分析] > [テスト]** メニューを使います。

| 操作 | コマンド |
|---|---|
| ソリューション内のすべてのテストを実行 | **[分析] > [テスト] > [すべてのテストを実行]** |
| 1 つのプロジェクトのテストを実行 | **[分析] > [テスト] > [現在のプロジェクトのテストを実行]** |
| 実行を停止 | **[分析] > [テスト] > [テストを停止]** |

同じコマンドがパッドのツール バーにもあります。一部のテストだけを実行するには、パッドでプロジェクト、クラス、テストを右クリックし、**[テストを実行]** を選びます。

緑の丸は成功したテスト、赤の丸は失敗したテストです。パッド下部の行が数を示します。**[出力]** パッドの **[単体テスト]** カテゴリには、各テストが 1 行ずつの実行テキストがあります。

## テストをデバッグする {#debug-a-test}

パッドでテストを右クリックし、**[デバッガーで実行]** を選びます。デバッガーは、プログラムの場合と同様に設定したブレークポイントで停止し、アサーションが失敗するテストの行でも停止します。[デバッグ](debugging.md)を参照してください。

## テストに移動する {#go-to-a-test}

パッドでテストを右クリックし、**[定義へ移動]** を選ぶと、そのソースが開きます。

## オプション {#options}

**[ツール] > [オプション] > [ツール] > [単体テスト]** にパッドのオプションがあります。
