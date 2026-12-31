---
title: 'プロジェクトなしで 1 つの C# ファイルを実行してデバッグする'
description: .cs ファイルを 1 つ開いて F5 キーを押すと、ブレークポイントを使いながら実行できます。プロジェクトは不要です。C# と F# の対話ウィンドウもあり、Windows、macOS、Linux で使えます。
---

# プロジェクトのない C# ファイル

小さなツールや簡単な確認には、ソリューションもプロジェクトも不要です。OpenDevelop で `.cs` ファイルを 1 つ開いて F5 キーを押してください。プログラムが起動し、ブレークポイントで停止します。

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

このページは 6.0.0 以降を対象としています。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [C# in a single file](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## ファイルを実行してデバッグする {#run}

ファイルのフォルダーを開き、次にファイルを開きます。

| 操作 | キー |
|---|---|
| ブレークポイントと変数を使ってファイルをデバッグする | F5 |
| **[ターミナル]** パッドで実行する | Ctrl+F5 |

ファイルには最上位レベルのステートメントか静的な `Main` メソッドが必要で、そのフォルダーや上位のフォルダーに C# プロジェクトがないことが条件です。`dotnet run` がファイルを実行する方法で実行されるため、.NET SDK 10 以降が必要です。

### 引数を渡す {#arguments}

**[デバッグ] > [ファイルベースのアプリの起動設定]** を選びます。OpenDevelop は、`hello.cs` なら `hello.run.json` のようなファイルをプログラムの隣に作成して開きます。引数は `commandLineArgs` に書きます。F5 と Ctrl+F5 の両方がこれを使い、`dotnet run` も同様です。

### フォルダーなしの場合 {#no-folder}

フォルダーを開いていないときや、ソリューションを開いているときは、エディターを右クリックして **[ファイルベースのアプリのデバッグ]** または **[ファイルベースのアプリの実行]** を選びます。

## 数行を試す {#interactive}

**[表示] > [C# Interactive]** と **[表示] > [F# Interactive]** は、入力したコードをその場で実行するウィンドウを開きます。ファイルにいたまま、**Alt+Enter** を押すと、キャレットのある行がウィンドウで実行されます。もう一度押すと次の行が実行されます。

```text
> var a = 20;
> a + 1
21
```

コマンドは [C# と F# の対話ウィンドウ](../manual/interactive.md)にあります。

## どれを使うか {#choose}

| やりたいこと | 使うもの |
|---|---|
| 式や数行を試す | C# または F# Interactive |
| 小さなプログラムを書いて、ブレークポイントで停止する | 1 つの `.cs` ファイルと F5 |
| 複数のファイル、テスト、ユーザー インターフェイスを扱う | [プロジェクト](../manual/first-project.md) |

ファイルが大きくなりすぎたら、**[ビルド] > [ファイルベースのアプリをプロジェクトに変換]** を選びます。OpenDevelop はファイルの隣のフォルダーにプロジェクトを書き出し、ファイルは残します。

## 知っておくと便利なこと {#good-to-know}

- C# Interactive は、あなたのプロジェクトやそのパッケージを認識しません。
- F# には対話ウィンドウがありますが、1 つの F# ファイルは F5 では起動しません。
- 上のプログラムを、ブレークポイントと引数を使い、両方の対話ウィンドウとともに、Apple シリコン搭載の macOS で IDE の自動操作を通じて試しました。Windows と Linux は試していません。

詳しくはマニュアルの [C# ファイルベースのアプリ](../manual/projects.md#file-based-apps)を参照してください。次は [OpenDevelop のインストール](../manual/installation.md)です。
