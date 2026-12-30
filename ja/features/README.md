---
title: 'OpenDevelop の機能: C# と .NET のための無料の IDE'
description: 無料でオープンソースの IDE である OpenDevelop が、Windows、macOS、Ubuntu 上の C# と .NET の開発者にできること、そして別のアドインとして提供されるものを紹介します。
---

# 機能

OpenDevelop は、C# と .NET のための無料でオープンソースの IDE です。[公式にサポートされる](../manual/installation.md#supported-systems)のは Windows、macOS、Ubuntu です。その他の Linux ディストリビューションはベスト エフォートです。これらのページでは、バージョン 6.0 について説明します。

| 機能 | できること |
|---|---|
| [WPF デザイナー](../../features/wpf-designer.md) | XAML の隣で、WPF ウィンドウを手作業でデザインする |
| [Windows フォーム デザイナー](../../features/windows-forms-designer.md) | コードの隣で、フォームをデザインする |
| [プロパティ エディター](../../features/properties-pad.md) | 値を手で入力せずに、フォント、色、余白を設定する |
| [デバッグ](../../features/debugging.md) | 1 つまたは複数のプログラムの動作を調べる |
| [逆コンパイラ](../../features/decompiler.md) | DLL をプロジェクトとして開き、ソースなしでデバッグする |
| [プロジェクトのない C# ファイル](../../features/csharp-scripts.md) | 1 つのファイルを実行してデバッグする、または数行のコードを試す |
| [Android と iOS のアプリ](../../features/mobile.md) | エミュレーターやシミュレーターでアプリをビルドしてデバッグする |
| [ブラウザー、Android タブレット、iPad](mobile-and-web.md) | Web ページで IDE のプレビューを試す。Android タブレット版と iPad 版は近日公開予定 |
| [SharpDevelop から移行する](sharpdevelop.md) | 変わらない点と変わった点を確認する |

## ほかに含まれるもの {#also-in-the-box}

- **編集:** 入力候補、移動、クイック修正、リファクタリング。C# と Visual Basic では Roslyn を使います。[エディター](../../manual/editor.md)をご覧ください。
- **プロジェクト:** SDK 形式のプロジェクト、`.slnx` ソリューション、[NuGet パッケージ](../../manual/packages.md)。
- **Web:** [ASP.NET Core と Blazor のプロジェクト](../../manual/web-projects.md)。
- **テスト:** [単体テスト](../../manual/unit-testing.md)の検索、実行、デバッグ。
- **ツール:** [Git](../../manual/git.md)、[ターミナル](../../manual/terminal.md)、[逆コンパイラ](../../manual/assemblies.md)。
- **言語:** メニューとウィンドウは[英語とその他の 21 言語](../manual/installation.md#language-of-the-ide)で表示できます。

## 別のアドインとして {#as-separate-add-ins}

プロファイラー、コード カバレッジ、クラス図、HTTP クライアントなどは、[追加のアドイン](../../manual/extra-addins.md)です。標準で含まれる部分ほど安定していません。何が動作するかは、そのページに書かれています。

## できないこと {#what-it-is-not}

OpenDevelop は活発に開発中であり、すべてのプロジェクトで Visual Studio や Rider の代わりになるわけではありません。何を試し、何を試していないかはマニュアルに書かれています。次へ: [OpenDevelop をインストールする](../manual/installation.md)。
