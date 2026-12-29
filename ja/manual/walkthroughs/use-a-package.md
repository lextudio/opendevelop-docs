<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# NuGet パッケージを使う

ほかの人が書いたライブラリを見つけ、プログラムに追加して使います。

これは IDE のチュートリアル**NuGet パッケージを使う**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. プログラムを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選びます。ウィンドウで「コンソール アプリ」(Console App)を選び、名前を入力してソリューションを作成します。

## 2. パッケージを追加する {#add}

「利用可能」タブで Humanizer.Core を検索し、「Humanizer Locale (en)」の行を選択します。右側に ID の Humanizer.Core、パッケージの作者、ライセンスが表示されます。その行の「追加」を選びます。

IDE のボタン: **パッケージの管理**

## 3. 変更点を確認する {#look}

プロジェクトを右クリックし、「プロジェクト ファイルの編集」を選びます。PackageReference のある行に、パッケージの名前とバージョンが書かれています。プロジェクトをビルドする人は全員、同じパッケージを使うことになります。

その後、このステップを完了にしてください。

## 4. パッケージを使う {#use}

Program.cs (Program.vb) の内容を次の行に置き換えます:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

その後、このステップを完了にしてください。

## 5. プログラムを実行する {#run}

F5 キーを押します。プログラムは "3 hours ago" と "5 cases" を出力します。

## 6. 最新の状態に保つ {#update}

「パッケージの管理」の「インストール済み」タブにはプロジェクトのパッケージが一覧表示され、そこで削除もできます。「更新」タブには新しいバージョンが表示されます。

その後、このステップを完了にしてください。

## 関連項目 {#read-more}

- [NuGet packages](../../../manual/packages.md)
