# Dockerfile の強調表示と入力候補

これは、[追加のアドイン](extra-addins.md)の 1 つである Container Manager アドインの一部で、OpenDevelop 6.0.0 以降が必要です。

OpenDevelop は、アドインだけで Dockerfile に色を付けます。入力候補、ホバー、問題の表示、書式設定、アウトラインには言語サーバーが必要で、OpenDevelop はこれをインストールしません。Docker は不要です。

## 対象のファイル {#which-files}

アドインは、大文字と小文字を区別せず、次の名前を扱います。

- `Dockerfile` と `Dockerfile.*`
- `Containerfile` と `Containerfile.*`
- `*.dockerfile` と `*.containerfile`

拡張子が別の言語に属するファイルは、その言語のままです。`Dockerfile.cs` は C# のファイルです。

## 言語サーバーで得られるもの {#what-the-language-server-gives-you}

言語サーバーがあると、Dockerfile で次のものが使えます。

- **エラー一覧**と波線で表示される問題。テキストを直すと消えます。
- 要求時と入力中の入力候補。
- ホバー。
- 定義へ移動。`COPY --from=build` では、`build` という名前のステージに移動します。
- 継続行を字下げする書式設定。
- セマンティックな色付け。
- **アウトライン** パッド。
- 名前の変更。ステージ名にキャレットを置いて Ctrl+R を押すか、**[検索]** メニューを使います。宣言と、`COPY --from=...` などの使用箇所がまとめて変わります。新しい名前に `-` や `.` を含められるのは、古い名前に含まれる場合だけです。
- クイック修正。キャレット位置の電球は、`from` を大文字にするなど、サーバーの修正を提示します。

このサーバーは提供しないため、参照の検索は使えません。

## 言語サーバーをインストールする {#install-the-language-server}

必要なものは 2 つです。

1. [Node.js](https://nodejs.org)。
2. npm パッケージ `dockerfile-language-server-nodejs`。コマンドは `docker-langserver` です。MIT ライセンスの [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server) です。

Node.js をインストールしてから、次を実行します。

```bash
npm install --global dockerfile-language-server-nodejs
```

その後、任意の Dockerfile を開き直します。OpenDevelop を再起動する必要はありません。

## OpenDevelop が探す場所 {#where-opendevelop-looks}

OpenDevelop は次の順にサーバーを探し、最初に見つかった場所で終了します。

1. 環境変数 `OD_DOCKERFILE_LSP_BIN` (サーバーの完全パスを指定します)。設定されている場合、他は検索しません。
2. `PATH`。
3. macOS と Linux: `/opt/homebrew/bin`、`/usr/local/bin`、`~/.npm-global/bin`、`nvm` の各バージョン。Windows: `%APPDATA%\npm` と `Program Files\nodejs`。

OpenDevelop は、サーバーの隣にある `node` でサーバーを実行します。そのため `nvm` でも動き、ターミナルから OpenDevelop を起動する必要はありません。

## 見つからない場合 {#if-it-is-not-found}

その場合、Dockerfile を開くと、エラーではなくメッセージが**エラー一覧**に追加されます。ソースは **Container Manager** で、Node.js と npm パッケージのどちらがないかが示されます。色付けは引き続き動作します。

メッセージのコンテキスト メニューで **[ヘルプ リンクを開く]** を選ぶと、このページが表示されます。上記のとおり、足りないものをインストールして、Dockerfile を開き直してください。

## 試した内容 {#what-was-tried}

Apple シリコン搭載の macOS で、`PATH` 上の `dockerfile-language-server-nodejs` 0.15.0 を使い、IDE で試しました。`Dockerfile.dev` という名前のファイルも含め、問題の表示、入力候補、ホバー、定義へ移動、書式設定、セマンティックな色付け、**アウトライン** パッドが動作しました。電球はエディターで修正を適用しました。ステージの名前を、宣言と使用箇所で変更できました。この名前の変更は言語サービスを通して行い、名前の変更ダイアログ自体は試していません。サーバーがない場合のメッセージ、そのリンク、再起動せずにサーバーを見つけることは、サーバーの代役を使って試しました。

Linux では、コンテナー内でサーバーの検索のテストだけが合格しました。IDE は試していません。Windows では開発者が色付けを確認しましたが、言語サーバーは誰も試していません。
