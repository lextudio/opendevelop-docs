# 額外的增益集（預覽）

[lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 存放庫發行 OpenDevelop 套件中沒有附帶的增益集。需要時從**增益集管理器**安裝。

> **較不穩定，支援較少。** 這些增益集比 OpenDevelop 隨附的增益集較不穩定，獲得的支援也較少。請預期有缺少的部分、未翻譯的標籤，以及不是在每個平台上都能運作的功能。請在 [OpenDevelop issues](https://github.com/lextudio/OpenDevelop/issues) 回報問題。

## 安裝 {#install-them}

OpenDevelop 6.0 一開始就信任 `lextudio/opendevelop-addins`。它的增益集列在**工具 > 增益集管理器**的**可用**之下。它們以該存放庫 GitHub 發行版本中的 `.odaddin` 檔案提供。

1. 開啟**工具 > 增益集管理器**。
2. 在**可用**中選取增益集並選擇**安裝**。不會出現確認對話方塊。
3. 重新啟動 OpenDevelop。增益集在重新啟動後載入。

管理器提供存放庫的最新發行版本，包括發行前版本。在 OpenDevelop 6.0 RC2 中它安裝了發行版本 `v6.0.0-rc2.3`。Hex Editor 是用該版本試過的。`v6.0.0-rc2.1` 變更過的其他增益集用 `v6.0.0-rc2.1` 試過，其餘的用 `v6.0.0-rc2` 試過。

`v6.0.0-rc9` 版本的增益集是為 OpenDevelop 6.0.0 RC9 製作的。OpenDevelop 的開發者在 RC9 的增益集管理員中安裝了其中支援 macOS 的 18 個增益集。沒有在 Windows 和 Linux 上試過。為更早候選版本製作的增益集可能無法使用。新版本會在 RC12 發行之後提供，其中包括 Windows 上的 C++ 專案。

不支援你系統的增益集不會安裝。在 macOS 上，**C++ Binding** 顯示 "Cpp Binding cannot be installed here: it supports only windows, and this is macos."。**File Type Registerer** 在 macOS 上也不會安裝。

其他 18 個增益集的下載大小合計約 216 MB，其中 Stride Game Studio 就占 164 MB。

## 增益集清單 {#the-addins}

備註說明的是在 macOS（Apple 晶片）上搭配 OpenDevelop 6.0 RC2 的情況。沒有試過 Windows 和 Linux。

| 增益集 | 功能 | 在哪裡找到 | 在 macOS 上的情況 |
|---|---|---|---|
| HTTP Client | 從 `.http` 檔案傳送要求 | **工具 > Send HTTP Request** | 可用 |
| Resource Editor | 編輯 `.resx` 檔案 | 開啟 `.resx` 檔案 | 可用 |
| 規則運算式工具包 | 測試規則運算式 | **工具 > 規則運算式工具包** | 可用 |
| Hex Editor | 以十六進位顯示二進位檔案 | 開啟二進位檔案 | 可用 |
| Workflow Designer | 設計 Windows Workflow Foundation（CoreWF）活動 | 開啟工作流程 `.xaml` 檔案 | 可用 |
| MewUI Designer | 設計 Aprillz.MewUI 視窗 | 開啟 `.mxaml` 檔案 | 可用 |
| 類別圖 | 繪製專案的型別 | 專案快顯功能表中的**類別圖** | 可用，但有缺漏 |
| 分析工具 | 記錄 CPU 和配置的分析資料 | **分析 > 分析工具** | 可用，但有缺漏 |
| 程式碼覆寫率 | 顯示測試執行過哪些程式碼 | **分析 > 測試 > 執行所有程式碼覆寫率測試** | 可用，但有缺漏 |
| Container Manager | 列出容器和映像 | **檢視 > Containers** | 部分可用 |
| [Google Cloud](google-cloud.md) | 顯示 `gcloud`、Cloud Run 服務和記錄，並部署到 Cloud Run | **工具 > Google Cloud...** | 可開啟（尚未發行） |
| [AWS Lambda](aws-lambda.md) | 顯示 `aws`、Lambda 函式和記錄，並部署到 Lambda | **工具 > AWS Lambda...** | 可開啟（尚未發行） |
| [Azure Functions](azure-functions.md) | 在本機建立並執行 Azure Functions 專案 | **工具 > Azure Functions...** | 可開啟（尚未發行） |
| [Aspire](aspire.md) | 建立 Aspire 應用程式、執行 AppHost 並附加偵錯工具 | **工具 > Aspire...** | 可用，但有缺漏（尚未發行） |
| 資料庫總管 | 瀏覽資料庫連線 | **檢視 > 資料庫總管** | 窗格可開啟 |
| Code Quality | 顯示組件的相依性矩陣 | **分析 > 分析程式碼品質** | 可開啟 |
| 圖示編輯器 | 編輯 `.ico` 檔案 | 開啟 `.ico` 檔案 | 無法運作 |
| AddIn Scout | 瀏覽已載入的增益集樹狀結構 | **工具 > AddIn Scout** | 缺少文字 |
| File Type Registerer | 註冊 OpenDevelop 檔案類型 | **工具 > 選項 > 一般 > 檔案格式關聯** | 僅限 Windows |
| Reporting | 設計報表 | 開啟 `.srd` 檔案 | 能開啟和關閉（RC9）。刪除後復原不起作用 |
| [Stride Game Studio](#stride-game-studio) | 裝載 Stride 資產和場景編輯器 | 開啟 Stride 遊戲的 `.sdpkg` 檔案 | 可用，但有缺漏（RC9） |
| C++ Binding | C++ 專案支援 | | 僅限 Windows |

## 各增益集的備註 {#notes-per-addin}

### HTTP Client {#http-client}

`.http` 檔案會有語法上色。把游標放在某個要求上，選擇**工具 > Send HTTP Request**。回應會在新文件中開啟，包含狀態行、標頭和本文。

它和 ASP.NET Core 專案搭配得很好。`webapi` 範本會建立含有 `GET {{Api_HostAddress}}/weatherforecast/` 要求的 `Api.http`：

1. 用**不以偵錯執行專案**執行專案。「輸出」視窗顯示位址，例如 `Now listening on: http://localhost:5104`。`Api.http` 頂端的 `@Api_HostAddress` 是同一個位址。
2. 把游標放在 `GET` 行上並傳送。回應顯示 `HTTP/1.1 200 OK` 和 JSON 格式的預報。

回應文件以未修改的狀態開啟，所以**全部儲存**和建置不會要求你儲存它。

失敗的要求會顯示錯誤視窗和原因，例如 "Request failed: Connection refused (127.0.0.1:18766)"。選擇**繼續**即可關閉。

### Resource Editor {#resource-editor}

它顯示每個資源的**名稱**、**型別**、**內容**和**註解**，並有一個**篩選**方塊。

### Hex Editor {#hex-editor}

它顯示位移、位元組和文字，每列 16 個位元組，欄標籤為 `0` 到 `F`。編輯器較窄時，水平捲軸會移動位元組和文字，位移欄則固定不動。

文字欄為每個位元組顯示一個字元：可列印的 ASCII 字元照原樣顯示，其他位元組顯示為點。

在任一欄中拖曳可選取位元組。選取範圍在該欄中醒目提示，在另一欄中加上外框。按一下某個位元組會把游標放在上面，另一欄中對應的位元組會以點線框標示。捲動檢視時兩者都有效。沒有試過複製位元組。

### Workflow Designer 與 MewUI Designer {#workflow-designer-and-mewui-designer}

兩者開啟時都並排顯示**設計**和原始碼檢視，以及一個工具箱。

- **Workflow Designer：** 工具箱列出 60 個活動，狀態列回報工作流程中的活動數目。
- **MewUI Designer：** 預覽會繪製視窗。

### Stride Game Studio {#stride-game-studio}

OpenDevelop 的開發者在 macOS 上用 `v6.0.0-rc9` 版本開啟過場景。同一時間只能開啟一個 Stride 遊戲。

用舊版 Stride 製作的遊戲需要升級，例如從 4.3 升級到 4.4。OpenDevelop 會先詢問，並列出要變更的內容：

- **Skip**（略過）：什麼也不變更，遊戲不會開啟。
- **Upgrade**（升級）：修改專案並開啟遊戲。原來的專案檔保存在遊戲旁邊名為 `.stride-backup-` 加時間的資料夾中。

升級可能會損壞資產，所以請先提交或複製遊戲。在這個版本中，選擇 **Skip** 之後請重新啟動 OpenDevelop：在此之前任何 Stride 遊戲都無法開啟，儘管提示說可以關閉檔案再重新開啟。

我在搭載 Apple 晶片的 macOS 上，用 OpenDevelop 6.0.0 RC9 和一個沒有資產的小遊戲試過這兩種回答。在 `v6.0.0-rc9` 之前的版本中，升級不會詢問，直接進行。

### Class Diagram {#class-diagram}

在**專案**窗格中專案的快顯功能表裡選擇**類別圖**。它會建立 `<project>.cd` 並繪製專案的型別。狀態列會計算型別及其關係的數目。

`record` 在主要建構函式中宣告的屬性不會顯示。只會出現 record 主體中的屬性。

### Profiler {#profiler}

**分析 > 分析工具 > 分析目前專案（CPU）**會啟動啟動專案，並顯示一個小視窗 "Collecting samples..."。使用程式後，選擇**停止並顯示報告**。報告以 `cpu.nettrace` 開啟，包含時間軸和**呼叫樹**。它的檔案保存在方案的 `.od/profiling` 資料夾中。

對 ASP.NET Core 專案而言，呼叫樹的大部分是 `dotnet run` 處理序（`Microsoft.DotNet.Cli...`），而不是 Web 應用程式。沒有用主控台或桌面專案試過分析工具。

### Code Coverage {#code-coverage}

**分析 > 測試 > 執行所有程式碼覆寫率測試**會建置測試、用 AltCover 執行它們，並開啟**程式碼覆寫率**窗格。

用 `xunit` 範本建立的 xUnit 專案中，窗格列出了測試框架的組件（`xunit.core`、`Microsoft.TestPlatform...`），並回報它們的程式碼沒有任何一處被造訪。該範本沒有受測專案。沒有試過對另一個受測專案做覆寫率分析。

### Container Manager {#container-manager}

**Containers** 窗格找到了 Apple 的 `container` 命令列工具，並顯示它的版本和計數，例如 "1 containers (1 running), 8 images"。清單本身保持空白。沒有試過**工具 > Container Manager...**。

此增益集也會為 Dockerfile 上色。這尚未發行；請見 [Dockerfile 醒目提示與程式碼完成](dockerfile.md)。

**在容器中偵錯 .NET 專案。**這也尚未發行，我沒有試過。專案的目標必須是 .NET 10 或更新版本。

- 專案快顯功能表中的 **Add Container Launch Profile** 會寫入一個帶有 `"commandName": "Docker"` 的啟動設定檔。使用它時，F5 在一個新的 Linux 容器中偵錯專案，Ctrl+F5 在其中執行專案。程式結束後容器會被移除。
- 容器清單中的 **Attach Debugger** 把偵錯工具附加到執行中容器裡的 .NET 程式。
- C# [熱重新載入](debugging.md#change-code-while-it-runs)可以在容器中使用。以 F5 啟動時不需要額外設定。使用 **Attach Debugger** 時，容器啟動時必須帶有 `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`，而且執行的必須是專案輸出資料夾中的同一次建置。否則**偵錯**輸出中會有一行以 "No Hot Reload:" 開頭的文字說明原因，偵錯本身不受影響。
- 剛開啟專案時，它的參考還在載入。這時 OpenDevelop 可能會提示你稍後再套用一次修改。

熱重新載入是在 Apple 晶片的 macOS 上，用 Apple 的 `container` 和一個 .NET 10 主控台應用程式測試的。Web 專案、Docker、Podman、Windows 和 Linux 沒有測試過。

### Database Explorer {#database-explorer-and-chat}

窗格顯示**新增連線...** 和一個**資料庫**節點。沒有試過任何連線。

從 6.0.0 RC5 起，[Chat](chat.md) 是 OpenDevelop 的一部分，不再是需要安裝的增益集。

### Code Quality {#code-quality}

它會開啟 **Code Quality Analyzer**，包含**相依性矩陣**索引標籤、**新增組件**和**新增目前專案組件**按鈕，以及 "Please select an assembly"。沒有試過載入組件。

### Regular Expressions Toolkit {#regular-expressions-toolkit}

它以文件索引標籤開啟。在 **Regex** 中輸入樣式，在下方方塊中輸入一些文字，然後選擇**尋找**。比對結果會列出它們的**值**、**索引**、**結束**、**長度**和**群組**。只試過**尋找**。

### AddIn Scout {#addin-scout}

索引標籤開啟時左側是樹狀結構，右側是詳細資料，但在 macOS 上樹狀項目和標籤沒有文字，所以無法使用。

### 無法運作的增益集 {#addins-that-did-not-work}

- **圖示編輯器：** 舊的 16 色圖示會失敗並顯示 "Value does not fall within the expected range."。32 位元圖示可開啟並列出尺寸，但預覽是空白的。

### StyleCop 規則 {#stylecop}

用 StyleCop 檢查程式碼的 Source Analysis 增益集在 6.0.0 RC12 中移除，也不再需要它：為 C# 專案[加入 NuGet 套件](packages.md#add-a-package) `StyleCop.Analyzers` 即可。建置時，編譯器會以警告的形式回報這些規則，編號類似 SA1300。我在 macOS 上用一個小的主控台專案和 `dotnet build` 試過這個套件的 1.2.0-beta.556 版，沒有在 IDE 中試過。

## 移除增益集 {#remove-an-addin}

在**已安裝**中選取它，選擇**解除安裝**或**停用**，然後重新啟動。請見[增益集](addins.md)。
