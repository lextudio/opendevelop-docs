---
description: OpenDevelop を Windows、macOS、Ubuntu にダウンロードしてインストールし、必要な .NET ランタイムと SDK を選択します。
---

# OpenDevelop のインストール

何もインストールせずに OpenDevelop を試すには、Chrome または Edge で [Web 版](web.md)を開きます。Web 版はプレビューで、インストールするバージョンほど安定していません。

## 必要なもの {#what-you-need}

- Windows、macOS、Ubuntu のいずれかのコンピューター。[サポートされるシステム](#supported-systems)をご覧ください。[Android タブレット](../features/mobile-and-web.md#on-an-android-tablet)版と [iPad](../features/mobile-and-web.md#on-the-ipad) 版は近日公開予定です。
- [.NET 11 ランタイム](https://dotnet.microsoft.com/download/dotnet/11.0)。OpenDevelop 自体を動かします。
- .NET SDK。プロジェクトをビルドします。SDK のインストーラーには対応するランタイムが含まれているので、.NET 11 SDK があれば両方がそろいます。新しいプロジェクトは、.NET 10 のランタイムもインストールされていれば .NET 10 を、そうでなければインストールされている最新のバージョンをターゲットにします。
- 既にあるプロジェクトの場合: [SDK 形式](projects.md#sdk-style)である必要があります。古い形式のプロジェクト ファイルはサポートされません。

## サポートされるシステム {#supported-systems}

| システム | プロセッサ | サポート |
|---|---|---|
| Windows | x64、ARM64 | 公式 |
| macOS | Apple シリコン | 公式 |
| Ubuntu 26.04 以降 | x64、ARM64 | 公式 |
| その他の Linux ディストリビューション | x64、ARM64 | ベスト エフォート |

**公式**とは、そのシステム向けに OpenDevelop をビルドしてテストし、そこで起きる不具合に対応することを意味します。

**ベスト エフォート**とは、OpenDevelop が動作する可能性はあるものの、テストはしていないことを意味します。ディストリビューションには glibc 2.43 以降が必要です。不具合を報告することはできますが、修正は約束しません。その不具合が Ubuntu でも起きる場合は、報告にそのことを書いてください。

このマニュアルで Linux 上の IDE について書かれていることは、Ubuntu に当てはまります。

## ダウンロードと起動 {#download-and-start}

[リリース ページ](https://github.com/lextudio/OpenDevelop/releases)から使用しているシステム用のファイルをダウンロードし、リリース ノートの既知の問題を読んでください。

**Windows。** `OpenDevelop-win.7z` を展開します。Windows 11 は `.7z` ファイルをそのまま開けます。それより古いバージョンでは 7-Zip が必要です。`OpenDevelop.exe` を実行します。ARM64 のコンピューターでは `OpenDevelopARM64.exe` を実行します。

リリースには Windows 11 用の `OpenDevelop-setup.exe` もあります。これは OpenDevelop をダウンロードし、フォルダーを尋ねて、そこにインストールします。インストールされるのは最新のリリースです。ユーザー プロファイル内のフォルダーであれば、管理者権限は必要ありません。セットアップは .NET をインストールしませんが、ランタイムがない場合は警告します。IDE が起動しない場合は、[Windows での OpenDevelop の起動](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md)をご覧ください。

**macOS。** `OpenDevelop-macos.dmg` を開き、OpenDevelop を [アプリケーション] フォルダーにコピーします。初めて起動すると、インターネットからダウンロードしたプログラムを開くかどうかを macOS が確認します。**開く**を選択してください。6.0.0 以降の OpenDevelop は署名されており、Apple の確認を受けています。

macOS が以前のバージョンを開くことを拒否する場合は、隔離属性を削除してからもう一度起動します。

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu とその他の Linux ディストリビューション。** `OpenDevelop-linux-x64.tar.xz` または `OpenDevelop-linux-arm64.tar.xz` を展開し、中の `OpenDevelop` ファイルを実行します。起動しない場合は、必要なライブラリについて [Linux での OpenDevelop の起動](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md)をご覧ください。

6.0.1 からは、`OpenDevelop` の起動スクリプトは、`~/.dotnet` のように `PATH` にない .NET SDK も見つけます。.NET 11 ランタイムが見つからない場合は、何をインストールすればよいかを表示します。

ファイルやフォルダーを開いたり保存したりするダイアログには、`zenity` または `kdialog` を使用します。どちらもインストールされていない場合、これらのダイアログは表示されません。Ubuntu では、`sudo apt install zenity` でインストールします。

## .NET SDK を選択する {#choose-the-net-sdk}

OpenDevelop は、**ツール > オプション > 全般 > .NET SDK** で選択した SDK を使って、プロジェクトのコンパイル、デバッグ、テストを行います。既定値は、システム全体にインストールされている SDK です。

このページには、OpenDevelop が見つけた SDK が .NET SDK 11 まで表示されます。より新しい SDK や、フォルダーに展開した SDK など、別のものを使うには、**カスタム パスの追加...** を選択します。

### Windows のビルド ツール {#build-tools}

Windows では、同じページに **ビルド ツール** というグループがあります。.NET プロジェクトをどのプログラムでビルドするかを指定します。

- **.NET プロジェクトを .NET CLI でビルドする**。これが既定です。
- **.NET プロジェクトを Visual Studio の MSBuild でビルドする**。復元、ビルド、リビルド、クリーン、発行はこのプログラムで実行され、SDK は上で選んだものを使います。この設定での発行はまだ試していません。

その下で、使用する Visual Studio または Build Tools を選びます。最新のものを使う **自動**、一覧の中の 1 つ、または自分で指定するフォルダーです。[C++ プロジェクト](cpp-projects.md)と、それを参照するプロジェクトは、上の選択に関係なく常にこれを必要とします。選んだものがなくなっている場合はメッセージが表示されます。OpenDevelop が別のものを代わりに使うことはありません。変更はすぐに反映され、再起動は不要です。

MSBuild を使う場合は、次の点に注意してください。

- F# プロジェクトには F# コンパイラが必要で、Visual Studio インストーラーで追加します。ない場合は .NET CLI を使ってください。
- Visual Studio が選択した SDK に対して古すぎる場合、OpenDevelop は同じフォルダーにある古い SDK のうち、その Visual Studio で使えて、プロジェクトに必要な新しさを満たす最新のものを使います。ない場合や、`global.json` で SDK が固定されている場合は、その旨のメッセージが表示されます。このケースはまだ試していません。
- OpenAvalon を使うプロジェクトには、OpenDevelop 6.0.1 に付属する OpenAvalon のバージョン、またはそれ以降が必要です。古いバージョンは MSBuild ではビルドできません。
- 2 つ目の言語のリソースを持つプロジェクトは、`MSB3086` で停止することがあります。[トラブルシューティング](troubleshooting.md#al-exe)を参照してください。

## 更新 {#updates}

**ヘルプ > 更新プログラムの確認**は、新しいリリースを探します。更新するには、新しいバージョンをダウンロードして古いものと置き換えます。設定はプログラムのフォルダーではなく、ユーザー アカウントのフォルダーに保存されます。

::: tip 6.0.0 のリリース候補をお使いの場合
RC9 以降の**更新プログラムの確認**では、最新のバージョンが提示されます。RC8 以前では、最新のバージョンであると表示されます。[リリース ページ](https://github.com/lextudio/OpenDevelop/releases)から最新のバージョンをご自身でダウンロードしてください。
:::

Windows で `OpenDevelop-setup.exe` を使って OpenDevelop をインストールした場合は、もう一度実行すると更新できます。OpenDevelop は Windows の**設定 > アプリ**で削除できます。

## IDE の言語 {#language-of-the-ide}

メニューとウィンドウの言語は、**ツール > オプション > 全般 > UI の言語**で選択します。英語のほかに 21 の言語があります。中国語 (簡体字と繁体字)、チェコ語、オランダ語、フィンランド語、フランス語、ドイツ語、ハンガリー語、イタリア語、日本語、韓国語、ノルウェー語、ポーランド語、ポルトガル語 (ポルトガルとブラジル)、ルーマニア語、ロシア語、スペイン語 (スペインとメキシコ)、スウェーデン語、トルコ語です。

OpenDevelop 6.0.2 からは、メニュー行の右端、**サインイン** または GitHub アカウントの左にある言語ボタンも使えます。各言語がその言語自身の名前で一覧表示され、現在の言語にはチェック マークが付き、選択はすぐに反映されます。このボタンはマウス用です。キーボードではオプション ページを使ってください。

多くのテキストは AI による翻訳で、まだ母語話者が読んでいません。誤りがあれば、[お使いの言語の issue](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) でお知らせください。

次へ: [最初のプロジェクト](first-project.md)
