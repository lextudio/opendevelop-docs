# Google Cloud

Google Cloud 增益集會顯示 Google Cloud 命令列工具（`gcloud`）的狀態，列出你的 Cloud Run 服務及其記錄，並把專案部署到 Cloud Run。它是 `gcloud` 的前端：本身不包含 `gcloud`，也絕不會要求或儲存密碼或權杖。

> **全新的預覽版。**這個增益集包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 發行版本中，適用於 OpenDevelop 6.0.0 及更新版本。請依照[額外的增益集](extra-addins.md)的說明，從**增益集管理器**安裝。

## 事前準備 {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install)。增益集會在 `PATH` 和常見的安裝資料夾中尋找 `gcloud`。
- 已啟用帳單功能的 Google Cloud 專案，用來列出或部署服務。即使用量仍在免費額度內，Cloud Run 仍是計費服務。
- 若要部署：該專案中需啟用 **Cloud Run Admin API**，而且你開啟的專案資料夾必須是受信任的資料夾。

## 告訴 OpenDevelop gcloud 在哪裡 {#tell-opendevelop-where-gcloud-is}

如果 `gcloud` 安裝在增益集不會搜尋的位置，請在**工具 > 選項 > 工具 > Google Cloud** 中選擇它。該頁會顯示自動搜尋找到的結果。把欄位留空即使用該結果。你指定的檔案是唯一使用的對象：如果它不存在，Google Cloud 視窗會如實告知，而不會改用其他 `gcloud`。

## 查看你的服務 {#look-at-your-services}

在 OpenDevelop 6.0.2 及更早版本中，第一次開啟該視窗時可能顯示舊的提示。OpenDevelop 6.0.3 修正了這個問題。

1. 選擇**工具 > Google Cloud...**。視窗會顯示 `gcloud` 版本、帳戶、專案、區域，以及是否存在應用程式預設憑證（Application Default Credentials）。
2. 如果沒有帳戶，選擇 **Sign In (gcloud)...**。它會在**終端機**面板中執行 `gcloud auth login`，你依 `gcloud` 的要求在瀏覽器中登入。
3. 清單顯示該專案的 Cloud Run 服務。選取其中一個可查看其 URL、就緒狀態和最新修訂版本；用 **Logs** 在**輸出**視窗中列出最新的記錄行，或用 **Copy URL** 複製網址。

當 `gcloud` 回報錯誤時，例如缺少權限或某個 API 未啟用，視窗底部會顯示它的訊息。

## 部署專案 {#deploy-a-project}

在**專案**面板中選取專案，然後選擇**工具 > Deploy to Cloud Run...**。增益集會詢問服務名稱和區域，顯示將執行的完整 `gcloud run deploy` 命令，在你確認後於**終端機**面板中執行。`gcloud` 自己提出的問題請在那裡回答，例如是否允許未經驗證的要求。增益集看不到執行結果：之後請在 Google Cloud 視窗中選擇 **Refresh**。

另外還有 **Cloud Run Web** 專案範本，它是一個監聽 Cloud Run 所提供連接埠的 ASP.NET Core 最小 API。

## 測試過的內容 {#what-was-tried}

視窗、服務清單、記錄和錯誤行，是在 macOS 上的 OpenDevelop 6.0 中，搭配一個回傳固定答案的 `gcloud` 替身測試的。對 `gcloud` 596.0.0 實際輸出的剖析，另外以真正的 `gcloud`（已登入某個專案）做過檢查，並用相同的命令列出了一個真實的 Cloud Run 服務、讀取了它的記錄。**Deploy to Cloud Run...** 沒有從 IDE 實際對 Google Cloud 執行過。Windows 和 Linux 沒有測試過。
