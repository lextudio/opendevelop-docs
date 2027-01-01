# トラブルシューティング

症状を探して、リンク先をご覧ください。どの項目も、現在の OpenDevelop で実際に起きることを説明しています。

## ビルドが始まらない、またはすぐに失敗する {#the-build-does-not-start-or-it-fails-at-once}

- **ソリューションが制限モードになっている。** OpenDevelop が信頼していないソリューションは、読んだり編集したりできますが、ビルド、実行、デバッグ、テストはできません。**ツール > ワークスペースの信頼**を選択して、フォルダーを信頼してください。[最初のプロジェクト](first-project.md#open-a-project-you-already-have)をご覧ください。
- **プロジェクトに新しい .NET が必要である。** ビルドには、**ツール > オプション > 全般 > .NET SDK** で選択した SDK が使われます。プロジェクトがこの SDK でサポートされない .NET のバージョンをターゲットにしている場合は、別の SDK を選択するか、フォルダーにある SDK を使うために**カスタム パスの追加**を選択します。[OpenDevelop のインストール](installation.md#choose-the-net-sdk)と[ビルド](building.md)をご覧ください。
- **プロジェクト ファイルが古い形式である。** OpenDevelop は SDK 形式のプロジェクトだけをサポートします。[古いプロジェクトの見分け方と変換方法](projects.md#sdk-style)をご覧ください。

## ビルドが MSB3086 と al.exe で停止する {#al-exe}

Windows で [Visual Studio の MSBuild](installation.md#build-tools) を使うと、`Strings.de.resx` のような 2 つ目の言語のリソースを持つプロジェクトは、`MSB3086: Task could not find al.exe` で停止することがあります。`al.exe` は .NET Framework SDK ツールの一部です。OpenDevelop の外で MSBuild を使っても同じです。次のいずれかを行ってください。

- Visual Studio インストーラーで .NET Framework SDK ツールをインストールします。
- プロジェクト ファイルに次の内容を追加します。すると .NET SDK が `al.exe` なしでこれらのファイルを書き出します。

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## 最初のビルドに時間がかかる {#the-first-build-takes-a-long-time}

プロジェクトの最初のビルドでは NuGet パッケージがダウンロードされ、数分かかることがあります。OpenAvalon を使うプロジェクトでは、OpenAvalon もダウンロードされます。2 回目以降のビルドは速くなります。[ビルド](building.md#packages)をご覧ください。

## ビルドでは出ないエラーがエディターに表示される {#the-editor-marks-errors-that-the-build-does-not-have}

最初のビルドの前は、エディターがまだ見つけられない型やその他の名前をエラーとして表示することがあります。ビルドするとパッケージがダウンロードされ、足りないコードが生成されて、これらの表示は消えます。ソリューションをビルドしてください。[最初の OpenAvalon プログラム](../ui-framework/first-program.md)をご覧ください。

## デザイン ビューが空である、または描画できないと表示される {#the-design-view-is-empty-or-says-it-cannot-draw}

- **一度もビルドしていないプログラムには、表示するものがない。** 先にソリューションをビルドしてください。[ビジュアル デザイナー](designers.md)をご覧ください。
- **macOS と Linux では、Microsoft の WPF を使うプログラムを描画できない。** デザイン ビューにその旨が表示されます。プロジェクトを OpenAvalon に変更してください。[WPF または Windows フォームのプログラムの移行](../ui-framework/migrating.md)をご覧ください。
- **プロジェクトが IDE より新しい OpenAvalon を使っている。** この場合、デザイン ビューに OpenDevelop の更新を求めるメッセージが表示されます。プログラムのビルドと実行は引き続き行えます。[更新](installation.md#updates)をご覧ください。
- **Windows フォームに、コントロールではなく枠だけが表示される。** 低速なコンピューターでは、OpenAvalon を使うプロジェクトで、IDE の起動後に最初に開いたフォームがワイヤー フレームのままになることがあります。画像の準備ができると、フォームは自動的に描画されます。コードに影響はありません。

## Linux でメッセージ ボックスが画面に残る {#message-box-stays}

X11 では、ダイアログの上のメッセージ ボックスが、**OK**を選択した後も、次のウィンドウが開くまで表示されたままになることがあります。もう何の機能もなく、失われるものもありません。これは OpenDevelop 6.0.1 の既知の制限です。

## Wayland を使う Linux でウィンドウがちらつく、または黒いままになる {#wayland}

6.0.1 からは、Wayland でのウィンドウの表示方法が新しくなりました。テストは Mesa ドライバーを使う GNOME でのみ行っています。ウィンドウがちらつく、黒いままになる、更新されなくなる場合は、次のように OpenDevelop を起動し、お使いのドライバーとデスクトップ環境を[お知らせください](https://github.com/lextudio/OpenDevelop/issues)。

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Wayland では、ホット リロード バッジの **ライブ ビジュアル ツリー** ボタンを押しても OpenDevelop は前面に出ません。ウィンドウはご自身で切り替えてください。

## GNOME でメニューやキーの動作がおかしい {#gnome}

- デスクトップをクリックしても、開いたメニューは開いたままになります。Esc キーを押して閉じてください。
- Ctrl+Alt+F10 は GNOME 自体が使っています。**[カーソル位置まで強制実行]** には、**[ツール] > [オプション] > [全般] > [キーボード]** で別のキーを選んでください。

## [単体テスト] パッドにテストが表示されない、または実行できない {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

このパッドは、Microsoft.Testing.Platform を通してのみテストを実行します。.NET 10 の xUnit、MSTest、NUnit のテンプレートから作成したプロジェクトは、古い VSTest ランナーを使います。[Microsoft.Testing.Platform を使う](unit-testing.md#microsoft-testing-platform)をご覧ください。

## ブレークポイントで停止しない {#a-breakpoint-is-never-hit}

Debug 構成でビルドしてください。最後のビルドの後にコードを変更した場合は、もう一度ビルドします。[デバッグ](debugging.md#if-a-breakpoint-is-not-hit)をご覧ください。

## ファイルに入力候補や色が表示されない {#no-suggestions-or-no-colors-in-a-file}

ファイルの言語は拡張子で判別されます。まず拡張子を確認してください。制限モードのソリューションでは、基本的な色だけが付きます。[フォント、色、テーマ](appearance.md)と [HTML の IntelliSense](html-intellisense.md) をご覧ください。

<a id="known-problems-in-60-rc2"></a>

## それでも解決しない場合 {#still-stuck}

[GitHub](https://github.com/lextudio/OpenDevelop/issues) で issue を作成してください。**ヘルプ > バージョン情報**で確認できるバージョン、使用しているオペレーティング システム、行った操作を書いてください。質問やアイデアも歓迎します。
