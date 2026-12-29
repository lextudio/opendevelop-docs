<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# プログラムを翻訳する

プログラムのテキストを独立したファイルに置き、翻訳エディターで翻訳します。

これは IDE のチュートリアル**プログラムを翻訳する**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. プログラムを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選びます。ウィンドウで「コンソール アプリ」(Console App)を選び、名前を入力してソリューションを作成します。

## 2. テキストをファイルに入れる {#texts}

プロジェクトを右クリックし、「追加 > 新しい項目」を選んで、Text.resx という空のリソース ファイルを作成します。テキストとして開き、\</root> の上に次の行を追加します:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

その後、このステップを完了にしてください。

## 3. 言語を追加する {#language}

Text.fr.resx という 2 つ目の空のリソース ファイルを作成します。.resx の前の文字は言語を表し、fr はフランス語です。

その後、このステップを完了にしてください。

## 4. 翻訳 {#translate}

Text.fr.resx を開き、「翻訳エディター」タブを選びます。Greeting が「未翻訳」として表示されています。それを選択し、翻訳を書いてファイルを保存します:

```text
Bonjour, {0} !
```

波かっこの部分を書き忘れると、翻訳エディターが問題を報告します。

その後、このステップを完了にしてください。

## 5. 翻訳を使う {#run}

Program.cs (Program.vb) の内容を次の行に置き換え、F5 キーを押します。プログラムがフランス語であいさつします:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

CurrentUICulture のある行がなければ、プログラムはシステムの言語に従います。

## 6. さらに学ぶ {#more}

翻訳プロジェクトでは、多くのファイルのテキストが 1 つの一覧に表示され、用語が統一され、誰がテキストを確認したかが記録されます。

[マニュアルを開く](../../../manual/translation-projects.md)

## 関連項目 {#read-more}

- [Translate .resx files](../../../manual/translator.md)
