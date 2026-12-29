<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# 単一ファイルの C#

プロジェクトのないプログラムを作成、実行、デバッグします。

これは IDE のチュートリアル**単一ファイルの C#**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. ファイルを作成する {#create}

「C# File-Based App」を選び、空のフォルダーに hello.cs という名前でファイルを保存します。

IDE のボタン: **新しいファイル**

## 2. プログラムを書く {#write}

ファイルのテキストを次の行に置き換えて保存します:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. 実行する {#run}

エディター内で右クリックして「ファイルベースのアプリの実行」を選ぶか、このボタンを使います。出力は「ターミナル」パッドに表示されます。

IDE のボタン: **ファイルベースのアプリの実行**

## 4. ブレークポイントで停止する {#breakpoint}

Console.WriteLine のある行の左の余白をクリックしてブレークポイントを設定し、このボタンでデバッガーを開始します。プログラムが停止したら、「ローカル変数」パッド（表示 > デバッグ > ローカル変数）で i と name を確認します。F10 キーで次の行に進み、F5 キーで続行します。

IDE のボタン: **ファイルベースのアプリのデバッグ**

## 5. 引数を渡す {#arguments}

「デバッグ > ファイルベースのアプリの起動設定」を選びます。開いたファイルで引数を設定して保存し、プログラムをもう一度実行します:

```json
"commandLineArgs": "Ada"
```

## 6. NuGet パッケージを使う {#package}

次の 2 行を hello.cs の先頭に追加します:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

末尾にこの行を追加して、プログラムをもう一度実行します:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. プロジェクトに変換する {#convert}

プログラムが 1 つのファイルに収まらなくなったら、このボタンで隣のフォルダーにプロジェクトを作成します。元のファイルはそのまま残ります。

IDE のボタン: **ファイルベースのアプリをプロジェクトに変換**

## 関連項目 {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [プロジェクトとソリューション](../projects.md#file-based-apps)
