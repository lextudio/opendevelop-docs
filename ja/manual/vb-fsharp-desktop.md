# WPF と Windows フォームでの Visual Basic と F#

WPF や Windows フォームのプログラムは、Visual Basic や F# でも書くことができ、[OpenAvalon](../ui-framework/openavalon.md) を使えば Windows、macOS、Linux で動きます。このページでは、各言語でできることを説明します。F# のその他すべては、[F# プロジェクト](fsharp.md)を参照してください。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](walkthroughs/first-wpf-program.md), [Your first Windows Forms program](walkthroughs/first-windows-forms-program.md), [Learn Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## テンプレート {#templates}

| テンプレート | 短い名前 | 言語 |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#、F#、Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#、F#、Visual Basic |
| Microsoft の WPF 向けの、WPF Application と .NET SDK の WPF ライブラリ | `wpf`、`wpflib`、`wpfcustomcontrollib`、`wpfusercontrollib` | C#、Visual Basic |
| Microsoft の Windows フォーム向けの、Windows Forms App と .NET SDK のライブラリ | `winforms`、`winformslib`、`winformscontrollib` | C#、Visual Basic |

最初の 2 つを見つけるには、**[ファイル] > [新規作成] > [ソリューション]** を選び、検索ボックスに `openavalon` と入力します。.NET SDK 自体には、どちらの F# テンプレートもありません。

.NET SDK のテンプレートから作成した Visual Basic プロジェクトには、プロジェクト ファイルの 1 行目の変更が 1 つ必要です。

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

詳しくは[プログラムを移行する](../ui-framework/migrating.md)を参照してください。

## デザイナー {#the-designer}

| | WPF | Windows フォーム |
|---|---|---|
| Visual Basic | 動作し、イベントも対応 | 動作し、イベントも対応 |
| F# | 動作し、イベントも対応 | 利用できません。フォームはコードで書いてください |

Visual Basic のウィンドウでは、新しいボタンが XAML に追加され、イベントの手順で XAML に `Click="okButton_Click"` が、`MainWindow.xaml.vb` に次のメソッドが書き込まれました。

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Visual Basic のフォームでは、デザイナーはボタン、そのテキストとイベントを `Form1.Designer.vb` に、空のメソッドを `Form1.vb` に書きました。手順は[ビジュアル デザイナー](designers.md#edit-a-window-or-a-form)にあります。

## F# のウィンドウのイベント {#events-in-an-f-window}

F# には部分クラスがありません。ビルドは `MainWindow.xaml` からクラス `MainWindow` 全体を作るため、イベント メソッドは、それを継承するクラスに置きます。

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

プログラムは `MainWindow` ではなく、このクラスで起動します。`x:Name` を持つ要素はウィンドウのフィールドになるため、コードでイベントを接続することもできます: `window.okButton.Click.Add(fun _ -> ...)`。

デザイナーのイベントの手順は、ウィンドウを継承するクラスにメソッドを追加し、XAML に `Click="okButton_Click"` を書きます。**[元に戻す]** 1 回で両方が取り消されます。新しいメソッドはまだ何もしません。

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

テンプレート **OpenAvalon WPF Application** にはこのクラスがあります。`MainWindow.fs` の `MainWindowCode` で、`Program.fs` はこれでプログラムを起動します。以前に作成したプロジェクトには、そのようなクラスがありません。その場合、デザイナーは XAML をそのままにし、追加する行をメッセージで表示します。クラスを書き、それでプログラムを起動して、もう一度イベントを選んでください。

イベントの一覧に[メソッドの名前を入力する](designers.md#event-names)こともできます。デザイナーは、同じ方法でその名前のメソッドを追加します。

メソッドがなくてもプログラムはビルドされますが、起動時に "Method 'MainWindow.okButton_Click' not found" で停止します。OpenAvalon 12.0.0-preview.225 以降は、ビルドが警告します。警告 `LWXSG1004` は、XAML の行、メソッド、必要とするクラスを示します。新しいテンプレートのプロジェクトで確認し、メソッドを追加すると消えました。macOS の 6.0.0 のテスト版では、デザイナーは `MainWindowCode` にもメソッドを追加し、プログラムはビルドされて起動しました。

## OpenAvalon でのビルド {#building-with-librewpf-and-librewinforms}

これらのプロジェクトは、Apple シリコン搭載の macOS、.NET 11、`OpenAvalon.Sdk` 12.0.0-preview.242 でビルドできます。12.0.0-preview.220 では起動もして、12 秒間動作し続けました。

| プロジェクト | 言語 |
|---|---|
| `openavalon.wpf` | Visual Basic、F# |
| `openavalon.winforms` | Visual Basic、F# |
| 1 行目を変更した `wpf` | Visual Basic |
| 1 行目を変更した `winforms` | Visual Basic |

F# のウィンドウのデザイナーとイベントは、6.0.0 のテスト版で IDE の自動操作を通じて試しました。Windows、Linux、および Windows でのみ動く Microsoft の WPF や Microsoft の Windows フォームを使うプロジェクトは試していません。
