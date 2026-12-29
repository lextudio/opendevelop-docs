<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# 簡単なアドインを作る

OpenDevelop の「ツール」メニューに独自のコマンドを追加します。

これは IDE のチュートリアル**簡単なアドインを作る**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. アドイン プロジェクトを作成する {#create}

「OpenDevelop Extension」を選び、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. コマンドを確認する {#look}

「プロジェクト」パッドから HelloCommand.cs を開きます。\[Contribution\] は、このクラスが IDE に何かを追加することをビルドに伝えます。CommandConfiguration にはコマンドの名前とメニューが指定されています。ユーザーがコマンドを選ぶと ExecuteCommandAsync が実行されます。

## 3. メッセージを変更する {#change}

ExecuteCommandAsync 内の "Hello from" を好きなテキストに置き換えます。

## 4. アドインを試す {#run}

F5 キーを押します。アドインを組み込み、独自の設定を持つ 2 つ目の OpenDevelop が起動します。その「ツール」メニューで自分のコマンドを選びます。

IDE のボタン: **デバッグの開始**

## 5. アドインをデバッグする {#breakpoint}

"string document" で始まる行の左の余白をクリックしてブレークポイントを設定し、2 つ目の OpenDevelop でもう一度コマンドを選びます。1 つ目の OpenDevelop に停止した位置が表示されます。

## 6. 次のステップ {#more}

ガイドでは、ツール ウィンドウ、オプション、エディター機能、多言語のテキストを追加する方法と、アドインを公開する方法を説明しています。

[ガイドを開く](../../../extensibility/getting-started.md)
