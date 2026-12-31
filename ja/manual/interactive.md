# C# と F# の対話ウィンドウ

対話ウィンドウは、プロジェクトなしで、入力したコードをその場で実行します。式やファイルの数行を試すのに使います。OpenDevelop には **C# Interactive** と **F# Interactive** があり、どちらも [**ターミナル**](terminal.md) パッドにあります。

どちらも 6.0.0 から OpenDevelop に含まれています。古いバージョンには C# Interactive がなく、F# Interactive は .NET Framework の `fsi.exe` が必要なため、macOS と Linux では動きません。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Try C# at once](walkthroughs/csharp-interactive.md), [Learn F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## 開く {#open}

**[表示] > [C# Interactive]** か **[表示] > [F# Interactive]** を選びます。**[ツール] > [オプション] > [.NET SDK]** で選んだ .NET SDK で実行されます。[.NET SDK](dotnet-sdks.md) を参照してください。開いているソリューションのフォルダーか、開いているフォルダーで動作します。

これはコードを実行するため、フォルダーが制限モードの間は起動しません。[ワークスペースの信頼](workspace-trust.md)を参照してください。

## コードを入力する {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- C# では、式の値を表示するには、最後のセミコロンを省略します。セミコロンのある行は何も表示しません。
- 定義したものは、次の入力でも使えます。
- 入力が完結していない場合は、ドットで始まる次の行に続きます。完結すると実行されます。
- C# Interactive は新しいコンソール プロジェクトの名前空間を認識するため、`List<int>` や `File` に `using` は不要です。
- F# では、入力を `;;` で終えます。

## エディターからコードを送る {#send-code}

C# や F# のファイルでコードを選択して **Alt+Enter** を押すか、エディターの右クリック メニューか **[編集]** メニューで **[C# Interactive に送信]** または **[F# Interactive に送信]** を選びます。Mac では、Alt は Option キーです。

選択範囲がない場合、OpenDevelop はキャレットのある行を送り、キャレットを次の行に移動します。そのため、キーを繰り返し押してファイルを順に実行できます。ウィンドウが開いていなければ開き、キーボードのフォーカスはエディターに残ります。F# では、OpenDevelop が `;;` を追加します。

C# Interactive は、あなたのプロジェクトを認識しません。プロジェクト自体の型やパッケージへの参照はありません。

## C# Interactive のコマンド {#commands}

| コマンドまたはキー | 動作 |
|---|---|
| `#help` | コマンドを一覧表示し、フォルダーと .NET のバージョンを表示します |
| `#reset` | すべてを忘れて、最初からやり直します |
| `#clear` | 画面を消去します |
| `#r "path.dll"` | 参照を追加します |
| `#load "file.csx"` | ウィンドウでファイルを実行します |
| `#exit` | 終了します |
| Tab | 名前を補完します |
| Alt+Up、Alt+Down | 前の入力と後の入力 |
| Ctrl+C | 実行中のコードを停止します |

Ctrl+C の後、2 秒以内にコードが停止しない場合、C# Interactive は再起動し、変数は失われます。無限ループがそうなります。

F# Interactive は SDK の `dotnet fsi` です。`#help;;` でコマンドを一覧表示し、`#quit;;` で終了します。もう一度コードを送ると新しいものが起動します。

ブレークポイントで停止するには、代わりにファイルをデバッグします。[C# ファイルベースのアプリ](projects.md#file-based-apps)を参照してください。

## 試した内容 {#what-i-tried}

Apple シリコン搭載の macOS と .NET SDK 11 で、6.0.0 のテスト版を使いました。両方のウィンドウ、両言語で行ごとの Alt+Enter、C# のエラーと例外、`#help`、無限ループ中の Ctrl+C、`#quit;;` の後の F# Interactive の再起動です。`#r`、`#load`、`#reset`、入力候補、Windows と Linux は試していません。
