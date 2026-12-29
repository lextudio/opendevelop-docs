<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# はじめての Web ページ

小さな Web サーバーを書き、そのページをブラウザーで開きます。

これは IDE のチュートリアル**はじめての Web ページ**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. Web プロジェクトを作成する {#create}

「ASP.NET Core Empty」を選び、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. ページを書く {#write}

「プロジェクト」パッドから Program.cs を開きます。app.MapGet の行を次の行に置き換えます:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. プログラムを実行する {#run}

F5 キーを押します。Web サーバーが起動し、ページがブラウザーで開きます。

IDE のボタン: **デバッグの開始**

## 4. 2 つ目のアドレスを追加する {#address}

Shift+F5 キーでプログラムを停止し、app.Run の上に次の行を追加します:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

もう一度 F5 キーを押し、ブラウザーのアドレスの末尾に /time を付けます。ページを読み込むたびに新しい時刻が表示されます。その後、このステップを完了にしてください。

## 関連項目 {#read-more}

- [Web projects](../../../manual/web-projects.md)
