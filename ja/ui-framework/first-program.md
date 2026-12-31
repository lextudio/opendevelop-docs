# はじめての OpenAvalon プログラム {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

このページでは、小さなウィンドウを作って実行します。手順は Windows、macOS、Linux で同じです。

OpenDevelop 6.0.0 以降と、.NET 10 SDK 以降が必要です。[OpenDevelop のインストール](../manual/installation.md)を参照してください。パッケージは nuget.org から取得するため、他の設定は不要です。フレームワークについては [OpenAvalon](openavalon.md) を参照してください。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](../manual/walkthroughs/first-wpf-program.md), [Show data in a WPF window](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## プロジェクトを作成する {#create-the-project}

1. **[ファイル] > [新規作成] > [ソリューション]** を選びます。
2. 検索ボックスに `openavalon` と入力し、OpenAvalon の C# の **WPF Application** を選択します。
3. プロジェクト名に `HelloWpf` を入力し、場所を選びます。
4. **Framework** オプションを、お使いの .NET のバージョンに設定します。
5. **[作成]** を選びます。

## 代わりに Microsoft の WPF プロジェクトを使う {#switch-to-librewpf}

もう一方の **WPF Application** テンプレートは、Windows でのみ動く Microsoft の WPF 向けのプロジェクトを作ります。1 行の変更でこれを切り替えられます。**[プロジェクト]** パッドでプロジェクトを右クリックし、**[プロジェクト ファイルの編集]** を選んで、1 行目を `<Project Sdk="Microsoft.NET.Sdk">` から次の内容に変更します。

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

スラッシュの後の数字がバージョンです。新しいものは [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) にあります。詳しくは[プログラムを移行する](migrating.md)を参照してください。

## テキストを追加する {#add-some-text}

`MainWindow.xaml` を開き、`Title` 以降の最後の行を次の内容に置き換えます。

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## ビルドして実行する {#build-and-run}

1. **[ビルド] > [ソリューションのビルド]** を選びます。初回のビルドはパッケージをダウンロードするため、数分かかることがあります。
2. `MainWindow.xaml` の **[デザイン]** タブを選びます。テキストのあるウィンドウが表示されます。

   ![デザイン ビューにテキストのあるウィンドウが表示されている](../../ui-framework/images/first-program.png)

3. **[デバッグ] > [デバッグなしで実行]** を選びます。ウィンドウが開きます。

初回のビルドまで、エディターは WPF の型やその他の名前をエラーとして示すことがあります。ビルドがパッケージをダウンロードし、不足しているコードを作成すると、印は消えます。

## 次のステップ {#next-steps}

- [すでにあるプログラムを移行する](migrating.md)。
- [コードの編集](../manual/editor.md)と[デバッグ](../manual/debugging.md)は、他のプロジェクトと同じように使えます。

このテンプレートのプロジェクトは、Apple シリコン搭載の macOS と .NET 11 で、6.0.0 のテスト版を使い、IDE の自動操作を通じて試しました。デザイナーで開き、起動しました。プロジェクトはダイアログではなくコマンド ラインで作成しました。OpenAvalon 12.0.0-preview.242 では、macOS でビルドしただけです。Windows では、新しいプロジェクトを 12.0.0-preview.225 でビルドして起動しました。Linux は試していません。
