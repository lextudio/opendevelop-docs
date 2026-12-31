---
title: 'OpenDevelop のツール: IDE を基にしたスタンドアロン アプリ'
description: OpenWharf、OpenDecompile、OpenProbe は、OpenDevelop の拡張機能 1 つを IDE なしで実行する、単一目的のアプリです。このページでは、それぞれが何であり、どのような状態かを説明します。
---

# スタンドアロン ツール {#standalone-tools}

OpenWharf、OpenDecompile、OpenProbe は、それぞれ 1 つの作業のための小さなアプリです。いずれも、IDE にも読み込まれる OpenDevelop のアドインで、独自の名前とアイコンを持ち、必要なウィンドウだけを備えて単独で起動します。IDE は不要で、アプリは IDE と設定を共有しません。

| アプリ | 機能 |
|---|---|
| [OpenWharf](openwharf.md) | コンテナー、イメージ、ボリューム、ネットワークの管理と、Dockerfile と Compose ファイルの編集 |
| [OpenDecompile](opendecompile.md) | ILSpy のように、.NET アセンブリを開いて C# として読みます |
| [OpenProbe](openprobe.md) | .NET プログラムのプロファイル、ヒープ スナップショットとメモリ ダンプの取得、キャプチャの表示 |

## これらのアプリの状態 {#state-of-these-apps}

これらのアプリは新しく、私はローカルで実行しただけです。

- Apple シリコン搭載の macOS でのみビルドと動作確認を行いました。Windows と Linux は試していません。
- まだリリースではビルドされておらず、ダウンロードできるものはありません。状況が変わったら、このページでお知らせします。
- 各アプリは独自の .NET ランタイムを含むため、ビルドは展開した状態で約 180 から 200 MB です。圧縮すると約 50 MB です。

同じ機能は、OpenDevelop 6.0 にアドインとして含まれています。[Dockerfile の強調表示と入力候補](../manual/dockerfile.md)、[OpenDevelop を ILSpy の代わりに使う](../manual/ilspy.md)、[追加のアドイン](../manual/extra-addins.md)のページで説明しています。

## 仕組み {#how-they-are-made}

この種のアプリは、OpenDevelop のウィンドウとアドイン ローダーに、アプリの名前、アイコン、表示する IDE の部分を指定する製品ファイルを組み合わせたものです。機能は拡張機能から来ます。IDE が読み込むものと同じです。設計は [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) にあり、実験的なものです。各アプリのバージョン情報ボックスには、ホストとして OpenDevelop が示されます。
