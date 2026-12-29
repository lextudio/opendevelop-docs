<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# チャットを設定する

Codex、Claude Code、OpenCode を「チャット」ウィンドウにつなぎます。

これは IDE のチュートリアル**チャットを設定する**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。

## 1. コマンド ライン ツールをインストールする {#install}

「チャット」は自分でインストールしたツールと連携します。1 つあれば十分です。コンピューターに Node.js がある状態で「ターミナル」パッドを開き、使いたいツールの行を実行します。

Codex:

```bash
npm install -g @openai/codex
```

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode:

```bash
npm install -g opencode-ai
```

## 2. サインインする {#sign-in}

「ターミナル」パッドで使うツールの行を実行し、表示される質問に答えます:

```bash
codex login
claude auth login
opencode auth login
```

送信した内容は、そのツールの利用規約に従ってツールのサービスに送られます。

## 3. 「チャット」でツールを選ぶ {#open}

「チャット」ウィンドウを開き、エージェントの一覧でツールを選びます。「未インストール」と表示される場合は、OpenDevelop を再起動すると新しいツールが認識されます。

IDE のボタン: **チャットを開く**

## 4. 質問する {#ask}

ソリューションを開き、「このプロジェクトは何をするものですか？」のような質問を入力して Ctrl+Enter キーを押します。エージェントがファイルの変更やコマンドの実行を行うときは、許可を求めることがあります。

## 5. コードを補完させる {#complete}

エディターで Alt+\\ キーを押すと提案を要求し、Tab キーで受け入れます。これに使うエージェントとモデルは「ツール > オプション > テキスト エディター > AI 補完」で指定します。

## 関連項目 {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
