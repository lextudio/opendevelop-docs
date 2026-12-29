<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# Visual Basic を学ぶ

小さなプログラムを書いて動きを観察し、次のプログラムにはウィンドウを付けます。

これは IDE のチュートリアル**Visual Basic を学ぶ**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. コンソール プログラムを作成する {#create}

「コンソール アプリ」(Console App)を選び、言語を VB に設定し、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. 最初の数行を書く {#write}

「プロジェクト」パッドから Program.vb を開き、内容を次の行に置き換えます:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. プログラムを実行する {#run}

F5 キーを押します。プログラムが「ターミナル」パッドで名前を尋ねます。そこをクリックし、名前を入力して Enter キーを押します。

IDE のボタン: **デバッグの開始**

## 4. 繰り返す {#loop}

End Sub の上にループを追加し、もう一度 F5 キーを押します:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

3 を別の数に変えて、結果を見てみましょう。その後、このステップを完了にしてください。

## 5. プログラムの動きを見る {#breakpoint}

ループ内の行の左の余白をクリックしてブレークポイントを設定し、F5 キーを押します。プログラムはそこで停止します。i や name をポイントすると値が表示されます。F5 キーで続行します。

## 6. ウィンドウのあるプログラムを作成する {#window}

Shift+F5 キーでプログラムを停止します。次に、別のソリューションを作成します。「OpenAvalon Windows Forms App」と言語 VB を選びます。Windows、macOS、Linux で動作します。

IDE のボタン: **新しいソリューション**

## 7. ボタンに動作を付ける {#button}

Form1.vb を開き、「ツールボックス」パッドから Button をフォームにドラッグします。ダブルクリックすると、クリック時のメソッドがエディターで開きます。End Sub の上に次の行を書き、F5 キーを押してボタンをクリックします:

```vb
        MessageBox.Show("Hello!")
```

## 8. さらに学ぶ {#more}

マニュアルでは、WPF と Windows フォームでの Visual Basic について詳しく説明しています。

[マニュアルを開く](../../../manual/vb-fsharp-desktop.md)

## 関連項目 {#read-more}

- [最初のプロジェクト](../first-project.md)
