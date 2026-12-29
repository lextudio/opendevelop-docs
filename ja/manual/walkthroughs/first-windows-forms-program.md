<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# はじめての Windows Forms プログラム

ウィンドウをデザインし、ボタンに動作を付けて、デバッグします。

これは IDE のチュートリアル**はじめての Windows Forms プログラム**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. Windows Forms プロジェクトを作成する {#create}

Windows Forms アプリケーションを選び、名前を入力してソリューションを作成します。「OpenAvalon Windows Forms App」は Windows、macOS、Linux で動作します。

IDE のボタン: **新しいソリューション**

## 2. ウィンドウをデザインする {#design}

Form1.cs を開きます。「ツールボックス」パッドから Button をフォームにドラッグし、「プロパティ」パッドで Text を変更します。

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

F5 キーを押し、開いたウィンドウでボタンをクリックします。

IDE のボタン: **デバッグの開始**

## 4. ブレークポイントで停止する {#breakpoint}

MessageBox.Show の行の左の余白をクリックしてブレークポイントを設定します。F5 キーを押してもう一度ボタンをクリックすると、この行で停止します。F5 キーで続行、F10 キーで次の行に進みます。

## 関連項目 {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
