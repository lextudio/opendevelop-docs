# UI フレームワーク

OpenAvalon は、使い慣れた WPF のプログラミング モデルを、デスクトップ、モバイル、ブラウザーのターゲットにもたらします。OpenDevelop 自体も、WPF ベースの IDE を Windows、macOS、Linux で動かすために OpenAvalon を使っています。OpenAvalon のパッケージはプレビュー リリースです。リリースを計画する前に、各ターゲットでアプリケーションをテストしてください。

各プラットフォームで提供されるものは、[OpenAvalon を知る](/ja/openavalon/)を参照してください。

## ここから始める {#start-here}

1. [はじめての OpenAvalon プログラム](first-program.md): 小さなプログラムを作り、お使いのシステムで実行します。
2. [WPF や Windows フォームのプログラムを移行する](migrating.md): 既存のプロジェクトを順を追って変更します。
3. [OpenAvalon](openavalon.md): XAML のコンパイル、モバイルとブラウザーのホスト、アクセシビリティ、印刷など、提供されるものを説明します。
4. [OpenAvalon パッケージを使う](use-openavalon.md): パッケージ ソースを追加し、XAML ソース ジェネレーターを有効にします。

## 構成要素 {#what-it-is-made-of}

OpenAvalon は、Windows、macOS、Linux で WPF プログラムと Windows フォーム プログラムを実行し、iOS、Android、ブラウザー (WebAssembly) で WPF プログラムを実行します。プログラムは WPF か Windows フォーム、または両方を使えます。下位のグラフィックス エンジンは、Metal、Vulkan、Direct3D 12 で描画し、ブラウザーでは WebGPU を使います。通常、部品を自分で選ぶことはありません。`OpenAvalon.Sdk` が提供します。

OpenAvalon は、OpenDevelop と同じく LeXtudio が保守しています。独自のコードは [MIT ライセンス](https://github.com/lextudio/openavalon/blob/main/LICENSE)です。[サードパーティに関する通知](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md)に、含まれるプロジェクトとそのライセンスを記載しています。

## 由来 {#where-it-comes-from}

OpenAvalon は、Wiesław Šoltés による 3 つのオープンソース プロジェクト LibreWPF、LibreWinForms、ProGPU のコードをまとめています。これらは MIT ライセンスで、感謝しています。LeXtudio は独自の設計作業とパッチを加え、これらのプロジェクトから新しい成果を取り込み、変更を還元し、互いに適合するパッケージを公開しています。

## Microsoft の WPF と Windows フォームとの比較 {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| システム | Windows | Windows、macOS、Linux |
| 状態 | サポートされる製品 | プレビュー |
| .NET SDK の一部 | はい | いいえ、プロジェクト ファイルで `OpenAvalon.Sdk` パッケージを指定します |
| 印刷とアクセシビリティ | はい | ディストリビューションとプラットフォームによります。[OpenAvalon](openavalon.md) を参照してください |

OpenDevelop はどちらでも使えます。新しいプロジェクトでは、まず Windows 向けのプログラムであっても、`OpenAvalon.Sdk` で始めることを検討してください。OpenDevelop との相性が最も良いためです。プロジェクト テンプレートが付属し、デザイン ビューは Windows、macOS、Linux で動作し、後でプログラムを他のシステムで実行できます。始め方は[はじめての OpenAvalon プログラム](first-program.md)を参照してください。

プレビューではなくサポートされる製品が必要な場合は、Microsoft の版を選んでください。それを使うプロジェクトのデザイン ビューは、Windows でのみ利用できます。

## ヘルプを得る {#getting-help}

質問、アイデア、バグ報告は、IDE についても OpenAvalon についても、[OpenDevelop の GitHub issue](https://github.com/lextudio/OpenDevelop/issues) で受け付けています。パッケージのバージョン、オペレーティング システムとアーキテクチャ、問題を再現する小さなプログラムを含めてください。
