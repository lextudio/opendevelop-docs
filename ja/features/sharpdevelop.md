---
title: '現在の .NET のための SharpDevelop: OpenDevelop で変わったこと'
description: OpenDevelop は、Windows、macOS、Ubuntu 上の現在の .NET で SharpDevelop を引き継いでいます。変わらない点、置き換えられた点、移行前に知っておくことを紹介します。
---

# SharpDevelop から移行する

OpenDevelop は、2026 年 7 月にコードの全履歴とともに作られた SharpDevelop のフォークです。SharpDevelop 自体の開発は終了しています。バージョン番号は引き継がれ、OpenDevelop の最初のリリースは、SharpDevelop 5.1 に続く 5.2 でした。

## 変わらない点 {#what-stayed}

パッドを備えたワークベンチ、AvalonEdit エディター、WPF と Windows フォームのデザイナー、そしてアドインで拡張できるプログラムであること。これまでどおり無料でオープンソースです。

## 変わった点 {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| システム | Windows | Windows、macOS、Ubuntu。[その他の Linux ディストリビューション](../manual/installation.md#supported-systems)はベスト エフォート |
| 作成するプロジェクト | .NET Framework | 現在の .NET 向けの SDK 形式のプロジェクト |
| C# と Visual Basic | NRefactory | Roslyn |
| デバッガー | .NET Framework 用の独自のもの | .NET 用の SharpDbg |
| デザイナー | IDE の内部 | 独立したプロセス。そのため、不具合が起きても IDE は停止しない |
| アドイン API | アドイン ツリー | [OpenDevelop.Extensibility](../../extensibility/README.md)。アドイン ツリーは非推奨 |

## 移行する前に {#before-you-switch}

- 先に、SharpDevelop のプロジェクトを SDK 形式と現在の .NET に移行してください。OpenDevelop は [SDK 形式のプロジェクト](../manual/projects.md#sdk-style)だけをサポートし、.NET Framework のプログラムはデバッグできません。
- SharpDevelop 用のアドインには変更が必要です。[アドイン ツリー API からの移行](../../extensibility/from-addin-tree.md)をご覧ください。

全体の経緯は[歴史](../../history/README.md)で紹介しています。次へ: [OpenDevelop をインストールする](../manual/installation.md)。
