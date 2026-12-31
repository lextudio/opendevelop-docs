---
description: 独自のアドレスから OpenDevelop の Web 版を配信します。Cloudflare へのデプロイ方法、他のサーバーが送る必要があるもの、更新方法を説明します。
---

# 自分のサーバーに Web 版を置く

[ide.opendevelop.net](web.md) は、私たちが新しいバージョンを公開したときに更新されます。変更の時期を自分で決めるには、独自のアドレスから Web 版を配信します。Web 版は、リポジトリ [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web) にある、完成したファイルのフォルダーです。IDE は訪問者のブラウザーで動くため、サーバーには .NET もデータベースも不要です。[Git](web.md#git) だけはサーバー上の小さなプログラムが必要で、Cloudflare 向けに用意されています。

## 最初にアドレスを選ぶ {#choose-the-address-first}

- `ide.example.com` のような専用のホスト名を使い、ファイルをそのルートに置きます。ユーザーが実行するプログラムは IDE と同じアドレスになるため、別のサイトをそこに置かないでください。
- 他の人が使う前に、最終的な名前を選んでください。ブラウザーはユーザーのプロジェクトと設定を 1 つのアドレスに対して保持するため、別のアドレスには移りません。
- ブラウザーが信頼する証明書を使った HTTPS が必要です。自分のコンピューターで試すための `http://localhost` だけは、証明書なしで動きます。

## Cloudflare にデプロイする {#deploy-to-cloudflare}

1. リポジトリをフォークします。
2. `wrangler.jsonc` で、`routes` を自分のアドレスに変更するか、削除して Cloudflare が割り当てるアドレスを使います。
3. Cloudflare のダッシュボードで、リポジトリから Worker を作成します。名前は `opendevelop-web`、ビルド コマンドはなし、デプロイ コマンドは `npx wrangler deploy` です。

以後、push のたびに `site` フォルダーがデプロイされます。Node.js 22 以降のコンピューターからデプロイすることもできます。

```bash
npm install
npx wrangler login
npm run deploy
```

Rocket Loader や Email Address Obfuscation など、途中でファイルを変更する機能はオフにします。

### Git と GitHub へのサインイン {#github-app}

リポジトリの `server.js` は、Git の要求を GitHub に中継し、`/open/` で始まるアドレスに応答します。`wrangler.jsonc` の `GITHUB_APP_ID` と `GITHUB_APP_NAME` は ide.opendevelop.net のアプリを指定しており、あなたのアドレスでは使えません。次のいずれかを選びます。

- **サインインなし:** 2 つの値を削除します。その場合、サイトを開ける人は誰でも、サイト経由で公開リポジトリをクローンできます。非公開リポジトリと `git push` は使えません。
- **独自のアプリ:** 全員がサインインする必要があり、非公開リポジトリと `git push` が使えます。
  1. コールバック アドレス `https://<your address>/github/signed-in` と、リポジトリの権限 **Contents: Read and write** を指定して、[GitHub App を登録](https://github.com/settings/apps/new)します。どのアカウントからもインストールできるようにし、ユーザー トークンの有効期限は有効のままにし、webhook はオフにします。
  2. クライアント ID を `GITHUB_APP_ID` に、公開アドレスの最後の部分を `GITHUB_APP_NAME` に設定します。
  3. アプリのクライアント シークレットを作成し、Cloudflare のダッシュボードで Worker にシークレット `GITHUB_APP_SECRET` として追加します。リポジトリのファイルには絶対に書かないでください。

## 別のサーバーを使う {#use-another-server}

静的ファイル用のサーバーなら、フォルダー `site` を次のヘッダー付きで送れば何でも使えます。ヘッダーはファイル `_headers` にあります。Cloudflare はこれを読みますが、他のほとんどのサーバーは読まないため、サーバーの設定に入力してください。独自の方法で `server.js` を動かさない限り、`/open/` と Git は使えません。

| 対象 | ヘッダー | 理由 |
|---|---|---|
| すべてのファイル | `Cross-Origin-Opener-Policy: same-origin` | ページはワーカーとメモリを共有します |
| すべてのファイル | `Cross-Origin-Embedder-Policy: require-corp` | 同上 |
| `.wasm` ファイル | `Content-Type: application/wasm` | ブラウザーは受信しながらコンパイルします |
| フォルダー `v-...` 内の `parts` | `Content-Encoding: zstd` | これらのファイルはすでに圧縮されています。サーバーは再圧縮してはいけません |
| `index.html` | `Cache-Control: no-cache` | ブラウザーは毎回新しいバージョンを問い合わせます |
| フォルダー `v-...` | `Cache-Control: public, max-age=31536000, immutable` | ファイルは変わりません。新しいバージョンには新しいフォルダーがあります |

存在しないファイルには、最後のヘッダーなしで 404 を返す必要があります。そうしないと、ブラウザーがその応答を保持します。

## 確認する {#check-it}

Chrome か Edge でアドレスを開きます。2 つの `Cross-Origin` ヘッダーがない場合、大きなダウンロードの開始前にページがそれを通知します。次に、[サンプルを試す](web.md#try-a-sample)のようにサンプル `Menu` を開いて Ctrl+F5 を押します。これは、そのとき初めてブラウザーがダウンロードする .NET SDK のテストにもなります。

## 更新する {#update}

リポジトリの新しいコミットをフォークに取り込みます。別のサーバーでは、まず新しい `v-...` フォルダーをコピーし、`index.html` を最後にコピーしてください。そうすれば、ファイルがまだ揃っていないページを取得する人はいません。まだ開いているタブのために、古いフォルダーはしばらく残しておきます。

## あなたの責任 {#what-you-are-responsible-for}

このサーバーはあなたが運用するため、そのログとプライバシー通知はあなたの問題です。Git を使う場合、ユーザーのコードとサインインはサーバーを通過します。このサイトの[プライバシー ページ](../privacy.md#opendevelop-in-the-browser)は ide.opendevelop.net だけのものです。ユーザーのブラウザーは、パッケージの復元時に nuget.org や追加されたパッケージ ソースにも接続します。

サイト内のすべてのものの使用許諾は、フォルダー `licenses` にあります。このフォルダーは残してください。

このページは、リポジトリの README とファイルに基づいています。私自身はコピーをデプロイしていません。
