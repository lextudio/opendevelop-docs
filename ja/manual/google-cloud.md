# Google Cloud

Google Cloud アドインは、Google Cloud コマンド ライン ツール (`gcloud`) の状態を表示し、Cloud Run のサービスとそのログを一覧表示し、プロジェクトを Cloud Run にデプロイします。これは `gcloud` のフロント エンドで、ツール自体は同梱せず、パスワードやトークンを尋ねたり保存したりすることはありません。

> **新しいプレビュー版です。** このアドインは [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) のリリース `v6.0.2` に含まれており、OpenDevelop 6.0.0 以降で動作します。[追加のアドイン](extra-addins.md)の説明のとおり、**アドイン マネージャー**からインストールしてください。

## 最初に必要なもの {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install)。アドインは `PATH` と通常のインストール フォルダーで `gcloud` を探します。
- サービスの一覧表示やデプロイには、課金を有効にした Google Cloud プロジェクト。Cloud Run は、無料枠内の利用でも課金サービスです。
- デプロイには、そのプロジェクトで **Cloud Run Admin API** を有効にし、信頼するフォルダーとして開いたプロジェクトが必要です。

## gcloud の場所を OpenDevelop に指定する {#tell-opendevelop-where-gcloud-is}

`gcloud` がアドインの探さない場所にインストールされている場合は、**[ツール] > [オプション] > [ツール] > [Google Cloud]** で指定します。このページには、自動検索で見つかるものが表示されます。それを使う場合はボックスを空のままにします。指定したファイルはそれだけが使われます。存在しない場合、別の `gcloud` を使わずに、Google Cloud ウィンドウにその旨が表示されます。

## サービスを確認する {#look-at-your-services}

OpenDevelop 6.0.2 以前では、このウィンドウを初めて開いたときに古いヒントが表示されることがあります。OpenDevelop 6.0.3 で修正されます。

1. **[ツール] > [Google Cloud...]** を選びます。ウィンドウには、`gcloud` のバージョン、アカウント、プロジェクト、リージョン、Application Default Credentials の有無が表示されます。
2. アカウントがない場合は、**[サインイン (gcloud)...]** を選びます。**[ターミナル]** パッドで `gcloud auth login` を実行し、`gcloud` の求めに従ってブラウザーでサインインします。
3. 一覧には、プロジェクトの Cloud Run サービスが表示されます。1 つを選ぶと、URL、準備状況、最新のリビジョンが表示されます。**[ログ]** で最新のログ行を **[出力]** ウィンドウに出力し、**[URL のコピー]** も使えます。

権限がない、API が有効になっていないなど、`gcloud` がエラーを報告した場合は、ウィンドウの下部にそのメッセージが表示されます。

## プロジェクトをデプロイする {#deploy-a-project}

**[プロジェクト]** パッドでプロジェクトを選び、**[ツール] > [Cloud Run にデプロイ...]** を選びます。アドインはサービス名とリージョンを尋ね、実行する `gcloud run deploy` コマンドそのものを表示し、確認後に **[ターミナル]** パッドで実行します。未認証の要求を許可するかなど、`gcloud` 自身の質問にはそこで答えてください。アドインは結果を確認しません。実行後に Google Cloud ウィンドウで **[最新の情報に更新]** を選んでください。

Cloud Run が指定するポートで待ち受ける ASP.NET Core の最小 API 向けの、**Cloud Run Web** プロジェクト テンプレートもあります。

## 試した内容 {#what-was-tried}

ウィンドウ、サービス一覧、ログ、エラー行は、固定の応答を返す `gcloud` の代役を使い、macOS 上の OpenDevelop 6.0 で試しました。`gcloud` 596.0.0 の実際の出力の解析は、プロジェクトにサインインした本物の `gcloud` で確認し、実在の Cloud Run サービスを同じコマンドで一覧表示してログを読みました。IDE からの Google Cloud への **[Cloud Run にデプロイ...]** は実行していません。Windows と Linux は試していません。
