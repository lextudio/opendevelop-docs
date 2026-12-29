<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 設定聊天

將 Codex、Claude Code 或 OpenCode 連接到「聊天」視窗。

這是 IDE 中的學習導覽**設定聊天**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 安裝命令列工具 {#install}

「聊天」搭配您自行安裝的工具運作，裝一個就夠了。電腦上有 Node.js 後，開啟「終端機」面板並執行您選擇的那一行。

Codex：

```bash
npm install -g @openai/codex
```

Claude Code：

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode：

```bash
npm install -g opencode-ai
```

## 2. 登入 {#sign-in}

在「終端機」面板中執行您所用工具的那一行，並依提示回答問題：

```bash
codex login
claude auth login
opencode auth login
```

您傳送的內容會依該工具的條款傳到它的服務。

## 3. 在聊天中選擇工具 {#open}

開啟「聊天」視窗，在代理清單中選擇您的工具。如果顯示「未安裝」，請重新啟動 OpenDevelop，讓它找到新工具。

IDE 中的按鈕：**開啟聊天**

## 4. 提出問題 {#ask}

開啟一個方案，輸入「這個專案是做什麼的？」之類的問題，然後按 Ctrl+Enter。如果代理要變更檔案或執行命令，可能會要求您的許可。

## 5. 讓它完成您的程式碼 {#complete}

在編輯器中按 Alt+\\ 要求建議，按 Tab 接受。此功能使用的代理和模型在「工具 > 選項 > 文字編輯器 > AI 完成」中設定。

## 更多內容 {#read-more}

- [Chat 與 AI 程式碼完成](../chat.md)
