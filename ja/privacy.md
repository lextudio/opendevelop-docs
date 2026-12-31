# プライバシー

このページは、LeXtudio Inc. が運営する Web サイト [opendevelop.net](https://opendevelop.net) についてのものです。インストールして使う OpenDevelop プログラムについてではありません。最終更新日は 2026 年 12 月 26 日です。

## Google Analytics は、同意した場合のみ {#google-analytics-only-if-you-accept}

どのページが読まれているかを知り、改善に役立てたいと考えています。サイトは、そのために Google Tag Manager 経由で Google Analytics を使いますが、**許可** を選んだ後だけです。それ以前と、**拒否** を選んだ場合は、ブラウザーはこのサイトのために Google に接続せず、サイトは Cookie を設定しません。

許可した場合:

- Google は、開いたページ、スクロールした範囲、選んだリンクとダウンロードを、ブラウザーとデバイスの種類、おおよその位置、IP アドレスとともに受け取ります。
- ブラウザーは、Cookie `_ga` と `_ga_4NTTFFSEWG` を最大 2 年間保存します。同じブラウザーの訪問をまとめて識別します。
- Google は、米国やその他の国でデータを処理することがあります。[Google によるこのデータの使い方](https://policies.google.com/technologies/partner-sites)を参照してください。

私たちが見るのは統計であり、あなたの名前ではありません。

## 選択を変更する {#change-your-choice}

選択はいつでも変更できます: <CookieSettings />。許可した後で **拒否** を選ぶと、サイトは Google Analytics を停止し、その Cookie を削除します。

ブラウザーは選択をローカル ストレージに記憶します。私たちには送られません。ブラウザーでこのサイトのデータを削除すると、サイトは再び尋ねます。

## Cloudflare {#cloudflare}

このサイトは Cloudflare が配信します。すべての Web サーバーと同様に、IP アドレスと要求したページのアドレスを受け取ります。[Cloudflare のプライバシー ポリシー](https://www.cloudflare.com/privacypolicy/)を参照してください。

## ブラウザーの OpenDevelop {#opendevelop-in-the-browser}

Web 版は、[ide.opendevelop.net](https://ide.opendevelop.net/) でブラウザー上で動きます。IDE はブラウザー内で動作し、コードを私たちに送りません。GitHub で Git を使う場合だけ、クローンや push する内容が私たちのサーバーを通過します。この節は、そのアドレスのみについてのものです。[他の人のサーバー](manual/web-server.md)で Web 版を使う場合は、運営者に確認してください。

- ファイル、設定、復元したパッケージは、このブラウザーの、そのアドレス用のストレージに保存されます。コンピューターのフォルダーを開くと、ブラウザーの確認の後、OpenDevelop はその中のファイルを読み取り、変更します。
- 保存していない変更があるドキュメントは、ブラウザーが、開いているソリューションとファイルの名前、カーソルの位置とともに、同じストレージにテキストのコピーを保持します。コピーは、ドキュメントを保存するか閉じると消えます。クラッシュ後に戻せなかったテキストは、削除するまで残ります。
- このサイトと同様に、Cloudflare がページを配信します。
- クローン、pull、push を行うと、ブラウザーは Git の要求を ide.opendevelop.net に送り、そこで Cloudflare 上で動く小さなプログラムが GitHub に中継します。GitHub は他のサイトのページに直接応答しないためです。リポジトリの名前、内容、サインインは、そのプログラムを通過します。プログラム自体には、それらを保存したり記録したりするコードはありません。ただし Cloudflare 上で動くため、Cloudflare は、IP アドレスとリポジトリ名を含む要求のログを保持することがあります。[Cloudflare のプライバシー ポリシー](https://www.cloudflare.com/privacypolicy/)を参照してください。[そのコード](https://github.com/lextudio/opendevelop-web/blob/master/server.js)は読めます。
- サインインは、GitHub 自身のページで、GitHub App **OpenDevelop Web** を使って行うため、私たちがパスワードを取得することはありません。GitHub は、長くても 8 時間のキーをページに渡します。キーはページのメモリにだけあり、ページを閉じるか再読み込みすると消えます。GitHub の設定で、いつでも権限を取り消せます。[GitHub のプライバシーに関する声明](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement)を参照してください。
- サインイン後、ブラウザーは、名前、画像、リポジトリの一覧を GitHub から直接取得します。
- Git を使わなければ、サインインは不要で、これらは何も起きません。
- パッケージの復元や検索を行うと、ブラウザーは nuget.org と追加した他のパッケージ ソースに接続します。それらは、IP アドレスとパッケージ名を受け取ります。nuget.org については [Microsoft のプライバシーに関する声明](https://go.microsoft.com/fwlink/?LinkId=521839)を参照してください。
- 実行するプログラムは、自身で他のサーバーに接続できます。
- Web 版には Google Analytics はありません。opendevelop.net で許可した場合、ブラウザーは 2 つの Cookie を ide.opendevelop.net にも送りますが、そこでは使いません。

すべてを削除するには、ブラウザーで ide.opendevelop.net のデータを削除します。コンピューターのフォルダー内のファイルは残ります。

## お問い合わせ {#questions}

[lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) で issue を作成してください。issue は公開されるため、個人情報は書かないでください。
