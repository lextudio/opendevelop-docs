---
title: OpenAvalon の事例
description: WPF と Windows フォームのオープンソース ディストリビューションである OpenAvalon で作られた、IDE やワークフロー デザイナーなどの実際のアプリケーションです。
---

# OpenAvalon の事例

これらのアプリケーションは OpenAvalon を使っています。どちらも Windows 向けの WPF プログラムとして始まり、どちらもオープンソースなので、実現方法を読めます。

| アプリケーション | 概要 | 以前 | OpenAvalon で |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | C# と .NET のための IDE | Windows 向けの SharpDevelop | Windows、macOS、Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | ワークフローのデザイナー | Windows 向け、.NET Framework 4.5.2 | Linux、macOS、Windows 向け、.NET 10 |

## OpenDevelop {#opendevelop}

[OpenDevelop](/ja/) は、LeXtudio が開発する、SharpDevelop を引き継ぐ IDE です。SharpDevelop は Windows 専用でした。OpenAvalon により、同じ種類の WPF インターフェイスが Windows、macOS、Linux で動きます。ドッキング、コード エディター、デザイナー、デバッガー、ターミナル、多数のツール ウィンドウです。

![WPF デザイナーを表示した OpenDevelop](../../manual/images/designer.png)

これは OpenAvalon の最大のテストでもあります。[独自のテストが実際の IDE を起動して操作します](../ui-framework/openavalon.md#used-every-day-by-a-large-program)。

[機能](../features/README.md) · [ソース コード](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Oros による [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) は、Windows Workflow Foundation のデザイナーを自分のアプリケーションに組み込む方法を示します。2014 年のオリジナルは .NET Framework と Windows が必要です。2026 年 12 月、作者は [CoreWF](https://github.com/UiPath/CoreWF) をワークフロー ランタイムとして、.NET 10 と OpenAvalon に移行しました。

![フローチャートのブレークポイントで停止した Rehosted Workflow Designer](/openavalon/showcase/rehosted-workflow-designer.png)

*画像: プロジェクトのリポジトリより、Andrei Oros、[MIT ライセンス](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt)。*

- **以前より充実:** 新しいバージョンは、ブレークポイント、ステップ実行、コール スタックを使ってワークフローをデバッグできます。オリジナルにはできませんでした。
- **オープンソースが役立つ:** Microsoft 自身のワークフロー デザイナーは移植されませんでした。これは [OpenDevelop のアドイン](https://github.com/lextudio/opendevelop-addins)のデザイナーを基にしています。
- **動作環境:** プロジェクトの説明にある作者の記述によると、Linux、macOS、Windows です。

[ソース コード](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Windows 版からの変更点](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## あなたのアプリケーションを紹介する {#show-your-application}

OpenAvalon を使っていますか、またはプログラムを移行中ですか。このページにアプリケーションを追加するプル リクエストを歓迎します。未完成の作業でもかまいません。

[ドキュメント リポジトリ](https://github.com/lextudio/opendevelop-docs)の[このページ](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md)を編集して、次のことを書いてください。

- アプリケーションの概要とそのリンク
- 以前は何で動いていたか、そして OpenAvalon でどのシステムで試したか
- わかっていれば、まだ動かないもの

掲載してよい画像を `public/openavalon/showcase/` に追加できます。英語で十分です。テキストは中国語に翻訳します。

プル リクエストを作りたくない場合は、同じ情報を添えて [issue を作成](https://github.com/lextudio/openavalon/issues)してください。

自分の WPF プログラムを移すには、[WPF や Windows フォームのプログラムを移行する](../ui-framework/migrating.md)から始めてください。
