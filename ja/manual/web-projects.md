# Web プロジェクト

OpenDevelop は、.NET SDK の ASP.NET Core のプロジェクト種類を作成、ビルド、実行します。このページでは、それぞれで何ができ、どう実行するかを説明します。手順はすべて同じなので、最初に示します。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
IDE の中で手順に沿って進めるには、チュートリアルを使います: [はじめての Web ページ](walkthroughs/first-web-page.md)、[Blazor で Web アプリを作る](walkthroughs/first-blazor-app.md)、[Web API を作る](walkthroughs/first-web-api.md)。
<!-- /walkthroughs -->

## 作成、実行、停止 {#create-run-and-stop}

1. **[ファイル] > [新規作成] > [ソリューション]** を選び、テンプレートを検索して ([プロジェクトの種類と言語](templates.md)を参照)、名前を入力し、場所を確認して **[作成]** を選びます。
2. `Properties/launchSettings.json` のポートを確認します。[ポートを設定する](#set-the-ports)を参照してください。
3. **[ビルド] > [ソリューションのビルド]** を選びます。
4. **[デバッグ] > [デバッグなしで実行]** を選びます。アプリは `dotnet` で起動します。サーバーは、待ち受けるアドレスを出力します。たとえば `Now listening on: http://localhost:5101` です。IDE のどこにその文字列が表示されるかは、このページでは確認していません。
5. そのアドレスをブラウザーで開きます。`launchSettings.json` の起動プロファイルに `"launchBrowser": true` がある場合、サーバーが応答するとすぐにページが自動で開きます。**[デバッグ] > [実行]** でも同様です。OpenDevelop の開発者が試したもので、私は試していません。プログラムが起動中に何も出力しない場合も、ブラウザーは開きます。開始ページのブレークポイントがブラウザーが開く前に止まるように、サーバーに先に開始ページを実行させるには、プロジェクト オプションの **[ASP.NET Core の起動]** ページで **[ブラウザーを開く前に開始ページを要求する]** を選びます。既定ではオフです。

ブレークポイントで停止するには、代わりに **[デバッグ] > [実行]** で起動します。[Web アプリをデバッグする](#debug-a-web-app)を参照してください。

## ポートを設定する {#set-the-ports}

`Properties/launchSettings.json` には、アプリが待ち受けるアドレスがプロファイル (`http` と `https`) ごとに 1 つの一覧で保持されます。このページに使ったバージョンでは、OpenDevelop で作成したプロジェクトのすべてのアドレスでポートが `0` になることがあります。

```json
"applicationUrl": "http://localhost:0"
```

その場合、アプリは起動時に "Dynamic port binding is not supported when binding to localhost" というメッセージで停止します。これは **ASP.NET Core Web API** で確認しました。作成した Web プロジェクトではこのファイルを確認し、`0` を固定の番号に置き換えてください。たとえば次のようにします。

```json
"applicationUrl": "http://localhost:5100"
```

`https` プロファイルでは、値に 2 つのアドレスがあります。たとえば `"https://localhost:7100;http://localhost:5100"` です。プロジェクトを実行する前にファイルを保存してください。このページの他のプロジェクトは、この方法でポートを固定の番号にして実行しました。

## プロジェクトの種類 {#the-project-types}

| テンプレート | 得られるもの | 実行した後 |
|---|---|---|
| **ASP.NET Core Empty** | すべての要求にテキストで応答する `Program.cs` | `GET /` は `Hello World!` を返します |
| **ASP.NET Core Web API** | `/weatherforecast` エンドポイントを持つ `Program.cs`、`.http` ファイル、OpenAPI ドキュメント | `GET /weatherforecast` は JSON を返します |
| **ASP.NET Core Web App (Razor Pages)** | `.cshtml` ページとその `.cshtml.cs` クラスを持つ `Pages/` | `GET /` はホーム ページを返します |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`、`Models/`、`Views/` | `GET /` はホーム ページを返します |
| **Blazor Web App** | `App.razor`、レイアウト、`Counter.razor` などのページを持つ `Components/` | `GET /` はアプリのページを返します |
| **Blazor WebAssembly Standalone App** | `App.razor`、`Layout/`、`Pages/`。ブラウザーで動きます | `GET /` はアプリを読み込むページを返します |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` と `Services/GreeterService.cs` | gRPC クライアントに応答します |
| **Worker Service** | `Program.cs` と `Worker.cs`。Web ページなし | 1 秒ごとに 1 行ログを出します |

いずれも OpenDevelop からビルドと起動ができます。以下に、それぞれの節と、すべてに共通する機能を示します。

### Web API {#web-api}

`Program.cs` は `GET /weatherforecast` をマップし、5 件の予報の一覧を JSON で返します。Development 環境では、テンプレートは `/openapi/v1.json` で OpenAPI ドキュメントも提供します。プロジェクトには、要求の例を含む `.http` ファイルがあります。

### Razor Pages と MVC {#razor-pages-and-mvc}

どちらもサーバー上でページを生成します。Razor Pages プロジェクトは、各ページを `.cshtml` ファイルとその隣の `.cshtml.cs` クラスとして持ち、共有レイアウトは `Pages/Shared` にあります。MVC プロジェクトには、`Controllers/` に `HomeController` があり、`Views/Home` にアクションごとのビューが 1 つずつあります。

### Blazor {#blazor}

**Blazor Web App** は、`Counter.razor` などのコンポーネントをサーバー上でレンダリングします。**Blazor WebAssembly Standalone App** には独自のサーバー コードがありません。ブラウザーが .NET ランタイムをダウンロードしてコンポーネントを実行します。どちらでも、コンポーネントはマークアップと `@code` ブロックを持つ `.razor` ファイルです。エディターは `.razor` ファイルを Razor、`.razor.css` ファイルを CSS として扱います。

### gRPC {#grpc}

サービスは `Protos/greet.proto` に記述され、`Services/GreeterService.cs` が実装します。ブラウザーからサービスのアドレスへの通常の要求には、`400 Bad Request` が返ります。このアドレスは通常の HTTP ではなく gRPC を話すためです。呼び出すには gRPC クライアントを使います。このページでは、クライアントは試していません。

### Worker Service {#worker-service}

ワーカー サービスは、バックグラウンドで動き Web ページを持たないプログラムです。`Worker.cs` には 1 秒に 1 回時刻をログに出すループがあり、`Program.cs` がそれを起動します。**[デバッグ] > [デバッグなしで実行]** で実行すると、ログの行がプログラムのコンソール出力に表示されます。

[新しいプロジェクト] ウィンドウには、**Worker Service** という名前のテンプレートが 2 つ表示されることがあります。一方は Microsoft の ID テンプレート パッケージのもので、そのパッケージが .NET SDK にインストールされている場合に表示され、古い別のプロジェクトです。短い名前が `worker` の項目を選んでください。ウィンドウは、テンプレートの説明の下に短い名前を表示します。

## Web アプリをデバッグする {#debug-a-web-app}

要求を処理するコード、たとえば Web API プロジェクトの `/weatherforecast` ハンドラーの行にブレークポイントを設定し、**[デバッグ] > [実行]** を選びます。アプリが起動したら、ブラウザーか `.http` ファイルから要求を送ります。デバッガーはその行で停止し、**ローカル変数**パッドにハンドラーの変数が表示されます。試した Web API プロジェクトでは、パッドに `index` と `summaries` が表示されました。[デバッグ](debugging.md)のコマンドで続行します。

ページ自体のコードは、Chrome、Edge、Chromium でデバッグします。Arc はサポートされていません。別の Chromium ブラウザーを使うには、OpenDevelop を起動する前に、変数 `CHROME_PATH` にそのプログラムを設定します。これは試していません。

ブラウザーは新しい空のプロファイルで起動するため、そこではどのサイトにもサインインしていません。Edge はゲストとして開きます。そうしないと Windows の職場アカウントでサインインしてデータを同期するためです。デバッグが終了すると、OpenDevelop はプロファイルを削除します。これはコードで読んだもので、試していません。

## Firefox でデバッグする {#debug-in-firefox}

[追加のアドイン](extra-addins.md)にあるアドイン **Firefox debugger** は、Firefox と Firefox ベースのブラウザーでページをデバッグします。[Node.js](https://nodejs.org/) が必要です。`.vscode/launch.json` ファイルを持つ状態で開いたフォルダーが対象です。`"type": "firefox"` と `"request": "launch"` を持つ構成を追加し、ディスク上のページには `"file"`、サーバーからのページには `"url"` と `"webRoot"` を指定します。次に **[デバッグ] > [実行]** を選びます。`attach` 構成はサポートされていません。ページの読み込み中に実行されるコードのブレークポイントは、最初の 1 回は止まらないことがあります。ページを再読み込みしてください。

Ubuntu では、Firefox は snap のため、一時プロファイルを読み取れません。その場合、デバッグは「connect ECONNREFUSED」で終了し、Firefox は開いたままになります。構成の `"tmpDir"` にワークスペース内のフォルダーを設定してください。

開発者は macOS 上の Zen で、以前のビルドを使ってページをデバッグしました。私は試していません。

## Web プロジェクトのファイルを編集する {#editing-the-files-of-a-web-project}

エディターは `.razor` ファイルを Razor、`.razor.css` ファイルを CSS、`.cs` ファイルを C# として色分けします。`.razor` と `.cshtml` ファイル内の入力候補と、実行中の Web アプリのホット リロードは、このページでは試していません。

## 発行 {#publish}

**[プロジェクト]** パッドで Web プロジェクトを右クリックし、**[フォルダーへ発行...]** を選びます。このコマンドは ASP.NET Core プロジェクトにあります。その他のプログラムには、代わりに [**[発行…]**](publishing.md) があります。背後のコードによると、プロファイル、構成、出力フォルダー (既定は `bin/Release/publish`) を尋ね、`dotnet publish` を実行し、成功するとフォルダーを開きます。`.pubxml` プロファイルを読み込めます。このページでは発行は実行していません。コンテナーやクラウド サービスなどの他のターゲットには、[ターミナル](terminal.md)で、ターゲットに必要なオプションを付けて `dotnet publish` を実行してください。

## 扱っていないこと {#not-covered}

[新しいプロジェクト] ウィンドウのその他の Web テンプレート (Microsoft の ID、Angular、React を使うものなど) は、このページでは実行していません。
