<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# コードを読んで改善する

コードの中を移動し、メソッドの名前をまとめて変更し、エディターにコードを変更してもらいます。

これは IDE のチュートリアル**コードを読んで改善する**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. プログラムを作成する {#create}

C# のコンソール プログラムを作成し、Program.cs の内容を次の行に置き換えます:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. 定義へ移動する {#definition}

Ctrl キーを押しながら、Console で始まる行の Sum をクリックします。カーソルがメソッドに移動します。Ctrl+Enter キーでも同じことができます。

その後、このステップを完了にしてください。

## 3. 使われている場所を見つける {#references}

items にカーソルを置いて F12 キーを押します。「検索結果」パッドに、ソリューション内で使われているすべての場所が表示されます。ダブルクリックするとそこに移動します。

その後、このステップを完了にしてください。

## 4. メソッドの名前を変更する {#rename}

Sum にカーソルを置いて Ctrl+R キーを押し、Total と入力します。ソリューションのすべてのファイルで、呼び出し側も変わります。

その後、このステップを完了にしてください。

## 5. 電球を使う {#bulb}

foreach にカーソルを置きます。電球が表示されるのでクリックすると、ループを for ループに変えるなど、エディターが代わりに行える変更を確認できます。Ctrl+Z キーで変更を元に戻します。

その後、このステップを完了にしてください。

## 6. コードを整える {#format}

行の先頭の空白をいくつか削除し、Ctrl+Shift+I キーを押します。エディターが空白を元に戻します。「ツール > オプション > テキスト エディター > 動作」で、保存のたびに自動で行うように設定できます。

その後、このステップを完了にしてください。

## 関連項目 {#read-more}

- [Editing code](../../../manual/editor.md)
