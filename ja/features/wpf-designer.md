---
title: 'Windows、macOS、Linux 向けの WPF デザイナー'
description: macOS と Linux でも動作する、無料でオープンソースのビジュアル WPF デザイナーです。コントロールをドラッグし、プロパティとイベントを設定して、すっきりした XAML を保てます。
---

# Windows、macOS、Linux 向けの WPF デザイナー

OpenDevelop には、WPF ウィンドウ用のビジュアル デザイナーがあります。画面と XAML が並んで表示され、デザイナーでの変更は XAML ファイルの変更になります。

![隣に [ツールボックス] パッドがある、デザイナー内の WPF ウィンドウ](../../manual/images/designer-tools.png)

## できること {#what-you-can-do}

- **[ツールボックス]** パッドからウィンドウにコントロールをドラッグします。
- XAML を入力すると、[入力に合わせてデザインが追従](../manual/designers.md#live-design)します。
- 画面または**アウトライン**で要素を選び、**[プロパティ]** パッドで変更します。
- イベント ハンドラーを追加すると、デザイナーが XAML に属性を、コードに空のメソッドを書き出します。C#、Visual Basic、F# で使えます。
- XAML ホット リロードで、実行中のプログラムに変更を反映して確認します。

手順はマニュアルの[ビジュアル デザイナー](../manual/designers.md)にあります。

## どのプロジェクトがどこで動くか {#which-projects-work-where}

| プロジェクトが使うもの | Windows | macOS と Linux |
|---|---|---|
| Microsoft WPF | Microsoft WPF 自体が描画します | 描画されません。Microsoft WPF は Windows でのみ動作します |
| [OpenAvalon](../ui-framework/README.md) | はい | はい |

OpenAvalon は、3 つのシステムすべてで WPF プログラムを実行するオープンソースのフレームワークです。多くのプログラムでは、変更するのはプロジェクト ファイルの 1 行目だけで、XAML と C# のファイルはそのままです。[WPF プログラムの移行](../ui-framework/migrating.md)では、サンプルを使ってそれを示し、追加の作業が必要なものを挙げています。

![変更後の macOS のデザイン ビューに表示した同じウィンドウ](../../ui-framework/images/wpf-after.png)

## よくある質問 {#questions}

### デザイナーは無料ですか? {#is-the-designer-free}

はい。OpenDevelop は MIT ライセンスで、商用利用も無料です。

### Mac で WPF ウィンドウをデザインできますか? {#can-i-design-a-wpf-window-on-a-mac}

はい。プロジェクトが OpenAvalon を使っていればできます。[はじめての OpenAvalon プログラム](../ui-framework/first-program.md)では、ゼロから始めます。

次へ: [OpenDevelop のインストール](../manual/installation.md)。
