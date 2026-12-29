<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# C# をすぐに試す

プロジェクトなしで C# を 1 行ずつ実行し、ファイルからコードを送信します。

これは IDE のチュートリアル**C# をすぐに試す**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. C# Interactive を開く {#open}

C# Interactive は「ターミナル」パッドで開き、入力した行をすぐに実行します。

IDE のボタン: **C# Interactive**

## 2. 値を見る {#values}

次の行を入力し、1 行ごとに Enter キーを押します:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

2 行目では 55 が表示されます。末尾にセミコロンがない場合、C# Interactive はその行の値を表示します。

その後、このステップを完了にしてください。

## 3. 関数を書く {#function}

次の行を入力します。完結していない入力は次の行に続きます:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

最後の行では "cba" が表示されます。定義したものは、その後の行でも使えます。

その後、このステップを完了にしてください。

## 4. ファイルからコードを送信する {#send}

C# ファイルを開き、いくつかの行を選択して Alt+Enter キーを押します。C# Interactive がそれを実行します。プロジェクトのほかのファイルやパッケージは認識されません。

その後、このステップを完了にしてください。

## 5. コマンドを知る {#commands}

\#help はコマンドの一覧を表示し、#reset はすべてを消去します。Tab キーで名前を補完し、Alt+↑ キーで以前の入力を呼び出し、Ctrl+C キーで時間のかかりすぎるコードを停止します。

その後、このステップを完了にしてください。

## 関連項目 {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
