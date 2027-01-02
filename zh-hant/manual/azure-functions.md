# Azure Functions

Azure Functions 增益集使用 Azure Functions Core Tools（`func`）建立 Azure Functions 專案、新增函式、在你的電腦上執行它們，並啟動 Azurite 儲存體模擬器。一切都在本機執行：不需要 Azure 帳戶，也不會部署任何東西到 Azure。

> **全新的預覽版。**這個增益集包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 發行版本中，適用於 OpenDevelop 6.0.0 及更新版本。請依照[額外的增益集](extra-addins.md)的說明，從**增益集管理器**安裝。

## 事前準備 {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) 第 4 版。增益集以隔離工作者模型建立 .NET 8、.NET 9 或 .NET 10 的專案。
- 對應你所選架構的 [.NET SDK](dotnet-sdks.md)。
- 要執行計時器、佇列和 Blob 函式（它們需要儲存體連線），需要 [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite)，例如用 `npm install -g azurite` 安裝。HTTP 函式不需要。

## 告訴 OpenDevelop 工具在哪裡 {#tell-opendevelop-where-the-tools-are}

如果 `func` 或 Azurite 安裝在增益集不會搜尋的位置，請在**工具 > 選項 > 工具 > Azure Functions** 中指定。每個欄位會顯示自動搜尋找到的結果；留空即使用該結果。你指定的檔案是唯一使用的對象：如果它不存在，Azure Functions 視窗會如實告知。

## 建立專案 {#create-a-project}

1. 選擇**工具 > Azure Functions...**。狀態列會顯示 `func`、.NET SDK 和 Azurite 中找到了哪些。
2. 選擇 **New Project...** 並填寫表單：要在哪個資料夾建立專案（用 **Browse...** 選取）、專案名稱、目標架構（`net8.0`、`net9.0` 或 `net10.0`），以及第一個函式的觸發程序範本。選擇 **OK**。
3. 等待。在搭載 Apple 晶片的 Mac 上，實際的 `func init` 和 `func new` 各花了大約 30 秒。完成時，視窗底部那一行會顯示 "Created" 和專案資料夾。
4. 用**檔案 > 開啟 > 方案**開啟新的 `.csproj`。

**New Function...** 會在已開啟方案中含有 `host.json` 的專案裡新增函式。

## 執行 {#run-it}

選擇 **Run (func start)**。它會在**終端機**面板中、於專案資料夾啟動 `func start`，而且需要受信任的資料夾。終端機會列出各函式及其位址；HTTP 函式在 `http://localhost:7071/api/<name>` 回應。

**Start Azurite** 在終端機中執行 Azurite，資料存放在 OpenDevelop 的本機應用程式資料資料夾中。**Use Azurite Storage** 把專案 `local.settings.json` 中的 `AzureWebJobsStorage` 設為 `UseDevelopmentStorage=true`。由 `func init` 建立的專案本來就是這個值，所以這個功能是給指向其他位置的專案用的。

## 測試過的內容 {#what-was-tried}

整個流程是在 macOS 上以 OpenDevelop 6.0、Core Tools 4.17.0 和 .NET 11 SDK，由驅動 IDE 的測試走過一遍：**New Project...** 建立了含 HTTP 函式的 .NET 10 專案，開啟專案後，**New Function...** 加入計時器函式，**Use Azurite Storage** 保留了該設定，**Run (func start)** 在終端機中啟動專案，它在 `http://localhost:7071/api/Function1` 回應 "Welcome to Azure Functions!"。整個過程約三分半鐘。第二次執行搭配 Azurite：建立含計時器函式的專案，用 **Start Azurite** 啟動 Azurite，再執行專案；主控端回報正在執行。第三次執行建立含佇列函式的專案，在它的佇列中放入一則訊息，執行專案後，函式從佇列取走了訊息。沒有 Azurite 時，同類型的專案會在啟動時因連接埠 10000 上的 "Connection refused" 而停止。其他範本只在 IDE 之外手動試過，Windows 和 Linux 沒有測試過。
