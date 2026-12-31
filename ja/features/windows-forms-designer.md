---
title: 'Windows、macOS、Linux 向けの Windows フォーム デザイナー'
description: macOS と Linux でも動作する、無料でオープンソースのビジュアル Windows フォーム デザイナーです。コントロールをフォームにドラッグし、コードは Designer.cs ファイルに保持します。
---

# Windows、macOS、Linux 向けの Windows フォーム デザイナー

OpenDevelop には、Windows フォーム用のビジュアル デザイナーがあります。フォームの `.Designer.cs` ファイルを読み書きするため、独自の形式はありません。

![デザイナーで新しいボタンが選択され、そのプロパティが表示されたフォーム](../../manual/images/designer-properties.png)

## できること {#what-you-can-do}

- **[ツールボックス]** パッドからフォームにコントロールをドラッグします。
- **[プロパティ]** パッドで変更します。変更は 1 つずつ `InitializeComponent` のコード行になります。
- イベントの一覧からイベント ハンドラーを追加します。
- フォント、サイズ、スタイルを 1 か所で設定します。
- プロジェクトのリソースから画像を選びます。ビルドしなくてもフォームに表示されます。
- コンテナーやフォームの間で、コントロールを移動、貼り付けます。
- `ToolTip` や `ErrorProvider` がコントロールに表示するテキストを設定します。

手順と、どのシステムで何を試したかは、マニュアルの[ビジュアル デザイナー](../manual/designers.md#windows-forms)にあります。

## macOS と Linux の場合 {#on-macos-and-linux}

Microsoft の Windows フォームは Windows でのみ動作します。macOS と Linux では、デザイナーには OpenAvalon を使うプロジェクトが必要です。OpenAvalon は、そこで Windows フォームを実行するオープンソースのフレームワークです。多くのプログラムでは、プロジェクト ファイルの 1 行を変えるだけです。追加の作業が必要なものも含め、[Windows フォーム プログラムの移行](../ui-framework/migrating.md#windows-forms)を参照してください。

![macOS のデザイン ビューに表示したサンプル プログラムのフォーム](../../ui-framework/images/winforms-after.png)

## 知っておくと便利なこと {#good-to-know}

変更は、Visual Studio が書き出す順序で、関係するステートメントだけに反映されます。既存のフォームで試す前に、作業内容をコミットしてください。

次へ: [OpenDevelop のインストール](../manual/installation.md)。
