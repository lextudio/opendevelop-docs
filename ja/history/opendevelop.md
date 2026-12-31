# OpenDevelop、2026 年から

## 再出発 {#the-restart}

LeXtudio は 2026 年 7 月 3 日に SharpDevelop をフォークしました。同日の Lex Li による最初のコミットで、最初のプロジェクト群を .NET 11 に移し、Windows フォームの除去を始めました。フォークは git の履歴をすべて保持しているため、SharpDevelop チームの仕事は今もその中に見ることができます。

バージョン番号も引き継いでいます。OpenDevelop の最初のリリースは、SharpDevelop 5.1 に続く 5.2 でした。

OpenDevelop が引き継いでいるのは SharpDevelop であり、MonoDevelop ではありません。MonoDevelop の系統は dotdevelop で別に続いています。[別の系統である MonoDevelop](sharpdevelop.md#monodevelop-a-separate-line) を参照してください。

その系統を存続させる難しさは、2026 年の再出発より前から始まっていました。Microsoft は 2020 年 1 月に公開 MonoDevelop リポジトリの開発を終了し、コミュニティが dotdevelop として引き継ぎました。その後 2023 年に Microsoft は Visual Studio for Mac の提供終了を発表し、2024 年にサポートが終了しました ([Microsoft の発表](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/))。これらは別々の出来事ですが、その系統のツールに頼っていた開発者は、先細りの道に直面することになりました。Lex Li は SharpDevelop のコードに戻る前に、dotdevelop に取り組んでいました。その [GTK の近代化][gtk3]は未完のままで、Mono への依存も MSBuild の更新を難しくしていました。デバッガーも制約でした。Microsoft は vsdbg のライセンスを指定の製品に限っていたため、2019 年に Lex Li は Samsung のオープンソース netcoredbg を MonoDevelop に接続しました ([本人の記事](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3)、[ライセンスの説明](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991))。

## UnoDevelop と Project Roma {#unodevelop-and-project-roma}

LeXtudio のそれ以前の 2 つの実験は、WPF の代わりに [Uno Platform](https://platform.uno) を使いました。当時は、macOS と Linux 向けのオープンソースの WPF がなかったためです。

- [Project Roma][roma] は、ILSpy と Uno Platform を土台にした、Windows と macOS 向けのアセンブリ ブラウザー兼逆コンパイラでした。2026 年 8 月 13 日にアーカイブされ、OpenDevelop に置き換えられたものとされています。そのアイコンは、現在 [OpenDecompile](../tools/opendecompile.md) のアイコンです。
- [UnoDevelop][unodevelop] は、SharpDevelop の Uno Platform への移植で、2026 年 7 月に始まりました。MonoDevelop (T4 と NuGet 拡張機能) や XAML Studio の MIT ライセンスのコードも使っていました。2026 年 8 月 30 日にアーカイブされました。

Wiesław Šoltés は 2026 年 7 月 4 日に LibreWPF を発表しました ([発表][librewpf-announce])。これにより SharpDevelop の WPF ユーザー インターフェイスを残せるようになったため、OpenDevelop は SharpDevelop を LibreWPF に移し、数週間は 2 つのプロジェクトが並行して進みました。UnoDevelop の[同期台帳][unosync]には、"Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop" (UI を持たないサービスとコントラクトは、まず OpenDevelop に移し、その後 UnoDevelop にリンクし直す) という規則があります。Microsoft.Testing.Platform で単体テストを検索して実行するサービスは、こうして OpenDevelop に入り、ユーザー インターフェイスを持たない他のサービスも同じ方法で共有されました。UnoDevelop が終了しても、その成果は OpenDevelop に残りました。

## クロスプラットフォーム化 {#becoming-cross-platform}

SharpDevelop は Windows のプログラムでした。WPF が Windows でしか動かないためです。OpenDevelop は、WPF と Windows フォームを macOS と Linux にもたらす [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) と [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) を使って、これらのシステムで動作します。[UI フレームワーク](../ui-framework/README.md)を参照してください。

LibreWPF と LibreWinForms は Wiesław Šoltés のプロジェクトです。LibreWPF は、配置、コントロール、バインディング、XAML など WPF のマネージド部分を保ち、Windows 専用のレンダリングを、WebGPU で描画する [ProGPU][progpu] に置き換えています ([LibreWPF の README][librewpf-arch])。最初のバージョンには、IDE がすぐに遭遇する不具合が多くありました。2026 年 7 月に Lex Li は、macOS でサブメニューが開かない ([#1][lw1])、アイコンが欠ける ([#12][lw12])、ドッキング ウィンドウ ([#26][lw26])、ウィンドウのフォーカス ([#43][lw43]) などを報告しました。LeXtudio はこうした不具合を独自のブランチで修正し、上流にも修正を提供しました。Wiesław Šoltés は、たとえば 2026 年 8 月 12 日に ProGPU の線の拡大縮小の修正 ([#86][pg86]) を、2026 年 10 月 11 日に LibreWPF の macOS での中国語、日本語、韓国語のフォント フォールバック ([#262][lw262]) をマージしました。2026 年 8 月に Lex Li は LeXtudio で [OpenAvalon][openavalon] を始めました。OpenAvalon は、LibreWPF、LibreWinForms、ProGPU のソースを取りまとめ、OpenDevelop が使う、バージョンをそろえた OpenAvalon パッケージ一式を公開します。OpenAvalon のブランチの変更は、上流の LibreWPF の一部ではありません。

その他の部分は、今日の .NET の世界で使われているツールに置き換えました。

- C# と Visual Basic を理解するために、NRefactory の代わりに Roslyn
- 古いテスト ランナーの代わりに Microsoft.Testing.Platform
- 古いデバッガーの代わりに、Debug Adapter Protocol を介した SharpDbg
- それぞれのプロセスで動くデザイナー。1 つに不具合があっても IDE は止まりません。

MonoDevelop も、Microsoft が Roslyn をオープンソースにした後、NRefactory から Roslyn に移行していました (Lex Li 著 *.NET 传奇*、Lulu.com、ISBN 978-1-387-06142-6、第 16 章、中国語)。

[SharpDbg][sharpdbg] は、Matt Parker による、Windows、macOS、Linux 向けのオープンソースの .NET デバッガーで、すべて C# で書かれています。2025 年 12 月に、Matt Parker 自身の IDE である SharpIDE 向けに始まり、`DebuggerDisplay` と `DebuggerTypeProxy` を使って変数を表示します。OpenDevelop は、独自の変更を加えた LeXtudio の[フォーク](https://github.com/lextudio/sharpdbg)を使っています。LeXtudio の最初の変更は、デバッグするプログラムを起動するもので、2026 年 1 月 25 日に SharpDbg にマージされました ([#6][sd6])。それ以降のいくつかは、Matt Parker がメイン ブランチに自分で実装しました ([例][sd65])。

SharpIDE と元の SharpDbg は、引き続き別々のプロジェクトです。LeXtudio の SharpDbg フォークは、モバイル デバッグやマネージドとネイティブの混合デバッグなど、OpenDevelop 向けの機能を追加しました。それぞれのメンテナーは自分で優先順位を決めており、[上流のリポジトリ](https://github.com/MattParkerDev/sharpdbg)と[フォーク](https://github.com/lextudio/sharpdbg)は別々の履歴を持ちます。

逆コンパイラは、SharpDevelop チームの一部として始まった ILSpy チームによる ILSpy のエンジンです。

一部の部品は、かつて SharpDevelop から始まったプロジェクトである MonoDevelop から来ています。README は、OpenDevelop の土台となるプロジェクトとして MonoDevelop と Visual Studio for Mac を挙げ ([README][readme])、[サード パーティの通知][notices]では各パッケージとそのライセンスを記載しています。Xamarin が Visual Studio for Mac にも持ち込んでいた Visual Studio のエディター API (*.NET 传奇*、第 1 巻、第 16 章) は、Microsoft の MIT ライセンスのソースからビルドしています。まだ欠けているものは[技術ノート][editor-gap]に一覧しています。ドッキング ウィンドウには、Adolfo Marinucci が作成した [AvalonDock][avalondock] を、別に保守しているフォークで使っています。

## より広いオープンなプラットフォーム {#a-broader-open-platform}

WPF のワークベンチを保つことは始まりにすぎませんでした。OpenAvalon は現在、`OpenAvalon.Sdk` とそれに対応するプレビュー パッケージを公開し、選択して使う XAML ソース ジェネレーターを追加しています。例には、macOS ARM64 の Native AOT アプリケーションもあります。プロジェクトは、結果と、その AOT サブセットに含まれない機能の両方を記録しています ([OpenAvalon の README][openavalon])。

OpenDevelop は、T4 コンポーネントなどの MonoDevelop の成果を再利用し、Microsoft のオープンなプロジェクトである Roslyn、Visual Studio のエディター API、[CPS シムを備えた .NET プロジェクト システム](https://github.com/lextudio/cps-shims)の上に構築しています。デバッガーは Debug Adapter Protocol で接続します。任意で使える [HTML 言語サーバー](../manual/html-intellisense.md)は VS Code ファミリーのもので、別にインストールします。これらは、それぞれの作者、バージョン、ライセンスを持つ別々のプロジェクトであり、Visual Studio 全体がオープンソースだと主張するものではありません。SharpDevelop のワークベンチと合わせることで、古い IDE だけを移植するよりもはるかに広い土台が得られました ([サード パーティの通知][notices]、[エディター API の作業][editor-gap])。

活動はデスクトップを超えて広がっています。2026 年 12 月時点の記載では、OpenDevelop には [Chromium ブラウザー向けプレビュー](../features/mobile-and-web.md)があり、iPad と Android タブレット向けの IDE のビルドを開発中です。これは、デスクトップの IDE を使って iOS や Android *向け*のアプリをビルドしてデバッグすること ([モバイル開発](../features/mobile.md)) とは別のものです。開発では、C# と XAML のホット リロード、[マネージドとネイティブの混合デバッグ](../manual/debugging.md#native-code)も実現しました。後者は Windows x64 向けに記載されており、そのモードではホット リロードが無効になります。ホット リロードはターゲットと構成に依存し、ブラウザー版プレビューは対応していません。タブレット版とブラウザー版には、リンク先のページに記載のとおり、独自のリリースとテストの制限があります。

Lex Li は OpenAvalon の発展も率いており、LibreWPF のフォークを保守しながら、OpenDevelop と合わせてリリースを調整しています。そのため、IDE とその UI の土台を一緒に変更できます。Lex Li にとって、これはオープン性についての選択です。開発者は、自分のツールが依存する層を調べ、適応させ、保守できるべきだという考えです。その見方では、これにより OpenDevelop のエコシステムには、Avalonia の商用エコシステムに頼るよりも多くの自由と柔軟性が生まれます。Avalonia 自体は MIT ライセンスですが、そのエコシステムには商用ツールも含まれ、個々の製品には独自のライセンスがあります。OpenDevelop の答えは、オープンな IDE、デバッガー、UI の土台をまとめ、継続的な保守の責任を引き受けることです。

この組み合わせは、.NET エコシステムに長く存在した空白を埋めます。OpenDevelop の前にもオープンソースのコンポーネントはありました。Samsung の [netcoredbg](https://github.com/Samsung/netcoredbg) は .NET デバッガーを提供し、MonoDevelop や dotdevelop などのプロジェクトは IDE の系統を引き継いできました。しかし、調べられるデバッガーと UI の土台を備えた、完全で現代的なクロスプラットフォームの .NET IDE を構築して保守することは難しいままで、前述のとおり Microsoft のデバッガーは指定の製品専用です。SharpDbg と OpenDevelop は、そうした先行の成果の上に立ち、協力して空白を埋めます。一方は独立して進化できるデバッガーを提供し、もう一方はそれを、エディター、プロジェクト システム、デザイナーと並ぶ IDE に取り込みます。

netcoredbg の開発ペースも懸念となりました。Lex Li の評価では開発が鈍化していました。2026 年後半に既定ブランチの履歴を確認したところ、netcoredbg の最新のコミットは 6 月 19 日付、SharpDbg のものは 12 月 15 日付でした ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/)、[SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/))。この日付はその時点の公開コミットを示すもので、差の理由や、どちらかのプロジェクトが終了したという宣言を意味するものではありません。LeXtudio の SharpDbg フォークは、OpenDevelop を支えるために別に継続しています。

このオープン性は、実際の必要に応えるものです。IDE に依存するチームには、それを実行する手段だけでは足りません。プラットフォームが変化したり、欠陥が仕事を妨げたりしたときに、問題を理解してツールを使い続ける道が必要です。OpenDevelop とそのオープンな土台があれば、開発者はコードを調べ、修正を提案し、該当するライセンスのもとで独自の変更を保守できます。それでも人手とテストは必要で、上流のメンテナーがすべての貢献を受け入れる義務はありません。しかし、行動できることはツールの価値の一部であり、おまけの機能ではありません。

Visual Studio、Rider、C# Dev Kit には、それぞれの製品条件があります。C# Dev Kit は、オープンソースの VS Code のソースや Microsoft の C# 拡張機能とは別のものです ([C# Dev Kit の FAQ](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq))。OpenDevelop が存在するのは、オープンなデバッガーと UI の土台に支えられ、オープンに保守できる .NET IDE が、デスクトップ、モバイル、ブラウザーの開発を通じて今も必要とされているからです。

## リリース {#releases}

| バージョン | 日付 | 主な変更 |
|---|---|---|
| 5.2 | 2026 年 8 月 13 日 | macOS と Linux、Roslyn、新しいテスト プラットフォーム、ILSpy の統合 |
| 5.3 | 2026 年 8 月 21 日 | HTML、CSS、JavaScript、TypeScript、専用プロセスで動くデザイナー、Visual Studio のエディター API |
| 5.4 | 2026 年 8 月 28 日 | アドイン用の SDK、MewUI と GTK 4 向けのデザイナー |
| 5.5 | 2026 年 9 月 2 日 | 実験的な Windows ビルド |
| 5.6 | 2026 年 10 月 17 日 | デザイナーの改良、WPF 向けのより優れた XAML パーサー |
| 5.7 | 2026 年 10 月 30 日 | 統合ターミナル、x64 と ARM64 向けの Linux パッケージ |
| 5.8 | 2026 年 11 月 12 日 | 起動プロファイル、Android と iOS のアプリのデバッグ、デバイス マネージャー、新しい NuGet ウィンドウ |
| 5.9 | 2026 年 11 月 15 日 | .NET 11 で動作。後の更新で Razor、`.editorconfig`、OpenMono フォントを追加 |
| 6.0 | 2026 年 12 月 | 新しい[拡張 API](../extensibility/README.md)。SharpDevelop から引き継いだアドイン API は非推奨 |

各リリースの説明は[リリース ページ](https://github.com/lextudio/OpenDevelop/releases)にあります。

6.0 では OpenDevelop の ILSpy の使い方が変わりました。アセンブリは **[プロジェクト]** パッドに読み取り専用のプロジェクトとして開き、逆コンパイルしたコードにブレークポイントを設定できます (リリース候補の[リリース ノート][rc10])。このノートには制限も一覧されています。.NET 11 ランタイムが必要で、.NET 10 のプロジェクトにはオプションで .NET 10 SDK を選ぶ必要があります。Linux では "there can be many issues" (多くの問題がある可能性があります)。逆コンパイルした .NET Standard アセンブリから保存したプロジェクトは、ビルドする前に手作業の変更が必要な場合があります。**[プロジェクト]** パッドは、アセンブリの名前空間、型、メンバーを一覧表示します ([ソースのないアセンブリを読む](../manual/assemblies.md))。README には、OpenDevelop は "is not yet a complete replacement for Visual Studio or Rider" (まだ Visual Studio や Rider の完全な代替ではない) と書かれています ([README][readme])。

## 人とツール {#people-and-tools}

Lex Li は LeXtudio で OpenDevelop を始めましたが、その土台の大部分は他の人々の仕事です。SharpDevelop チーム、MonoDevelop と Visual Studio for Mac の開発者、ILSpy チーム、LibreWPF、LibreWinForms、ProGPU の Wiesław Šoltés、SharpDbg の Matt Parker、そして Roslyn チームです。各プロジェクトは、独自のライセンスとメンテナーを持ちます。

作業には AI コーディング ツールを使っています。開発は Claude for Open Source プログラムを通じて Anthropic の支援を受けており ([README][readme])、AvalonDock の回転した自動非表示タブがクリックに反応するようにした ProGPU の修正のように、一部のコミットは Claude を共同作成者として記載しています ([コミット][pg-claude])。この行はツールが手助けしたことを示すもので、各行を誰が書いたかを示すものではありません。ツールは、なじみのないコードを読んだり変更を試したりするのを速くします。方向を決め、結果をレビューしてテストするのは人です。

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
