<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# 複数のプロジェクトを扱う

コードを独立したライブラリに入れて、プログラムから使います。

これは IDE のチュートリアル**複数のプロジェクトを扱う**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. プログラムを作成する {#create}

「コンソール アプリ」(Console App)を選び、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. クラス ライブラリを追加する {#library}

「プロジェクト」パッドでソリューションを右クリックし、「追加 > 新しいプロジェクト」を選びます。「クラス ライブラリ」(Class Library)を選び、Greetings という名前を付けます。.NET のバージョンは、プログラムのものより新しくしないでください。

その後、このステップを完了にしてください。

## 3. ライブラリにクラスを書く {#class}

Greetings の Class1.cs (Class1.vb) ファイルを開き、内容を次の行に置き換えます:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public を付けると、ほかのプロジェクトから見えるようになります。

その後、このステップを完了にしてください。

## 4. 参照を追加する {#reference}

プログラムのプロジェクトを右クリックし、「参照の追加」を選びます。「プロジェクト」タブで Greetings のチェック ボックスをオンにし、「追加」を選びます。

その後、このステップを完了にしてください。

## 5. ライブラリを使う {#use}

Program.cs (Program.vb) の内容を次の行に置き換えます:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

その後、このステップを完了にしてください。

## 6. プログラムを実行する {#run}

F5 キーを押します。プログラムが Greetings を参照しているため、OpenDevelop は先に Greetings をビルドしてからプログラムを開始します。別のプロジェクトを開始するには、右クリックして「スタートアップ プロジェクトに設定」を選びます。

IDE のボタン: **デバッグの開始**

## 関連項目 {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [プロジェクトとソリューション](../projects.md)
