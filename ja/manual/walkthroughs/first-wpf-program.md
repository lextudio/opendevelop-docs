<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# はじめての WPF プログラム

ウィンドウをデザインし、ボタンに動作を付けて、デバッグします。

これは IDE のチュートリアル**はじめての WPF プログラム**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. WPF プロジェクトを作成する {#create}

WPF アプリケーションを選び、名前を入力してソリューションを作成します。「OpenAvalon WPF Application」は Windows、macOS、Linux で動作します。

IDE のボタン: **新しいソリューション**

## 2. ウィンドウをデザインする {#design}

MainWindow.xaml を開きます。「ツールボックス」パッドから Button をウィンドウにドラッグし、「プロパティ」パッドで Content を変更します。

## 3. ボタンに動作を付ける {#code}

デザイナーでボタンをダブルクリックします。エディターで Click ハンドラーが開きます。その中に次の行を書きます:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. プログラムを実行する {#run}

F5 キーを押し、開いたウィンドウでボタンをクリックします。

IDE のボタン: **デバッグの開始**

## 5. ブレークポイントで停止する {#breakpoint}

MessageBox.Show の行の左の余白をクリックしてブレークポイントを設定します。F5 キーを押してもう一度ボタンをクリックすると、この行で停止します。F5 キーで続行、F10 キーで次の行に進みます。

## 関連項目 {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
