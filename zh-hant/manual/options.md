# 「選項」視窗

**工具 > 選項**會開啟包含 OpenDevelop 各項設定的視窗。左側的樹狀清單列出各頁面並依類別分組，你選取的頁面顯示在右側。本手冊中的**工具 > 選項 > 文字編輯器 > 一般**意思是：開啟視窗，選取**文字編輯器**，再選取**一般**。

你看得到哪些頁面，取決於你的系統和所安裝的[增益集](addins.md)。例如**在 macOS 上**只在 macOS 上出現。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[認識 OpenDevelop](walkthroughs/know-the-ide.md)。
<!-- /walkthroughs -->

## 一般 {#general}

| 頁面 | 設定內容 |
|---|---|
| **使用者介面語言(UI)** | 功能表和視窗的語言。自 6.0.1 起，清單中的每種語言都以自己的名稱顯示。從 6.0.2 起，[功能表列中的按鈕](installation.md#language-of-the-ide) 提供相同的選擇。 |
| **外觀** | 視覺樣式、狀態列和工具列，以及文件索引標籤的位置。 |
| **IDE 主題** | 視窗的淺色、深色或藍色主題。請見[字型、色彩與主題](appearance.md)。 |
| **鍵盤** | 快速鍵，以及自 6.0.1 起的鍵盤配置。請見[鍵盤快速鍵](shortcuts.md)。 |
| **專案和方案** | 專案的建置方式。請見[建置](building.md#build-options)。 |
| **.NET SDK** | 用來建置、偵錯和測試專案的 SDK。請見[安裝 OpenDevelop](installation.md#choose-the-net-sdk)。 |
| **讀取/儲存** | 使用者資料的載入、偵測 IDE 外部所做的變更、預設的檔案編碼，以及刪除的檔案是否放入[資源回收筒](projects.md#delete)。 |
| **輸出視窗** | **輸出**面板的格式、自動換行和字型。 |
| **工作清單** | **工作清單**面板收集的註解標記。 |
| **更新** | 檢查新版本。請見[安裝 OpenDevelop](installation.md#updates)。 |

新的**使用者介面語言(UI)** 不必重新啟動就會套用到功能表列、面板標題、狀態列、組件瀏覽器和**聊天**面板。我在 macOS 上切換過英文、簡體中文和日文。少數文字要到重新啟動後才會更換語言，例如狀態列中已經顯示的受限模式訊息，以及**單元測試**面板中的總計。

**在 macOS 上**和**終端機**的說明在[字型、色彩與主題](appearance.md)。這個類別還有**預覽功能**。

## 程式碼編寫 {#coding}

**程式碼建置**、**編輯標準檔頭**和**程式碼範本**。範本的說明在[編輯程式碼](editor.md#code-templates)。

## 文字編輯器 {#text-editor}

**程式碼完成**、**一般**、**標記和標尺**和**行為**的說明在[編輯程式碼](editor.md#display-options)。**語法主題**和**醒目提示**的說明在[字型、色彩與主題](appearance.md)。這個類別還有**字型和色彩**、**XML選項**、**XML 結構描述**和 **WPF 編輯器**。

## 工具 {#tools}

**iOS 簽署**、**Android 簽署**和 **Windows 簽署**保存你的團隊、金鑰和憑證。請見[發佈程式](publishing.md#signing)和[簽署 iOS 應用程式](ios-apps.md#sign-the-app)。

**外部工具**列出你從 OpenDevelop 啟動的程式。**服務參考**設定用來建立服務參考的工具路徑。**單元測試**包含[「單元測試」面板](unit-testing.md)的選項。

## 套件管理 {#package-management}

**一般**和**套件來源**。請見[建置](building.md#packages)。

## 增益集 {#addins}

**一般**和**受信任的存放庫**。請見[增益集](addins.md)。

## 偵錯 {#debugging}

**一般**可以在每次儲存時套用熱重新載入變更；請見[偵錯](debugging.md#change-code-while-it-runs)。這個類別還有**符號**。

## 設計工具與版本控制 {#designers-and-version-control}

**Windows Forms設計工具**包含**一般**、**格線選項**和**當地語系化模型**頁面。**設計工具畫布**是 WPF 設計工具的選項，**Git AddIn** 是 Git 命令的選項。請見[視覺化設計工具](designers.md)和 [Git](git.md)。
