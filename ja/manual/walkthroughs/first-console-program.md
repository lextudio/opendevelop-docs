<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# はじめてのコンソール プログラム

数当てゲームを書いて遊び、その中をのぞいてみます。

これは IDE のチュートリアル**はじめてのコンソール プログラム**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. コンソール プログラムを作成する {#create}

「コンソール アプリ」(Console App)を選び、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. ゲームを書く {#write}

「プロジェクト」パッドから Program.cs を開き、内容を次の行に置き換えます:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("1 から 10 までの数: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "小さすぎます" : guess > secret ? "大きすぎます" : "正解!");
}
```

## 3. プログラムを実行する {#run}

F5 キーを押します。プログラムが「ターミナル」パッドで数を尋ねます。そこをクリックし、数を入力して Enter キーを押します。当たるまで続けます。

IDE のボタン: **デバッグの開始**

## 4. ブレークポイントで停止する {#breakpoint}

int.TryParse の行の左の余白をクリックしてブレークポイントを設定し、F5 キーを押します。プログラムはこの行で停止します。secret をポイントすると、当てる前に答えが分かります。F5 キーで続行、F10 キーで次の行に進みます。

## 関連項目 {#read-more}

- [最初のプロジェクト](../first-project.md)
- [デバッグ](../debugging.md)
