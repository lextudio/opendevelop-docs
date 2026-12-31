# OpenDecompile {#opendecompile}

OpenDecompile は .NET アセンブリを開き、C# として表示します。OpenDevelop の ILSpy アドインを、IDE なしで単独にしたものです。まず、どのような状態かを[スタンドアロン ツール](README.md)で確認してください。Apple シリコン搭載の macOS でのみビルドと動作確認を行っており、まだダウンロードできるものはありません。アイコンは、MIT ライセンスの [Project Roma](https://github.com/lextudio/project-roma) のものです。

## できること {#what-you-can-do}

- アセンブリを開き、**[アセンブリ]** パッドで内容をたどります。
- **[検索]** パッドで検索し、**[分析]** パッドで使われている場所を調べます。
- 逆コンパイルしたコードをエディターで読みます。
- ILSpy の **[ファイル]**、**[表示]**、**[ウィンドウ]** メニューを使います。
- インターフェイスの言語を選びます。IDE と同じようにシステムに従い、同じ言語があります。

ILSpy と同じように動作し、アセンブリは専用のパッドのツリーです。IDE ではプロジェクトになりますが、機能は同じです。[OpenDevelop を ILSpy の代わりに使う](../manual/ilspy.md)で説明しています。

## ないもの {#what-it-does-not-have}

プロジェクト、ビルド、デバッガーはありません。テキスト エディターは、コードを表示するためだけにあります。

## 試していないこと {#not-tried}

- Windows と Linux。
- [そのページ](../manual/ilspy.md#not-tried)が未確認として挙げているすべて。
