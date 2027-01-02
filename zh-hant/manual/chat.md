# Chat 與 AI 程式碼完成

Chat 視窗是 OpenDevelop 的一部分。它不附帶 AI 模型。它搭配 Codex、Claude Code 和 OpenCode 命令列工具使用，你需要自行安裝並登入。增益集 [Copilot CLI for Chat](#github-copilot) 會加入 GitHub Copilot。你傳送的內容及其周圍的程式碼，會依你所用工具的條款傳送到該工具的服務。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[設定聊天](walkthroughs/set-up-chat.md)。
<!-- /walkthroughs -->

## Chat {#chat}

用**檢視 > 聊天**開啟。你可以選擇模型，並在模型支援時選擇其推理強度和快速模式。代理程式工作時你可以再傳送訊息：它可以引導回覆、排入佇列等候，或停止回覆並立即送出。

代理程式可以讀取 IDE 掌握的資訊：開啟的文件（包括尚未儲存的修改）、**錯誤清單**、方案、已暫停程式的呼叫堆疊和變數，以及最近一次的測試結果。它們不能透過這種方式啟動建置或測試。代理程式讀取的內容和你的訊息一樣，會傳送到該工具的服務。

你也可以在**工具 > 選項 > 工具 > MCP 伺服器**中加入自己的 MCP 伺服器，設定一次，所有代理程式都能使用。開啟的方案資料夾中的 `.mcp.json` 檔案，在你[信任該資料夾](workspace-trust.md)後會加入其中的伺服器。我沒有試過。

## GitHub Copilot {#github-copilot}

來自[額外的增益集](extra-addins.md)的增益集 **Copilot CLI for Chat** 會將 GitHub Copilot CLI 加入 Chat 視窗的代理程式清單。使用 `npm install -g @github/copilot` 安裝 Copilot CLI 1.0 或更新版本，並以 `copilot login` 登入。如果 OpenDevelop 找不到它，請將變數 `OD_COPILOT_BIN` 設為它的完整路徑。開發者在 Ubuntu 上的 OpenDevelop 6.0.2 中安裝了這個增益集，並在代理程式清單中看到 Copilot CLI，標示為未安裝。沒有試過與它對話。

## AI 程式碼完成 {#ai-code-completion}

你在 Chat 中選的代理程式可以在游標處建議程式碼。按 **Alt+\\** 要求建議，按 **Tab** 接受。輸入時的自動建議預設為關閉。要使用其他代理程式或模型做程式碼完成，請開啟**工具 > 選項 > 文字編輯器 > AI 完成**。

## 試過哪些 {#what-was-tried}

在 Apple 晶片的 macOS 上，使用 6.0.0 的測試版，透過 IDE 的自動化：**檢視 > 聊天**存在，C# 檔案的編輯器提供 Chat 的完成來源。我沒有傳送訊息或要求建議，所以本頁其他內容都來自版本資訊。沒有試過 Windows 和 Linux。
