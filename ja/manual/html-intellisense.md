# HTML の IntelliSense

OpenDevelop は、設定なしで HTML ファイルを開いて色を付けます。入力候補、ホバー、エラー、書式設定、アウトラインには、OpenDevelop がインストールしない次の 2 つが必要です。

1. [Node.js](https://nodejs.org)。
2. HTML 言語サーバーを含む npm パッケージ `vscode-langservers-extracted`。

Razor ファイルは、HTML の部分に同じサーバーを使います。C# のサポートはこれなしでも動作します。

## インストール {#install}

Node.js をインストールしてから、次を実行します。

```bash
npm install --global vscode-langservers-extracted
```

OpenDevelop を再起動します。OpenDevelop は起動時に両方を探します。

## 見つからない場合 {#if-it-is-not-found}

デスクトップから起動したプログラムの `PATH` は、ターミナルのものと異なる場合があります。たとえば `nvm` を使っていると起こります。`node` が動くターミナルから OpenDevelop を起動するか、起動前にサーバーを自分で指定してください。

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Windows では、変数に `vscode-html-language-server.cmd` の完全パスを設定します。`OD_NODE_BIN` は同じ方法で Node.js のプログラムを指定します。

OpenDevelop のログには、何が足りないかが出ます。`NodeMissing` は Node.js が、`LanguageServerMissing` はパッケージが見つからないことを示します。
