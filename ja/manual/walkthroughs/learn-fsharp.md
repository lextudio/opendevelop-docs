<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# F# を学ぶ

まず 1 行を試し、次に共用体、2 つのファイル、ブレークポイントを使った小さなプログラムを書きます。

これは IDE のチュートリアル**F# を学ぶ**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. F# Interactive を開く {#interactive}

F# Interactive は、入力したコードをプロジェクトなしですぐに実行します。「ターミナル」パッドで開きます。

IDE のボタン: **F# Interactive**

## 2. いくつかの行を試す {#try}

F# Interactive に次の行を入力し、1 行ごとに Enter キーを押します:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

答えは 3 と 55 です。2 つのセミコロンで入力を終え、\|> は値を次の関数に渡します。その後、このステップを完了にしてください。

## 3. F# のプログラムを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選びます。ウィンドウで「コンソール アプリ」(Console App)を選び、言語を F# に設定し、名前を入力してソリューションを作成します。

## 4. プログラムを書く {#write}

「プロジェクト」パッドから Program.fs を開き、内容を次の行に置き換えます:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape は共用体で、その値は円か長方形のどちらかです。match にはそれぞれのケースの行があります。

## 5. プログラムを実行する {#run}

F5 キーを押します。「ターミナル」パッドに 2 つの図形とその面積、3.1 と 6.0 が表示されます。

## 6. 不足しているものをコンパイラに見つけてもらう {#case}

Circle of radius のある行の下に次の行を追加します:

```fsharp
    | Square of side: float
```

OpenDevelop が match に、Square のケースがないという警告を表示します。\| Circle radius のある行の下に次の行を追加すると、警告が消えます:

```fsharp
    | Square side -> side * side
```

その後、このステップを完了にしてください。

## 7. 2 つのファイルを使う {#files}

プロジェクトを右クリックし、「追加 > 新しい項目」を選んで、Shapes.fs という空のファイルを作成します。for の行より上にあるものをすべてそこに移し、先頭に次の行を書きます:

```fsharp
module Shapes
```

Program.fs の最初の行は次のようになります:

```fsharp
open Shapes
```

F# は「プロジェクト」パッドの順にファイルをコンパイルするため、Shapes.fs は Program.fs より上にある必要があります。順番は、ファイルのコンテキスト メニューの「上へ移動」と「下へ移動」で変更します。その後、このステップを完了にしてください。

## 8. ブレークポイントで停止する {#breakpoint}

\| Circle radius のある行の左の余白をクリックしてブレークポイントを設定し、F5 キーを押します。プログラムが停止したら、radius をポイントするか、「ローカル変数」パッド（表示 > デバッグ > ローカル変数）を確認します。F10 キーで次の行に進み、F5 キーで続行します。

## 9. さらに学ぶ {#more}

マニュアルでは、F# プロジェクトで使える機能と、コードをテストおよび整形する方法を説明しています。

[マニュアルを開く](../../../manual/fsharp.md)

## 関連項目 {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
