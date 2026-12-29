<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# テンプレートでコードを生成する

手で書くのが面倒なコードを、T4 テンプレートに書かせます。

これは IDE のチュートリアル**テンプレートでコードを生成する**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. プログラムを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選びます。ウィンドウで「コンソール アプリ」(Console App)を選び、名前を入力してソリューションを作成します。

## 2. テンプレートを書く {#template}

「プロジェクト」パッドでプロジェクトを右クリックし、「追加 > 新しい項目」を選びます。「Text Template (.tt)」を選び、Planets.tt という名前を付けて、ファイルの内容を次の行に置き換えます:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

\<# と #> の間のテキストは、実行される C# コードです。それ以外はすべて結果に出力されます。

ファイルを保存してから、このステップを完了にしてください。

## 3. テンプレートを実行する {#process}

このコマンドはソリューションのすべてのテンプレートを実行し、Planets.tt の隣に Planets.cs を書き出します。テンプレートを保存したときも同じです。

IDE のボタン: **T4 テンプレートを処理**

## 4. 生成されたコードを使う {#use}

Program.cs の内容を次の行に置き換え、F5 キーを押します。プログラムは Earth と出力します:

```csharp
Console.WriteLine(Planets.Earth);
```

テンプレートに惑星を追加して保存すると、クラスにも追加されます。Planets.cs は決して手で変更しないでください。

## 関連項目 {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
