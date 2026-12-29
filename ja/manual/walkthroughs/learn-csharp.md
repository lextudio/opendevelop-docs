<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# C# を学ぶ

小さなプログラムを書いて実行し、動きを一歩ずつ確かめます。

これは IDE のチュートリアル**C# を学ぶ**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. コンソール プログラムを作成する {#create}

「コンソール アプリ」(Console App)を選び、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. 最初の数行を書く {#write}

「プロジェクト」パッドから Program.cs を開き、内容を次の行に置き換えます:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. プログラムを実行する {#run}

F5 キーを押します。プログラムが「ターミナル」パッドで名前を尋ねます。そこをクリックし、名前を入力して Enter キーを押します。

IDE のボタン: **デバッグの開始**

## 4. 繰り返す {#loop}

末尾にループを追加し、もう一度 F5 キーを押します:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

3 を別の数に変えて、結果を見てみましょう。その後、このステップを完了にしてください。

## 5. プログラムの動きを見る {#breakpoint}

ループ内の行の左の余白をクリックしてブレークポイントを設定し、F5 キーを押します。プログラムはそこで停止します。i や name をポイントすると値が表示されます。F5 キーで続行します。

## 6. さらに学ぶ {#more}

Microsoft の C# ツアーは、言語を順を追って説明します。例はこのプロジェクトで試せます。

[C# ツアーを開く](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## 関連項目 {#read-more}

- [最初のプロジェクト](../first-project.md)
- [デバッグ](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
