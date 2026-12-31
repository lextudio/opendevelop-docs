# WPF や Windows フォームのプログラムを移行する

多くのプログラムでは、[OpenAvalon](openavalon.md) への移行はプロジェクト ファイルの 1 行です。このページでは、2 つの小さなサンプルを使って OpenDevelop で移行します。画像は macOS のものです。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Run a WPF or Windows Forms program on every system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## 始める前に {#before-you-start}

- OpenDevelop 6.0.0 以降を使います。
- 戻れるように、作業をコミットします。
- プロジェクト ファイルは SDK スタイルである必要があります。1 行目に `Sdk` を指定します。先に Windows で[古いプロジェクトを変換](../manual/projects.md#sdk-style)してください。
- プロジェクトは .NET 10 か .NET 11 をターゲットにする必要があります。.NET Framework や古い .NET をターゲットにしている場合は、先に Windows でアップグレードし、引き続き動作することを確認してください。
- [追加の作業が必要なもの](#what-needs-more-work)の項目がないか確認します。

## WPF {#wpf}

サンプルは [TipCalculator](../../ui-framework/samples/TipCalculator) で、テキスト ボックス、スライダー、データ バインディングのあるウィンドウです。

### 1. プロジェクトを開く {#1-open-the-project}

**[ファイル] > [開く] > [プロジェクト/ソリューション]** を選び、`TipCalculator.csproj` を選択します。macOS と Linux では、`MainWindow.xaml` のデザイン ビューに、Microsoft の WPF 用のプロジェクトは表示できないと示されます。

![デザイン ビューに、プロジェクトは Windows でのみ動く Microsoft WPF を使うと表示されている](../../ui-framework/images/wpf-before.png)

**[ビルド] > [ソリューションのビルド]** もそこでは失敗します。**[エラー一覧]** パッドには、Windows をターゲットにするプロジェクトは、このオペレーティング システムではビルドできないと表示されます。Windows では、どちらも動作します。

### 2. SDK を変更する {#2-change-the-sdk}

**[プロジェクト]** パッドでプロジェクトを右クリックし、**[プロジェクト ファイルの編集]** を選びます。1 行目だけを変更します。

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

ファイルを保存します。OpenDevelop はプロジェクトを再読み込みします。

![1 行目が新しくなったプロジェクト ファイルと、その下の前回のビルドのエラー](../../ui-framework/images/wpf-project-file.png)

ターゲット フレームワークは `net10.0-windows` のままで、`UseWPF` も残します。プログラムはそれでもすべてのシステムで動きます。

### 3. ビルドしてウィンドウを見る {#3-build-and-look-at-the-window}

**[ビルド] > [ソリューションのビルド]** を選びます。初回のビルドは OpenAvalon をダウンロードします。`MainWindow.xaml` のデザイン ビューにウィンドウが表示され、下の行に OpenAvalon の名前が表示されます。

![デザイン ビューにチップ計算機のウィンドウが表示されている](../../ui-framework/images/wpf-after.png)

### 4. 実行する {#4-run-it}

**[デバッグ] > [デバッグなしで実行]** を選びます。XAML と C# のファイルは、以前のままです。

## Windows フォーム {#windows-forms}

サンプルは [Notes](../../ui-framework/samples/Notes) で、テキスト ボックス、ボタン、一覧のあるフォームです。手順は同じで、変更する行も同じです。

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` とターゲット フレームワークはそのままです。

ビルド後、デザイン ビューにフォームが表示されます。

![デザイン ビューにメモ プログラムのフォームが表示されている](../../ui-framework/images/winforms-after.png)

## 複数のプロジェクトがあるソリューション {#solutions-with-several-projects}

バージョンは、ソリューションのフォルダーの `global.json` ファイルに 1 回だけ書きます。

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

プロジェクトは、バージョンなしの `Sdk="OpenAvalon.Sdk"` を使います。すでに `global.json` がある場合は、`msbuild-sdks` の部分を追加します。WPF か Windows フォームを使うすべてのプロジェクトを変更します。どちらも使わないプロジェクトはそのままです。

## エディターがまだエラーを表示する場合 {#if-the-editor-still-shows-errors}

ソリューションをビルドします。ビルドがパッケージをダウンロードし、不足しているコードを作成するまで、エディターは新しい SDK の型やその他の名前をエラーとして示すことがあります。

## 追加の作業が必要なもの {#what-needs-more-work}

ビルドできるプログラムが完成品とは限りません。次の部分は Windows に依存するため、1 つずつ確認してください。

| プログラムで使っているもの | 予想されること |
|---|---|
| `DllImport` による Windows の関数、ウィンドウ ハンドル (`HWND`)、COM | macOS と Linux には存在しません。置き換えるか、Windows でのみ呼び出してください。 |
| `D3DImage`、Direct3D、ウィンドウ内のネイティブ コントロール | 移植できません。代替を検討してください。 |
| WPF プログラムの印刷 | macOS と Linux では CUPS を使います。自分のドキュメントでテストしてください。 |
| Windows フォーム プログラムの印刷 | Windows でのみ動作します。12.0.0-preview.225 以降は、印刷プレビューは macOS と Linux でも開きますが、その **[印刷]** ボタンはそこでは失敗します。 |
| `NotifyIcon` (通知領域のアイコン) | プログラムは macOS と Linux で動きますが、アイコンは表示されません。ウィンドウを開いたり閉じたりする唯一の手段にしないでください。 |
| `RenderTargetBitmap` (ウィンドウを画像として保存する場合など) | macOS の小さなプログラムで動作しました。他のシステムでもテストしてください。 |
| スクリーン リーダーやその他のアクセシビリティ ツール | Windows と macOS では部分的で、Linux ではまだありません。 |
| 他社のライブラリ | 多くは変更なしで動作します。特に Windows を直接呼び出す場合は、それぞれテストしてください。 |
| ファイル パス | `Path.Combine` を使ってください。ほとんどの Linux システムでは、ファイル名の大文字と小文字が区別されます。 |

各部分の状態は、[OpenAvalon が提供するもの](openavalon.md#what-openavalon-provides)にあります。

その後、サポートしたいすべてのシステムでプログラムをテストしてください。

Microsoft の版では動作し、ここでは動作しないものがあれば、それを示す小さなプログラムを添えて [issue を作成](README.md#getting-help)してください。

両方のサンプルは、Apple シリコン搭載の macOS で、6.0.0 のテスト版を使い、IDE の自動操作を通じて試しました。.NET 11 ではビルドでき、デザイナーで開き、起動しました。.NET 10 ではビルドして起動しました。これは 12.0.0-preview.220 でのことです。12.0.0-preview.242 ではビルドしただけです。Windows と Linux は試していません。
