<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# ソースのないコードの中を見る

ライブラリの仕組みを読み、デバッガーで中にステップインします。

これは IDE のチュートリアル**ソースのないコードの中を見る**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. プログラムを作成する {#create}

コンソール プログラムを作成し、Program.cs (Program.vb) の内容を次の行に置き換えます:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. ライブラリのコードを開く {#open}

Ctrl キーを押しながら Join をクリックします。OpenDevelop がコンパイル済みの .NET ライブラリを C# に戻し、メソッドを開きます。タブに錠のマークが付いているとおり、このコードは読めますが変更できません。ライブラリが大きいため、初回は少し時間がかかります。

その後、このステップを完了にしてください。

## 3. ライブラリの中を見て回る {#browse}

「プロジェクト」パッドには、ライブラリが読み取り専用のプロジェクトとして、名前空間や型とともに表示されます。「定義へ移動」と「参照を検索」は、自分のコードと同じように使えます。メソッドを右クリックして「IL を表示」を選ぶと、コンピューターが実行する内容を確認できます。

その後、このステップを完了にしてください。

## 4. ライブラリへのステップインを許可する {#justmycode}

「ツール > オプション > デバッグ」を開き、「ステップ実行で「マイ コードのみ」機能を使用する」をオフにします。この機能はデバッガーを自分のコードの中にとどめるものなので、後でオンに戻してください。

その後、このステップを完了にしてください。

## 5. ライブラリにステップインする {#step}

Join のある行の左の余白をクリックしてブレークポイントを設定し、F5 キーを押します。プログラムが停止したら、F11 キーでライブラリの中に入り、Shift+F11 キーで外に出ます。ライブラリに初めて入るときは、1 分以上かかることがあります。

## 6. 任意の .NET ファイルを開く {#assembly}

.dll、.exe、または NuGet パッケージを選びます。ソリューションは必要ありません。コンテキスト メニューの「C# プロジェクトとして保存」で、すべてのコードをフォルダーに書き出せます。

IDE のボタン: **アセンブリを開く**

## 関連項目 {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [デバッグ](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
