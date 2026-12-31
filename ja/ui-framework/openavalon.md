# OpenAvalon

[OpenAvalon](/ja/openavalon/) は、LeXtudio が保守する、WPF と Windows フォームのオープンソース ディストリビューションです。使い慣れたプログラミング モデルを、デスクトップ、モバイル、ブラウザーのターゲットにもたらします。OpenDevelop は OpenAvalon を使っており、他のアプリケーションは OpenDevelop なしで使えます。パッケージはプレビュー リリースで、互換性はアプリケーションとプラットフォームによって異なります。

OpenAvalon は、Wiesław Šoltés による 3 つのオープンソース プロジェクト LibreWPF、LibreWinForms、ProGPU のコードをまとめ、独自の設計作業とパッチを加えています。これらのプロジェクトに感謝しています。新しい成果を取り込み、こちらの変更を還元しています。パッケージは `OpenAvalon.*` という名前で互いに適合するため、あなたのプログラムはそれらだけを参照します。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Run a WPF or Windows Forms program on every system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## テキストの描画方法 {#how-text-is-drawn}

レイアウトとグリフの位置は OpenAvalon 自身のグラフィックス エンジンが決めるため、どのモードでも改行位置は同じです。異なるのはグリフのピクセルだけです。ピクセルは、システムのラスタライザー (そのシステムの他のプログラムの文字と同じ見た目)、または OpenAvalon 独自のもの (ProGPU、すべてのシステムで同じ見た目) から生成されます。

Windows では、これは OpenAvalon 独自のレンダラーが描画するウィンドウ (オプトイン モード) についての話です。通常の WPF ウィンドウは、そこでは WPF 独自のレンダラーを使います。

| システム | モード | 向いている用途 | 制限 | 利用方法 |
|---|---|---|---|---|
| Windows | DirectWrite による **ClearType**: 赤、緑、青を別々にカバー | 100 % の一般的な液晶画面で最も鮮明で、WPF プログラムが通常表示するもの | 不透明なウィンドウが必要です。文字を拡大すると、スクリーンショットでも色の付いた縁が見えます | Windows で ClearType がオンなら既定。`UseClearType` = `true` |
| Windows | DirectWrite による **グレースケール**: 1 ピクセルに 1 つのカバレッジ | 色の付いた縁がありません。透明なウィンドウやキャッシュされたレイヤーでも正しく表示されます。WinUI の見た目 | 100 % では ClearType より少し柔らかくなります | Windows で ClearType がオフなら既定。`UseClearType` = `false` |
| macOS | フォント スムージング付きの **Core Text**: 1 ピクセルに 1 つのカバレッジ | ネイティブの Mac プログラムに近く、ステムがやや太め。色の付いた縁はありません。可変フォントに対応 | 他のシステムの同じプログラムとは見た目が異なります | `UseNativeGlyphRasterization` = `true` |
| Linux、64 ビット | ヒンティングなし、ステムをわずかに強化した **FreeType** | 他の Linux プログラムに近い | `libfreetype.so.6` が必要です。可変フォントは OpenAvalon が描画します | `UseNativeGlyphRasterization` = `true` |
| すべて | **OpenAvalon 独自** | すべてのシステムで同じ見た目 | そのシステムの他のプログラムと見た目が異なります | macOS と Linux の既定。Windows では `UseNativeGlyphRasterization` = `false`。iPad、Android、ブラウザーでは今のところ唯一のモードです |

どれを選ぶか:

- 通常のデスクトップ プログラムでは、**Windows では何も設定しないでください**。透明なウィンドウや、プログラムの画像を作る場合は、そこで **グレースケールを選びます**。
- 他のプログラムと同じ見た目にする場合は、macOS と Linux で **システムのラスタライザーを有効にします**。OpenDevelop は両方でそうしています。macOS では、オプションの **[macOS 方式でテキストを描画する]** で無効にできます。
- どこでも同じ見た目が必要な場合は、**OpenAvalon 独自を選びます**。

### モードを設定する {#set-the-text-mode}

プロジェクト ファイルで:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

またはコードで、クラス `System.Windows.Media.ProGPU.ProGpuWpfTextRendering` を使います。

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` も同じ 2 つの方法で設定します。変更は、次にウィンドウが描画されるときに反映されます。

### 別のモードに切り替わる場合 {#when-another-mode-takes-over}

- ClearType が使えない場所では、テキストはグレースケールで描画されます。`UseClearType` は Windows 以外では何も変えず、そこで ClearType を要求するテキストは OpenAvalon 自身が描画します。
- システムのラスタライザーが描画しないグリフは OpenAvalon が描画します。Windows では回転したテキスト、macOS と Linux ではカラー グリフと、6 未満または 48 を超える物理ピクセルのサイズです。
- 要素の `TextOptions.TextRenderingMode` は設定より優先されます。
- 環境変数 `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` は、すべてのシステムでシステムのラスタライザーを無効にします。比較に使います。

Windows では、開発者がフォント Inter の 12 から 24 ピクセルで、モードを DirectWrite と 0 から 255 の尺度で比較しました。平均で、ClearType の差は最大 4、グレースケールは最大 2、OpenAvalon 独自の描画は 13 から 36 です。

この節は OpenAvalon 12.0.0-preview.242 について説明しています。macOS で両方の設定を持つプログラムをビルドしましたが、各システムでモードは比較していません。利用できるフォントと入力方式はプラットフォームによって異なります。OpenDevelop のテキスト設定は[フォント、色、テーマ](/ja/manual/appearance#editor-font)を参照してください。

## 1 つのプログラムで WPF と Windows フォーム {#wpf-and-windows-forms-in-one-program}

プログラムは両方のフレームワークを使うことができ、リポジトリにはそのサンプル (`WpfWinFormsHello`) があります。下位のスタックの一部を共有していますが、まだすべてではありません。

| レイヤー | 状態 |
|---|---|
| テキストと描画 | 共有: 両フレームワークは `OpenAvalon.Rendering` と `OpenAvalon.Text` (フォント、シェーピング、グリフのラスタライズ、リッチ テキスト) を通じて描画します |
| 入力方式とファイル ダイアログ | 共有: 1 つのコードが WPF と Windows フォームの両方を支えます |
| WebView2 | 共有: WPF と Windows フォームのコントロールは、同じ WebView2 コア上にあります |
| macOS のアクセシビリティ | 共有: ネイティブのアクセシビリティ API への 1 つのブリッジが両方を支えます |
| ランタイム アセンブリ | 共有: `System.Private.Windows.Core` と Accessibility は 1 つです |
| クリップボードと、他のプログラムとのドラッグ アンド ドロップ | 12.0.0-preview.225 から共有。Windows では、WPF は独自のクリップボード コードを使います |
| ウィンドウとポップアップ、モニター、メッセージ、色、フォントのダイアログ | まだ共有されていません。各フレームワークが独自に持ちます |
| `WindowsFormsHost` (WPF 内の Windows フォーム) | macOS と Linux (arm64、Wayland と X11) で動作します。Windows では、ホストされたフォームは WPF ウィンドウに表示されますが、その中の入力、フォーカス、サイズ変更は確認していません |

これはリポジトリのサポート マトリックスから読み取ったもので、このページのためにサンプルは実行していません。「リッチ テキストは共有」はテキスト スタックの設計であり、個別には確認していません。

## 大きなプログラムで毎日使われている {#used-every-day-by-a-large-program}

OpenDevelop は大きな WPF プログラムです。ドッキング、コード エディター、デザイナー、ターミナル、デバッガー、多数のツール ウィンドウを備えた IDE です。Windows、macOS、Linux で OpenAvalon 上で動き、独自のテストが実際の IDE を起動して操作します。テストは、継続的インテグレーションでは Windows と Linux で、macOS では開発者自身の Mac で実行されます。そのため、レイアウト、入力、テキスト、ポップアップ、ウィンドウの問題は、まず OpenDevelop で現れ、OpenAvalon で修正されます。これは、フレームワーク独自のサンプルよりも多く使われていることになります。各ターゲットで自分のプログラムをテストする代わりにはなりません。

## OpenAvalon が提供するもの {#what-openavalon-provides}

OpenAvalon は、デスクトップで WPF と Windows フォームのプログラムを実行することに加えて、次のものを提供します。

| 機能 | 得られるもの | 状態 |
|---|---|---|
| XAML ソース ジェネレーター | XAML をコードにコンパイルし、データ型を指定した場所では型指定されたバインディング パスを使えます | Windows、macOS、Linux、iOS、Android で実行済み |
| C#、Visual Basic、F# を同様に扱う | SDK は 3 つすべてに起動コードを提供します。XAML ソース ジェネレーターは、Visual Basic を出力する同じジェネレーターで Visual Basic を、MSBuild ツールで F# をサポートします。F# の経路には C# 式もホット リロードもありません | F#、およびジェネレーターやコンパイル済み XAML (BAML) を使う Visual Basic のサンプルは、macOS、Windows、Linux (x64 と ARM64) でウィンドウを開きます。正しく描画されることは macOS でのみ確認しました |
| NativeAOT | 対応するアプリケーションの経路で、コンパイル済み XAML をネイティブ発行します | Apple シリコン搭載の macOS でプロトタイプ。iOS では、アプリを事前コンパイルしてシミュレーターと 1 台の iPad で実行。他では予定。すべての WPF 機能がトリミングや AOT で動作するわけではありません |
| モバイル | 共有アプリケーションを実行する iOS と Android のヘッド | iOS シミュレーターと Android エミュレーターで実行したため、携帯電話はプレビューです。Android デバイスでのフレーム ペーシングと、署名済みのストア向けビルドは試していません |
| ブラウザー | ブラウザー ヘッド: WebAssembly の WebGPU キャンバス上の同じ WPF ビュー。.NET 11 で、発行には Mono AOT を使います。入力、クリップボード、タッチ、マウス カーソル、入力方式 (TextCore 経由) はページから転送されます | プレビュー。このヘッドには、アクセシビリティ、Web ビュー、印刷、ファイル ダイアログ、Windows フォームはありません。macOS の Chromium と Safari、iPhone の Safari で試しました (Mono AOT と Brotli で最初のフレームまで約 12 秒)。`wasm-tools` ワークロードと、WebGPU と WebAssembly exnref を備えたブラウザー (Chrome 137 以降) が必要です。未確認: Firefox、実際の Android 端末、GPU を持つ Linux デスクトップ。ブラウザーにはシステム フォントがないため、中国語、日本語、韓国語向けのアプリケーションは独自のフォントを配信します |
| Web コンテンツ | システムの Web ビューを使う `WebBrowser` コントロール | macOS、iOS、Android で動作し、Linux では動作しません。`Document` はなく、そのページはウィンドウ内で WPF が描画する他のすべての上に重なります |
| WebView2 | システムの Web ビュー上の、`OpenAvalon.Web.WebView2.*` (Core、WPF、Windows フォーム) としての Microsoft の名前空間の WebView2 API。Microsoft の API のサブセット (コアの 127 型のうち 37) なので、そのサブセットを使うコードだけが変更なしでコンパイルできます。WPF と Windows フォームの `WebBrowser` はこの上で動きます | preview.199 以降: macOS、iOS シミュレーター、Android エミュレーター、Windows (x64 と ARM64)。Cookie、ホスト オブジェクト、アクセス許可、ダウンロード、新しいウィンドウに対応。Windows では、WPF サンプルは 42 件中 40 件に合格し、失敗した 2 件はダウンロードに関するもので、ダウンロードは含まれていますが十分に確認していません。Windows フォーム コントロールは Windows で試していません。Linux とブラウザーのバックエンドはありません |
| クリップボードとドラッグ アンド ドロップ | WPF と Windows フォーム向けの、テキスト、HTML、RTF、画像、ファイル、独自形式を他のプログラムとやり取りします | 12.0.0-preview.225 以降、Windows、macOS、Linux で利用可能。他のプログラムとの間のドラッグは、携帯電話とブラウザーでは動作しません。制限は [OpenAvalon のメモ](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md)にあります。Windows で、WPF と Windows フォームのプログラムを使い、Snipping Tool からの画像の貼り付けと、エクスプローラーからのファイルのドロップを試しました。他の形式、プログラム外へのドラッグ、macOS、Linux は試していません |
| WPF の印刷 | macOS と Linux では CUPS、iOS と Android ではシステムの印刷画面 | これらのシステムで実行済み。Windows フォームの印刷は Windows のみです |
| アクセシビリティ | WPF のオートメーション ピアからネイティブのアクセシビリティ API へのプラットフォーム ブリッジ | Windows、macOS、iOS、Android では部分的で、Linux とブラウザーにはありません。スクリーン リーダーによる検証はまだ行っていません。サポートする支援技術でテストしてください |
| `WindowsFormsHost` | WPF 内への Windows フォームのホスト | macOS と Linux (arm64) で動作します。Windows ではホストされたフォームは表示されますが、入力、フォーカス、サイズ変更は確認していません |

現在のサンプルとテストした構成は、[OpenAvalon のリポジトリ](https://github.com/lextudio/openavalon/tree/main/samples)を参照してください。

## パッケージを入手する {#get-the-packages}

[OpenAvalon パッケージを使う](use-openavalon.md)で、パッケージ ソース、SDK のバージョン、XAML ソース ジェネレーターを説明しています。

## 問題を報告する {#report-a-problem}

[OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) で issue を作成してください。パッケージのバージョン、オペレーティング システムとアーキテクチャ、問題を再現する小さなプログラムを含めてください。
