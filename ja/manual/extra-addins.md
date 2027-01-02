# 追加のアドイン (プレビュー)

リポジトリ [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) は、OpenDevelop のパッケージに含まれないアドインを公開しています。必要なときに**アドイン マネージャー**からインストールしてください。

> **安定性とサポートは低めです。** これらのアドインは、OpenDevelop に付属するアドインより安定性が低く、サポートも少なくなります。欠けている部分、未翻訳のラベル、すべてのプラットフォームでは動作しない機能があると考えてください。問題は [OpenDevelop の Issue](https://github.com/lextudio/OpenDevelop/issues) に報告してください。

## インストールする {#install-them}

OpenDevelop 6.0 は、最初から `lextudio/opendevelop-addins` を信頼しています。そのアドインは **[ツール] > [アドイン マネージャー]** の **利用可能** に一覧表示されます。そのリポジトリの GitHub リリースから `.odaddin` ファイルとして入手されます。

1. **[ツール] > [アドイン マネージャー]** を開きます。
2. **利用可能**でアドインを選び、**[インストール]** を選びます。確認ダイアログは表示されません。
3. OpenDevelop を再起動します。アドインは再起動後に読み込まれます。

マネージャーは、リポジトリの最新のリリースを提供します。古いものが表示される場合や、新しいアドインが表示されない場合は、**[最新の情報に更新]** を選んでください。一覧が以前に取得したものの場合があります。

現在のリリースは `v6.0.2` で、OpenDevelop 6.0.0 以降で動作します。Python、PowerShell、Firefox デバッガー、.NET MAUI デザイナー、Aspire、Azure Functions、AWS Lambda、Google Cloud、Copilot CLI for Chat の 9 個のアドインが追加されました。そのほかのアドインは `v6.0.1` と同じです。[v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) と [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) のリリース ノートに、変更点と既知の問題が記載されています。

使っているシステムに対応していないアドインはインストールされません。macOS では、**C++ Binding** に "Cpp Binding cannot be installed here: it supports only windows, and this is macos." と表示されます。**File Type Registerer** も macOS にはインストールされません。

`v6.0.2` の 29 個のアドインは、合計で約 330 MB のダウンロードです。そのうち Uno と WinUI のデザイナーが 117 MB、.NET MAUI デザイナーが 87 MB、Stride Game Studio が 70 MB です。

## アドインの一覧 {#the-addins}

私は Apple シリコン搭載の macOS で、`v6.0.1` のアドインのうち 14 個を OpenDevelop 6.0.1 にインストールしました。Profiler、Code Coverage、Container Manager、File Type Registerer、Stride Game Studio、C++ Binding を除くすべてです。すべて読み込まれました。最後の列に `v6.0.1` とある場合は、そのリリースで私が確認したものです。それ以外は以前のテスト ビルドとリリース候補版によるもので、ほかのシステム名がなければ macOS でのことです。Windows では、開発者が 6.0.0 の後期のテスト版で、アドイン マネージャーを使ってリリース `v6.0.0-rc12` の 3 つのアドイン (C++ Binding、Reporting、Workflow Designer) をインストールしました。3 つとも読み込まれました。その他のアドインは、少し古いビルドがそこでも読み込まれました。Ubuntu では、開発者がアドイン マネージャーで Workflow Designer と Code Coverage をインストールしました。Workflow Designer はフローティング ウィンドウの上に開くダイアログを含めて実際に使い、Code Coverage は読み込まれることだけを確認しました。

| アドイン | 機能 | 開き方 | 確認できたこと |
|---|---|---|---|
| [Python](python.md) | Python の補完、実行、デバッグ、テスト | `.py` ファイルを開く | 色分けと ty についてのメッセージ |
| [PowerShell](powershell.md) | スクリプトの補完、実行、デバッグ | `.ps1` ファイルを開く | 補完が動作する |
| [Firefox デバッガー](web-projects.md#debug-in-firefox) | Firefox でページをデバッグする | 種類が `firefox` の `launch.json` 構成 | フォルダーに対して提示される |
| [.NET MAUI デザイナー](maui-designer.md) | MAUI のページをデザインする | MAUI の `.xaml` ファイルを開く | 動作するが、不足あり |
| [Copilot CLI for Chat](chat.md#github-copilot) | チャットに GitHub Copilot を追加する | **[表示] > [チャット]** | エージェントとして一覧に表示される |
| HTTP Client | `.http` ファイルから要求を送る | **[ツール] > [HTTP Client]** | 動作する |
| Resource Editor | `.resx` ファイルを編集する | `.resx` ファイルを開く | 動作する |
| Regular Expressions Toolkit | 正規表現をテストする | **[ツール] > [Regular Expressions Toolkit]** | 動作する |
| [Hex Editor](#hex-editor) | バイナリ ファイルを 16 進数で表示する | **[プロジェクト]** のファイルで **[プログラムから開く...]** | 動作する |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Windows Workflow Foundation (CoreWF) のアクティビティを設計する | ワークフローの `.xaml` ファイルを開く | 動作する |
| MewUI Designer | Aprillz.MewUI のウィンドウを設計する | `.mxaml` ファイルを開く | 動作する |
| [GTK Designer](#gtk-designer) | GTK 4 のウィンドウを設計する | GTK 4 の `.ui` ファイルを開く | Windows で動作する。`v6.0.1` は macOS でも動作する |
| [Uno と WinUI のデザイナー](#uno-and-winui-designer) | Uno Platform と WinUI の XAML を設計する | そのようなプロジェクトの `.xaml` ファイルを開く | `v6.0.1` で追加 |
| Class Diagram | プロジェクトの型を図にする | プロジェクトのコンテキスト メニューの **[クラス図]** | 動作するが、不足あり |
| Profiler | CPU と割り当てのプロファイルを記録する | **[分析] > [プロファイラー]** | 動作するが、不足あり |
| Code Coverage | テストが実行したコードを表示する | **[分析] > [テスト] > [コード カバレッジですべてのテストを実行]** | 動作するが、不足あり |
| Container Manager | コンテナーとイメージを一覧表示する | **[表示] > [コンテナー]** | 一部動作 |
| [Google Cloud](google-cloud.md) | `gcloud`、Cloud Run のサービスとログを表示し、Cloud Run にデプロイする | **[ツール] > [Google Cloud...]** | 開く |
| [AWS Lambda](aws-lambda.md) | `aws`、Lambda の関数とログを表示し、Lambda にデプロイする | **[ツール] > [AWS Lambda...]** | 開く |
| [Azure Functions](azure-functions.md) | Azure Functions プロジェクトをローカルで作成して実行する | **[ツール] > [Azure Functions...]** | 開く |
| [Aspire](aspire.md) | Aspire アプリを作成し、AppHost を実行してデバッガーをアタッチする | **[ツール] > [Aspire...]** | 動作するが、不足あり |
| Database Explorer | データベース接続を参照する | **[表示] > [データベース エクスプローラー]** | パッドは開く |
| Code Quality | アセンブリの依存関係マトリックスを表示する | **[分析] > [コード品質を分析]** | 開く |
| Icon Editor | `.ico` ファイルを編集する | `.ico` ファイルを開く | Windows で動作する。`v6.0.1` は macOS でもアイコンを表示する |
| AddIn Scout | 読み込まれたアドイン ツリーを参照する | **[ツール] > [AddIn Scout]** | `v6.0.1` で動作する |
| File Type Registerer | OpenDevelop のファイルの種類を登録する | **[ツール] > [オプション] > [全般] > [ファイルタイプ]** | Windows のみ |
| [Reporting](#report-designer) | レポートを設計する | `.srd` ファイルを開く | Windows で動作するが、不足あり。`v6.0.1` は macOS でレポートを開ける |
| [Stride Game Studio](#stride-game-studio) | Stride のアセット エディターとシーン エディターをホストする | Stride のゲームの `.sdpkg` ファイルを開く | 動作するが、不足あり |
| [C++ Binding](cpp-projects.md) | C++ プロジェクトを開いてビルドする | `.vcxproj` ファイルを開く | Windows で動作するが、不足あり。Windows のみ |

`v6.0.2` で新しくなった 9 個のアドインについては、開発者が Ubuntu (ARM64) 上の OpenDevelop 6.0.2 で、アドイン マネージャーを使って 9 個すべてをインストールしました。すべて一覧に表示され、読み込まれました。最後の列は、そこで確認した内容です。詳しくは各アドインのページを参照してください。

## アドインごとの注記 {#notes-per-addin}

### HTTP Client {#http-client}

`.http` ファイルには構文の色付けがされます。要求にキャレットを置き、**[ツール] > [HTTP Client] > [Send HTTP Request]** を選ぶか、右クリック メニューの同じコマンドを選びます。応答は、ステータス行、ヘッダー、本文を含む新しいドキュメントとして開きます。

このアドインのコマンドは、すべて **[ツール] > [HTTP Client]** にあります。

これは ASP.NET Core プロジェクトと相性が良く、`webapi` テンプレートは `GET {{Api_HostAddress}}/weatherforecast/` 要求を含む `Api.http` を作成します。

1. **[デバッグなしでプロジェクトを実行]** でプロジェクトを実行します。出力ウィンドウに、`Now listening on: http://localhost:5104` のようにアドレスが表示されます。`Api.http` の先頭の `@Api_HostAddress` も同じアドレスです。
2. `GET` の行にキャレットを置いて送信します。応答には `HTTP/1.1 200 OK` と JSON の予報が表示されます。

応答ドキュメントは変更されていない状態で開くため、**[すべて保存]** やビルドで保存を求められることはありません。

失敗した要求は、"Request failed: Connection refused (127.0.0.1:18766)" のように理由を示すエラー ウィンドウを表示します。閉じるには **[Continue]** を選びます。

### Resource Editor {#resource-editor}

各リソースの**名前**、**種類**、**内容**、**コメント**を表示し、**フィルター** ボックスがあります。

### Hex Editor {#hex-editor}

バイナリ ファイルはテキスト エディターで開きます。16 進数で表示するには、**[プロジェクト]** パッドでファイルを右クリックし、**[プログラムから開く...]**、**[Hex editor]** の順に選びます。

16 進エディターは、オフセット、バイト、テキストを 1 行 16 バイトで表示し、列ラベルは `0` から `F` です。エディターが狭い場合は、水平スクロール バーでバイトとテキストを移動し、オフセット列は固定されます。

テキスト列は、バイトごとに 1 文字を表示します。印字可能な ASCII 文字はそのまま、他のバイトはドットです。

どちらかの列でバイトをドラッグすると選択できます。選択範囲はその列で強調表示され、もう一方の列では枠で示されます。バイトをクリックするとそこにキャレットが置かれ、もう一方の列の同じバイトは点線の枠で示されます。どちらも、表示をスクロールしていても動作します。バイトのコピーは試していません。

### Workflow Designer と MewUI Designer {#workflow-designer-and-mewui-designer}

どちらも **[デザイン]** とソースのビューが並んで開き、ツールボックスがあります。

- **Workflow Designer:** テンプレートのいずれかからワークフローを作成するか、ワークフローを含む `.xaml` ファイルを開きます。コンソール プロジェクトでは、`v6.0.1` のツールボックスに 43 個のアクティビティがあり、ステータス行にはワークフロー内のアクティビティの数が表示されます。
- **MewUI Designer:** プレビューはウィンドウを描画します。

macOS の `v6.0.1` で、私はテンプレートのワークフローをコンソール プロジェクトに追加し、**WriteLine** アクティビティを追加して、最後まで実行しました。`.mxaml` ファイルも開きました。

**ワークフローの不具合を見つける。** アクティビティを選び、デザインの上の **[Breakpoint]** ボタン (Ctrl+E, B)、次に **[Run]** を選びます。隣のボタンは次のとおりです。

| ボタン | 動作 | キー |
|---|---|---|
| **Continue** | 次のブレークポイントまで実行する | Ctrl+E, D |
| **Step** | 内側も含め、次のアクティビティに進む | Ctrl+E, S |
| **Step Over** | 同じレベルの次のアクティビティに進み、内側は停止せずに実行する | |
| **Step Out** | このアクティビティを囲むアクティビティを抜けるまで実行する | |

ブレークポイントは、そのアクティビティの実行前に停止し、ワークフローを変更してもアクティビティに付いたままです。接続されていないフローチャートのステップも表示されます。開発者は、Windows でリリース `v6.0.0-rc12` を使い、ブレークポイントと **[Step Over]** を試しました。他のボタンとこの段落の残りは、リリースの注記とソースによります。

実行が停止したアクティビティは、デザインに表示されます。

ワークフローを実行するエンジンは、Andrei Oros による [Rehosted Workflow Designer](/ja/openavalon/showcase#rehosted-workflow-designer) から来ています。

### GTK Designer {#gtk-designer}

GTK 4 向けに作られた `.ui` ファイルに **[デザイン]** タブを追加します。GTK 3 向けのファイルはテキスト エディターでのみ開きます。コンピューターに GTK 4 がインストールされている必要があります。

デザイナーで名前を変更したオブジェクトは、コード内でも新しい名前になり、**[元に戻す]** で両方が戻ります。開発者は Windows でデザイナーを使ってウィンドウを開きました。私は試していません。

ボックス内でコントロールをドラッグしている間は、配置される位置が線で示されます。これには OpenDevelop 6.0.1 が必要です。

### Uno と WinUI のデザイナー {#uno-and-winui-designer}

Windows、macOS、Linux の Uno Platform プロジェクトと、Windows の WinUI プロジェクト向けの XAML デザイナーで、Hot Reload に対応しています。XAML を開く前に、プロジェクトをビルドしてください。WinUI プロジェクトのプレビューは常にライト テーマです。**[ツール] > [オプション]** では、既定の Surface host のままにしてください。Microsoft WinUI host はアドインに含まれていません。私はこのアドインをインストールしましたが、プロジェクトを開いてはいません。

### レポート デザイナー {#report-designer}

**Reporting** アドインは、`.srd` ファイルであるレポートを設計します。**[ファイル] > [新規作成] > [ファイル]** を選び、`report` を検索して空のレポートを作成します。レポートには 3 つのタブがあります。デザイン、**XmlView** の XML、**WpfPreview** のプレビューです。

操作はマウスで行います。

- **項目を追加する:** **[ツールボックス]** パッドからセクションにドラッグするか、そこで選んでから描きます。`Label`、`DataField`、`Line`、`Rectangle`、`Circle`、`GroupHeader`、`DataRow`、`Image` があります。
- **変更する:** 移動する (別のセクションへも) か、ハンドルをドラッグします。複数の項目を囲むように枠を描くと選択できます。**[プロパティ]** パッドには共通する項目が表示されます。
- **その他のコマンド:** 項目を右クリックすると、**[切り取り]**、**[コピー]**、**[貼り付け]**、**[削除]**、**[コードの表示]** が使えます。セクションの空いた場所では **[貼り付け]** のみです。セクション自体は削除できません。

SharpDevelop 4 のレポートは、保存しても、このデザイナーが認識しない内容を保持します。

**グループと並べ替え**は、**[プロパティ]** またはダイアログで編集します。プレビューには、データベースのデータではなくサンプルの行が表示され、PDF にエクスポートできます。

期待どおりに動作しない可能性があること:

- ページ フッターの `sum()` は、SharpDevelop 4 と同様に、そのページの行ではなくレポートのすべての行を合計します。
- 200 文字を超えるテキストを持つ項目は、削除に失敗することがあります。
- デザインにフォーカスがあるとき、キー操作の **[ファイル] > [開く]** (Ctrl+O) は何もしません。先に別のパッドをクリックしてください。

macOS の `v6.0.1` で、私はテンプレートから作ったレポートをデザイナーで開きました。編集はしていません。

残りは、開発者が Windows で独自ビルドの OpenDevelop とアドインを使って試しました。リリース `v6.0.0-rc12` では、項目を移動し、レポートを保存し、右クリック メニューを開きました。一覧の最後の 2 点は、このリリースで確認されました。

### Stride Game Studio {#stride-game-studio}

OpenDevelop の開発者は、macOS でリリース `v6.0.0-rc9` を使ってシーンを開きました。開ける Stride のゲームは一度に 1 つだけです。

古いバージョンの Stride で作ったゲームは、アップグレードが必要です (たとえば 4.3 から 4.4)。OpenDevelop は先に確認し、変更点を一覧表示します。

- **Skip** は何も変更しません。ゲームは開きません。
- **Upgrade** はプロジェクトを変更してゲームを開きます。元のプロジェクト ファイルは、ゲームの隣の、時刻を付けた `.stride-backup-` フォルダーに保持されます。

アップグレードはアセットを壊す可能性があるため、先にコミットするかゲームをコピーしてください。**Skip** の後は OpenDevelop を再起動してください。リリース `v6.0.0-rc9` では、メッセージはファイルを閉じて開き直せると言いますが、再起動するまで Stride のゲームは開きません。

アセットのない小さなゲームで、Apple シリコン搭載の macOS 上の OpenDevelop 6.0.0 のテスト版を使い、両方の回答を試しました。

### Class Diagram {#class-diagram}

**[プロジェクト]** パッドのプロジェクトのコンテキスト メニューで **[クラス図]** を選びます。`<project>.cd` を作成し、プロジェクトの型を描きます。ステータス行には型とその関係の数が表示されます。

`record` がプライマリ コンストラクターで宣言するプロパティは表示されません。record の本体内のプロパティだけが表示されます。

### Profiler {#profiler}

**[分析] > [プロファイラー] > [現在のプロジェクトをプロファイル (CPU)]** は、スタートアップ プロジェクトを起動し、"Collecting samples..." という小さなウィンドウを表示します。プログラムを使ってから、**[停止してレポートを表示]** を選びます。レポートは `cpu.nettrace` として開き、タイムラインと **[呼び出しツリー]** があります。ファイルはソリューションの `.od/profiling` フォルダーに保存されます。

ASP.NET Core プロジェクトでは、呼び出しツリーの大部分は Web アプリケーションではなく `dotnet run` プロセス (`Microsoft.DotNet.Cli...`) でした。コンソールやデスクトップのプロジェクトでは、プロファイラーを試していません。

### Code Coverage {#code-coverage}

**[分析] > [テスト] > [コード カバレッジですべてのテストを実行]** は、テストをビルドし、AltCover で実行して、**[コード カバレッジ]** パッドを開きます。

`xunit` テンプレートから作った xUnit プロジェクトでは、パッドはテスト フレームワークのアセンブリ (`xunit.core`、`Microsoft.TestPlatform...`) を一覧表示し、そのコードは 1 つも実行されていないと報告しました。このテンプレートにはテスト対象のプロジェクトがありません。別のテスト対象プロジェクトのカバレッジは試していません。

### Container Manager {#container-manager}

**[コンテナー]** パッドは、Apple の `container` コマンド ライン ツールを見つけ、そのバージョンと、"1 containers (1 running), 8 images" のような件数を表示しました。一覧自体は空のままでした。**[ツール] > [Container Manager...]** は試していません。

このアドインは Dockerfile にも色を付けます。[Dockerfile の強調表示と入力候補](dockerfile.md)を参照してください。

**コンテナー内の .NET プロジェクトをデバッグする。** これは試していません。プロジェクトは .NET 10 以降をターゲットにする必要があります。

- プロジェクトのコンテキスト メニューの **[Add Container Launch Profile]** は、`"commandName": "Docker"` の起動プロファイルを書き込みます。そのプロファイルでは、F5 は新しい Linux コンテナーでプロジェクトをデバッグし、Ctrl+F5 はそこで実行します。コンテナーはプログラムの終了時に削除されます。
- コンテナーの一覧の **[Attach Debugger]** は、実行中のコンテナー内の .NET プログラムにデバッガーを接続します。
- C# の[ホット リロード](debugging.md#change-code-while-it-runs)はコンテナー内でも動作します。F5 では追加の設定は不要です。**[Attach Debugger]** の場合は、コンテナーが `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` を指定して起動されていて、プロジェクトの出力フォルダーにあるものと同じビルドを実行している必要があります。そうでない場合は、**デバッグ**の出力に "No Hot Reload:" で始まる行が理由とともに表示され、ホット リロードなしでデバッグできます。
- プロジェクトを開いた直後は、参照をまだ読み込み中です。そのときは、OpenDevelop が少し後で変更を適用し直すように求めることがあります。

ホット リロードは、Apple シリコン搭載の macOS 上の Apple の `container` で、.NET 10 のコンソール アプリを使って試しました。Web プロジェクト、Docker、Podman、Windows、Linux は試していません。

### Database Explorer {#database-explorer-and-chat}

パッドには **[接続を追加...]** と **データベース** ノードが表示されます。開発者は、Linux と macOS で SQLite への接続を作成しました。私は試していません。

[チャット](chat.md)は OpenDevelop の一部であり、インストールするアドインではありません。

### Code Quality {#code-quality}

**Dependency Matrix** タブ、**[Add Assembly]** と **[Add Current Project Assembly]** のボタン、"Please select an assembly" を持つ **Code Quality Analyzer** を開きます。アセンブリの読み込みは試していません。

### Regular Expressions Toolkit {#regular-expressions-toolkit}

ドキュメント タブとして開きます。**Regex** にパターンを、下のボックスにテキストを入力して、**[Find]** を選びます。一致は **Value**、**Index**、**End**、**Length**、**Groups** とともに一覧表示されます。**[Find]** のみ試しました。

### AddIn Scout {#addin-scout}

タブが開くと、左にアドインとそのパスの一覧、右に詳細が表示されます。

### Icon Editor {#addins-that-did-not-work}

アイコンの画像を、すべてのサイズと色深度で表示します。開発者が Windows で試し、私は macOS の `v6.0.1` でアイコンを開きました。

### StyleCop の規則 {#stylecop}

StyleCop でコードをチェックしていた Source Analysis アドインは、今はリリースされていません。お持ちの場合は、**アドイン マネージャー**で削除してください。これは不要です。C# プロジェクトに `StyleCop.Analyzers` の [NuGet パッケージを追加](packages.md#add-a-package)してください。ビルドすると、コンパイラは規則を SA1300 のような番号の警告として報告します。このパッケージのバージョン 1.2.0-beta.556 を、macOS の小さなコンソール プロジェクトで、IDE ではなく `dotnet build` を使って試しました。

## アドインを削除する {#remove-an-addin}

**インストール済み**で選び、**[アンインストール]** または **[無効]** を選んでから再起動します。[アドイン](addins.md)を参照してください。
