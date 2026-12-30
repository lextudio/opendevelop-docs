# OpenDevelop ユーザー マニュアル

このマニュアルは、OpenDevelop を使ってプログラムを書く人のためのものです。[サポートされるシステム](installation.md#supported-systems)である Windows、macOS、Ubuntu 上のバージョン 6.0.0 について説明します。その他の Linux ディストリビューションはベスト エフォートです。

## ここから始める {#start-here}

1. [OpenDevelop のインストール](installation.md): ダウンロードして起動し、.NET SDK を選択します。
2. [最初のプロジェクト](first-project.md): コンソール アプリを作成し、ビルドして実行します。
3. [プロジェクトとソリューション](projects.md): ソリューションを開き、ファイルや参照を追加し、スタートアップ プロジェクトを選択します。

以下のページは目的別に分かれています。入門は実際に操作しながら学ぶページ、操作方法は特定の作業を助けるガイド、リファレンスは調べるための情報の一覧です。

## 入門 {#tutorials}

- [最初のプロジェクト](first-project.md): コンソール アプリを作成し、ビルドして実行します。
- [1 つのソリューションに複数のプロジェクト](../../manual/several-projects.md): クラス ライブラリを追加し、参照して、実行します。
- [チュートリアル](walkthroughs.md): C#、デスクトップ、Web、モバイルのプログラム、デバッグ、Git、チャット、アドインの短いガイドです。

## 操作方法 {#everyday-work}

### セットアップ {#setting-up-the-ide}

- [OpenDevelop のインストール](installation.md): ダウンロードして起動し、.NET SDK を選択します。
- [ブラウザーで使う OpenDevelop](../../manual/web.md): インストールせずに Chrome または Edge で IDE を使う方法 (プレビュー) と、ファイルの保存場所です。
- [Web 版を自分のサーバーに置く](../../manual/web-server.md): 自分のアドレスで公開します。
- [フォント、色、テーマ](../../manual/appearance.md): IDE のテーマ、エディターのフォント、コードの色です。
- [ウィンドウ、パッド、レイアウト](../../manual/windows.md): パッドの表示と非表示、レイアウトの保存と適用、レイアウトの保存場所です。
- [アドイン](../../manual/addins.md): アドイン マネージャーでアドインをインストール、更新、削除します。
- [追加のアドイン (プレビュー)](../../manual/extra-addins.md): opendevelop-addins リポジトリのアドインです。
- [HTML の IntelliSense](../../manual/html-intellisense.md): HTML ファイル用の言語サーバーをインストールします。
- [Dockerfile の強調表示と入力候補](../../manual/dockerfile.md): Dockerfile に色を付け、その言語サーバーをインストールします。

### コードを書く {#write-code}

- [プロジェクトとソリューション](projects.md): ソリューションを開き、ファイルや参照を追加し、スタートアップ プロジェクトを選択します。
- [コードの編集](../../manual/editor.md): 入力候補、移動、検索、リファクタリング、書式設定です。
- [ブックマーク](../../manual/bookmarks.md): 行に印を付け、その間を移動します。
- [チャットと AI によるコード補完](../../manual/chat.md): 自分でインストールしたコーディング エージェントと一緒に作業します。
- [.resx ファイルの翻訳](../../manual/translator.md): 翻訳を編集し、チェックします。
- [多数のファイルをまとめて翻訳する](../../manual/translation-projects.md): アプリのすべてのファイルを、同じ用語を使って 1 つの一覧で翻訳します。
- [検索](../../manual/search.md): 複数のファイルからテキストを検索し、[検索結果] パッドで確認します。
- [NuGet パッケージ](../../manual/packages.md): プロジェクトのパッケージを追加、削除、復元します。
- [テキスト テンプレート (T4)](../../manual/text-templates.md): コードやテキストを書き出す `.tt` テンプレートを実行します。
- [ビジュアル デザイナー](../../manual/designers.md): XAML ファイルとフォームのデザイン ビューです。
- [F# プロジェクト](../../manual/fsharp.md): F# でできること、ファイルの順序、スクリプト、テスト、デバッグです。
- [Visual Basic と F# での WPF と Windows フォーム](../../manual/vb-fsharp-desktop.md): テンプレート、デザイナー、ビルドの制限です。
- [C++ プロジェクト](../../manual/cpp-projects.md): Windows にインストールするものと、エラー メッセージの意味です。

### ビルド、実行、テスト {#build-run-and-test}

- [ビルド](../../manual/building.md): ビルドのコマンド、構成、エラー、パッケージです。
- [エラーとタスク](../../manual/problems.md): [エラー一覧] パッドと [タスク一覧] パッドです。
- [デバッグ](debugging.md): ブレークポイント、ステップ実行、変数、起動プロファイルです。
- [単体テスト](../../manual/unit-testing.md): [単体テスト] パッドでテストを検索、実行、デバッグします。
- [Web プロジェクト](../../manual/web-projects.md): ASP.NET Core プロジェクト (Web API、Razor Pages、MVC、Blazor、gRPC) を作成して実行します。
- [Android SDK とエミュレーター](../../manual/android.md): Android SDK マネージャーとデバイス マネージャーです。
- [Android アプリ](../../manual/android-apps.md): Android アプリをビルドし、コマンド ラインと [デバッグ] からエミュレーターで実行します。
- [iOS アプリ](../../manual/ios-apps.md): iOS アプリをビルドし、コマンド ラインと [デバッグ] からシミュレーターで実行します。
- [プログラムを発行する](../../manual/publishing.md): ディスク イメージ、パッケージ、Android アプリ、または Web サーバー用のフォルダーを作成します。
- [ソースのないアセンブリを読む](../../manual/assemblies.md): .dll または .exe を、C# ファイルからなる読み取り専用のプロジェクトとして開きます。
- [OpenDevelop を ILSpy の代わりに使う](../../manual/ilspy.md): 検索、分析、メタデータ、IL、比較、PDB ファイルです。

### その他のツール {#other-tools}

- [Git](../../manual/git.md): 変更されたファイルと行の確認、コミット、比較、履歴の閲覧です。
- [GitHub](../../manual/github.md): サインインし、リポジトリをクローンして開きます。
- [ターミナル](../../manual/terminal.md): IDE の中のコマンド ラインです。
- [C# と F# の対話ウィンドウ](../../manual/interactive.md): プロジェクトなしで、入力したコードをその場で実行します。
- [Google Cloud](../../manual/google-cloud.md): Cloud Run のサービスとログを表示し、`gcloud` で Cloud Run にデプロイします (プレビューのアドイン)。
- [AWS Lambda](../../manual/aws-lambda.md): Lambda の関数とログを表示し、`dotnet lambda` で Lambda にデプロイします (プレビューのアドイン)。
- [Azure Functions](../../manual/azure-functions.md): Core Tools を使って、Azure Functions プロジェクトを作成し、ローカルで実行します (プレビューのアドイン)。

### 問題を解決する {#fix-problems}

- [トラブルシューティング](troubleshooting.md): ビルド、デザイナー、テスト、エディターが動作しないときの対処方法です。

## リファレンス {#reference}

- [プロジェクトの種類と言語](../../manual/templates.md): [新しいプロジェクト] ウィンドウと、用途に合ったテンプレートの選び方です。
- [キーボード ショートカット](../../manual/shortcuts.md): メニューのショートカットを 1 か所にまとめています。
- [[オプション] ウィンドウ](../../manual/options.md): [ツール] > [オプション] の各ページの用途と、詳しい説明ページへのリンクです。
- [スタート ページと [ヘルプ] メニュー](start-page.md): 最近使ったソリューションを開く方法、Web のリンク、バージョン情報ウィンドウです。

## 解説 {#explanation}

- [.NET ランタイムと .NET SDK](../../manual/dotnet-sdks.md): IDE を動かす .NET と、プロジェクトをビルドする .NET についてです。
- [フォルダーを信頼するかどうか OpenDevelop が尋ねる理由](../../manual/workspace-trust.md): 制限モードで何が止まるのか、その理由は何かを説明します。
- [コードに色が付くしくみ](../../manual/coloring.md): 文法、言語サービス、それぞれの設定です。

## ページを書く {#write-a-page}

足りないページや誤りのあるページがある場合は、[CONTRIBUTING.md](../../CONTRIBUTING.md) をご覧ください。

## ヘルプを得る {#getting-help}

質問、アイデア、バグの報告は、いずれも [GitHub の issue](https://github.com/lextudio/OpenDevelop/issues) で受け付けています。**ヘルプ > バージョン情報**で確認できるバージョンと、使用しているオペレーティング システムを書いてください。

## 表記について {#conventions}

**ビルド > ソリューションのビルド**は、**ビルド**メニューを開いて**ソリューションのビルド**を選択することを意味します。**ツール > オプション**でオプション ウィンドウが開きます。その後に続く名前は、そのウィンドウのカテゴリとページです。

ショートカットは Windows と Linux のものを記載しています。macOS では Ctrl の代わりに Command も使えるので、Ctrl+S は Command+S でも動作します。macOS 自体が使用しているショートカットもあります。ショートカットはすべて**ツール > オプション > 全般 > キーボード**で変更できます。
