# アドイン

アドインは、デザイナーや言語などの機能を OpenDevelop に追加します。OpenDevelop には多くのアドインが付属しています。**アドイン マネージャー**でさらにインストールでき、更新や削除もできます。

**[ツール] > [アドイン マネージャー]** で開きます。

![アドイン マネージャー](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## 一覧 {#the-lists}

マネージャーには 3 つの一覧があります。

- **インストール済み**には、自分でインストールしたアドインが表示されます。OpenDevelop に付属するものも表示するには、**[プレインストールのアドインを表示]** を選びます。
- **利用可能**には、インストールできるアドインが表示されます。
- **更新**には、手元のアドインの新しいバージョンが表示されます。

**[検索]** ボックスに入力すると、一覧を絞り込めます。

## アドインをインストールする {#install-an-addin}

**利用可能**でアドインを選び、**[インストール]** を選びます。ファイルからインストールするには、**[圧縮ファイルからインストール]** を選び、`.odaddin` または `.addin` ファイルを選びます。**[ファイル] > [開く] > [ファイル]** で `.odaddin` ファイルを開いた場合も、OpenDevelop はインストールするかどうかを尋ねます。ただし、これは試していません。変更は、OpenDevelop を再起動した後に有効になります。アドインは **[無効]** で無効にし、**[アンインストール]** で削除します。

## アドインの入手元 {#where-addins-come-from}

マネージャーには、信頼するリポジトリが GitHub でリリースしているアドインが一覧表示されます。OpenDevelop 6.0 は、最初から `lextudio/opendevelop-addins` を信頼しています。他のリポジトリは、**[ツール] > [オプション] > [アドイン] > [信頼するリポジトリ]** で `owner/repository` の形式で追加します。**[ツール] > [オプション] > [アドイン] > [全般]** には、更新プログラムを自動的に確認するオプションがあります。

アドインは、あなたのすべての権限で OpenDevelop 内で動くため、あなたにできることは何でもできます。作者を知っているリポジトリだけを信頼してください。

使っているシステムに対応していないアドインは、インストール時に拒否され、対応しているシステムを示すメッセージが表示されます。

## opendevelop-addins リポジトリのアドイン {#addins-from-the-opendevelop-addins-repository}

リポジトリ `lextudio/opendevelop-addins` は、HTTP クライアント、プロファイラー、コード カバレッジ、C++ プロジェクト、Workflow Designer など、OpenDevelop のパッケージに含まれないアドインを公開しています。これらは OpenDevelop に付属するアドインに比べて安定性が低く、サポートも少なくなります。一覧と、試したときに確認できたことは、[追加のアドイン (プレビュー)](extra-addins.md) にあります。

## 自分で作る {#write-your-own}

[拡張性のガイド](../extensibility/README.md)を参照してください。
