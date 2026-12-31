---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: 使い慣れた WPF、広がる可能性'
titleTemplate: false
description: 使い慣れた WPF のプログラミング モデルで、デスクトップ、モバイル、Web にわたる .NET アプリケーションを作成できます。
hero:
  name: OpenAvalon
  text: 使い慣れた WPF。広がる可能性。
  tagline: デスクトップ、モバイル、Web にわたる、使い慣れた 1 つのプログラミング モデル。LeXtudio が保守する、WPF と Windows フォームのオープンソース ディストリビューションです。
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon のマーク
  actions:
    - theme: brand
      text: パッケージを入手
      link: /ja/ui-framework/use-openavalon
    - theme: alt
      text: ソースを見る
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: OpenAvalon を知る
      link: /ja/openavalon/introducing
features:
  - title: 使い慣れた WPF
    details: 使い慣れた .NET アプリケーション モデルで、XAML、コントロール、レイアウト、スタイル、データ バインディングを扱えます。
  - title: 複数のプラットフォームで
    details: 連携して提供されるパッケージで、Windows、macOS、Linux、iOS、Android、WebAssembly を試せます。
  - title: ビルド時の XAML
    details: XAML ソース ジェネレーターはビルド時にコードを生成し、型指定されたバインディング パスを提供します。
  - title: NativeAOT
    details: 対応するアプリケーションの経路を事前コンパイルし、ネイティブ配布を試せます。
  - title: 実際のアプリケーションのために
    details: OpenDevelop は OpenAvalon を使い、WPF ベースの IDE を Windows、macOS、Linux で提供しています。
    link: /ja/openavalon/showcase
    linkText: 事例を見る
  - title: オープンな開発
    details: OpenAvalon は、Microsoft のオープンソースの WPF と Windows フォーム、および LibreWPF、LibreWinForms、ProGPU を基盤としています。LeXtudio が保守し、独自の設計作業とパッチを加えています。
---

## 事例 {#showcase}

**OpenDevelop** は、ビジュアル デザイナー、デバッガー、ターミナルを備えた、C# と .NET のための IDE 一式です。Windows 専用だった SharpDevelop から発展しました。OpenAvalon により、Windows、macOS、Linux で動きます。

[![WPF デザイナーを表示した OpenDevelop](../../manual/images/designer.png)](/ja/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer** は、2014 年の .NET Framework 向け WPF プログラムで、今では Linux と macOS でも動きます。

[![フローチャートのブレークポイントで停止した Rehosted Workflow Designer](/openavalon/showcase/rehosted-workflow-designer.png)](/ja/openavalon/showcase#rehosted-workflow-designer)

*画像: Andrei Oros。*

[これらのアプリケーションの詳細](/ja/openavalon/showcase)

## 試してみる {#start-exploring}

OpenAvalon のパッケージは、nuget.org のプレビュー リリースです。機能とアプリケーションの互換性はプラットフォームによって異なります。[パッケージ ガイド](/ja/ui-framework/use-openavalon)から始め、[紹介](/ja/openavalon/introducing)を読み、[サンプル](https://github.com/lextudio/openavalon/tree/main/samples)を参照し、配布先を選ぶ前に[プラットフォームの詳細](/ja/ui-framework/openavalon)を確認してください。

## 1 つのビュー、多くの場所 {#one-view-many-places}

OpenAvalon は、WPF のアプリケーション モデルを 1 つのデスクトップの枠を超えて広げます。その SDK は、フレームワーク、ネイティブ プラットフォーム ホスト、グラフィックス コンポーネントを、連携したリリースにまとめます。[サンプル アプリケーションを見る](https://github.com/lextudio/openavalon/tree/main/samples)。

![macOS、iOS、Android、Web で動作する OpenAvalon のウェルネス サンプル](/openavalon/poster-preview184.png)

これらは、以前の OpenAvalon プレビュー版の同じウェルネス サンプルのキャプチャです。ブラウザーの画像は WebGPU を使っています。ダッシュボードはデモ用データを使い、医学的な助言を提供するものではありません。クロスプラットフォームの XsgApp サンプルを基にしています。

OpenAvalon は Microsoft と提携しておらず、Microsoft の承認も受けていません。
