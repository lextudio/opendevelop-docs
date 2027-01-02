# Azure Functions

Azure Functions アドインは、Azure Functions Core Tools (`func`) を使って Azure Functions プロジェクトを作成し、関数を追加し、コンピューター上で実行し、Azurite ストレージ エミュレーターを起動します。すべてローカルで実行されます。Azure アカウントは不要で、Azure には何もデプロイされません。

> **新しいプレビュー版です。** このアドインは [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) のリリース `v6.0.2` に含まれており、OpenDevelop 6.0.0 以降で動作します。[追加のアドイン](extra-addins.md)の説明のとおり、**アドイン マネージャー**からインストールしてください。

## 最初に必要なもの {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) バージョン 4。アドインは、.NET 8、.NET 9、.NET 10 の分離ワーカー モデル向けのプロジェクトを作成します。
- 選ぶフレームワークに対応した [.NET SDK](dotnet-sdks.md)。
- ストレージ接続が必要なタイマー、キュー、BLOB の関数を実行するには、[Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite) (たとえば `npm install -g azurite` で入手) も必要です。HTTP 関数には不要です。

## ツールの場所を OpenDevelop に指定する {#tell-opendevelop-where-the-tools-are}

`func` や Azurite がアドインの探さない場所にインストールされている場合は、**[ツール] > [オプション] > [ツール] > [Azure Functions]** で指定します。各ボックスには自動検索の結果が表示されます。それを使う場合は空のままにします。指定したファイルはそれだけが使われます。存在しない場合は、Azure Functions ウィンドウにその旨が表示されます。

## プロジェクトを作成する {#create-a-project}

1. **[ツール] > [Azure Functions...]** を選びます。ステータス行には、`func`、.NET SDK、Azurite のうち見つかったものが表示されます。
2. **[新しいプロジェクト...]** を選び、フォームに入力します。プロジェクトを作成するフォルダー (**[参照...]** で選択)、プロジェクト名、ターゲット フレームワーク (`net8.0`、`net9.0`、`net10.0`)、最初の関数のトリガー テンプレートです。**[OK]** を選びます。
3. しばらく待ちます。Apple シリコン搭載の Mac では、実際の `func init` と `func new` はそれぞれ約 30 秒かかりました。終わると、ウィンドウの下部の行に、プロジェクトのフォルダーとともに "Created" と表示されます。
4. **[ファイル] > [開く] > [ソリューション]** で、新しい `.csproj` を開きます。

**[新しい関数...]** は、開いているソリューションの `host.json` があるプロジェクトに関数を追加します。

## 実行する {#run-it}

**[実行 (func start)]** を選びます。プロジェクトのフォルダーで、**[ターミナル]** パッドに `func start` を起動します。信頼するフォルダーが必要です。ターミナルには関数とそのアドレスが一覧表示されます。HTTP 関数は `http://localhost:7071/api/<name>` で応答します。

**[Azurite を起動]** は、ターミナルで Azurite を実行し、データは OpenDevelop のローカル アプリケーション データ フォルダーに保存します。**[Azurite ストレージを使用]** は、プロジェクトの `local.settings.json` で `AzureWebJobsStorage` を `UseDevelopmentStorage=true` に設定します。`func init` で作ったプロジェクトにはすでにこの値があるので、これは別の場所を指しているプロジェクト向けです。

## 試した内容 {#what-was-tried}

全体の流れは、macOS 上の OpenDevelop 6.0 で、Core Tools 4.17.0 と .NET 11 SDK を使い、IDE を操作するテストで確認しました。**[新しいプロジェクト...]** で HTTP 関数を持つ .NET 10 プロジェクトを作成し、プロジェクトを開き、**[新しい関数...]** でタイマー関数を追加し、**[Azurite ストレージを使用]** で設定を保持し、**[実行 (func start)]** でターミナルでプロジェクトを起動すると、`http://localhost:7071/api/Function1` が "Welcome to Azure Functions!" を返しました。約 3 分半かかりました。Azurite を使う 2 回目の実行では、タイマー関数を持つプロジェクトを作成し、**[Azurite を起動]** で Azurite を起動して、プロジェクトを実行しました。ホストは実行中と報告しました。3 回目の実行では、キュー関数を持つプロジェクトを作成し、キューにメッセージを入れてプロジェクトを実行すると、関数がキューからメッセージを取り出しました。Azurite がないと、同じ種類のプロジェクトは起動時にポート 10000 の "Connection refused" で停止します。他のテンプレートは IDE の外で手作業でのみ試し、Windows と Linux は試していません。
