# 額外的增益集（預覽）

[lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 存放庫發行 OpenDevelop 套件中沒有附帶的增益集。需要時從**增益集管理器**安裝。

> **較不穩定，支援較少。** 這些增益集比 OpenDevelop 隨附的增益集較不穩定，獲得的支援也較少。請預期有缺少的部分、未翻譯的標籤，以及不是在每個平台上都能運作的功能。請在 [OpenDevelop issues](https://github.com/lextudio/OpenDevelop/issues) 回報問題。

## 安裝 {#install-them}

OpenDevelop 6.0 一開始就信任 `lextudio/opendevelop-addins`。它的增益集列在**工具 > 增益集管理器**的**可用**之下。它們以該存放庫 GitHub 發行版本中的 `.odaddin` 檔案提供。

1. 開啟**工具 > 增益集管理器**。
2. 在**可用**中選取增益集並選擇**安裝**。不會出現確認對話方塊。
3. 重新啟動 OpenDevelop。增益集在重新啟動後載入。

管理器提供存放庫的最新發行版本，包括發行前版本。如果列出的還是舊版本，請選擇**重新整理**：清單可能是上次儲存下來的。

**請先安裝 OpenDevelop 6.0.0 RC12，再安裝 `v6.0.0-rc12` 版本的增益集。** 增益集管理器分不清 6.0.0 的各個候選版本，所以在更早的候選版本中也會列出這些增益集，而它們在那裡可能無法使用。

不支援你系統的增益集不會安裝。在 macOS 上，**C++ Binding** 顯示 "Cpp Binding cannot be installed here: it supports only windows, and this is macos."。**File Type Registerer** 在 macOS 上也不會安裝。

`v6.0.0-rc12` 的 19 個增益集下載大小合計約 123 MB，其中 Stride Game Studio 就占 70 MB。

## 增益集清單 {#the-addins}

除非另有說明，最後一欄是在 macOS（Apple 晶片）上搭配 OpenDevelop 6.0 RC2 的情況。在 Windows 上，開發者在比 RC12 稍新的 IDE 中，用增益集管理器安裝過 `v6.0.0-rc12` 版本的三個增益集：C++ Binding、Reporting 和 Workflow Designer，都能載入。其他增益集是用 RC12 之前不久建置的版本在 RC11 中試的，也都能載入。Linux 上沒有人試過。

| 增益集 | 功能 | 在哪裡找到 | 試用情況 |
|---|---|---|---|
| HTTP Client | 從 `.http` 檔案傳送要求 | **工具 > HTTP Client** | 可用 |
| Resource Editor | 編輯 `.resx` 檔案 | 開啟 `.resx` 檔案 | 可用 |
| 規則運算式工具包 | 測試規則運算式 | **工具 > 規則運算式工具包** | 可用 |
| Hex Editor | 以十六進位顯示二進位檔案 | 開啟二進位檔案 | 可用 |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | 設計 Windows Workflow Foundation（CoreWF）活動 | 開啟工作流程 `.xaml` 檔案 | 可用 |
| MewUI Designer | 設計 Aprillz.MewUI 視窗 | 開啟 `.mxaml` 檔案 | 可用 |
| [GTK Designer](#gtk-designer) | 設計 GTK 4 視窗 | 開啟 GTK 4 的 `.ui` 檔案 | 在 Windows 上可用（RC11） |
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
| 圖示編輯器 | 編輯 `.ico` 檔案 | 開啟 `.ico` 檔案 | 在 Windows 上可用（RC12） |
| AddIn Scout | 瀏覽已載入的增益集樹狀結構 | **工具 > AddIn Scout** | 缺少文字 |
| File Type Registerer | 註冊 OpenDevelop 檔案類型 | **工具 > 選項 > 一般 > 檔案格式關聯** | 僅限 Windows |
| [Reporting](#report-designer) | 設計報表 | 開啟 `.srd` 檔案 | 在 Windows 上可用，但有缺漏（RC12） |
| [Stride Game Studio](#stride-game-studio) | 裝載 Stride 資產和場景編輯器 | 開啟 Stride 遊戲的 `.sdpkg` 檔案 | 可用，但有缺漏（RC9） |
| [C++ Binding](cpp-projects.md) | 開啟和建置 C++ 專案 | 開啟 `.vcxproj` 檔案 | 在 Windows 上可用，但有缺漏（RC12）。僅限 Windows |

## 各增益集的備註 {#notes-per-addin}

### HTTP Client {#http-client}

`.http` 檔案會有語法上色。把游標放在某個要求上，選擇**工具 > HTTP Client > Send HTTP Request**，或使用快顯功能表中的同名命令。回應會在新文件中開啟，包含狀態行、標頭和本文。

從 `v6.0.0-rc12` 版本起，這個增益集的所有命令都在**工具 > HTTP Client** 中。以前它們直接放在**工具**功能表裡。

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

- **Workflow Designer：** 沒有工作流程範本，請開啟現有的工作流程 `.xaml` 檔案。工具箱列出 60 個活動，狀態列回報工作流程中的活動數目。
- **MewUI Designer：** 預覽會繪製視窗。

**找出工作流程中的錯誤。** 選取一個活動，按設計檢視上方的 **Breakpoint** 按鈕（Ctrl+E, B），再按 **Run**。停下之後，用旁邊的按鈕繼續：

| 按鈕 | 作用 | 按鍵 |
|---|---|---|
| **Continue** | 執行到下一個中斷點 | Ctrl+E, D |
| **Step** | 到下一個活動，包括內層的活動 | Ctrl+E, S |
| **Step Over** | 到同一層的下一個活動，內層活動照常執行，但不停下 | |
| **Step Out** | 執行到離開外層的活動為止 | |

從 `v6.0.0-rc12` 版本起，中斷點會在活動執行之前停下，修改工作流程後中斷點仍留在原來的活動上。流程圖中沒有連接的步驟也會顯示出來。開發者在 Windows 上用這個版本試過中斷點和 **Step Over**。其他按鈕和本段其餘內容來自發行說明和原始碼。

工作流程停下時，設計檢視不會自動捲動到目前的活動。設計檢視下方的一行文字會寫出它的名稱。

執行工作流程的引擎來自 Andrei Oros 的 [Rehosted Workflow Designer](/zh-hant/openavalon/showcase#rehosted-workflow-designer)。

### GTK Designer {#gtk-designer}

它為 GTK 4 的 `.ui` 檔案加上**設計**索引標籤。GTK 3 的檔案只在文字編輯器中開啟。電腦上必須裝有 GTK 4。

從 `v6.0.0-rc12` 版本起，在設計工具中重新命名物件時，程式碼中的名稱會一起修改，**復原**會同時還原兩者。開發者在 Windows 上用這個設計工具開啟過一個視窗。我沒有試過。

### 報表設計工具 {#report-designer}

**Reporting** 增益集用來設計報表，也就是 `.srd` 檔案。選擇**檔案 > 新增 > 檔案**並搜尋 `report`，可以建立一個空報表。報表有三個索引標籤：設計、顯示 XML 的 **XmlView**，以及預覽 **WpfPreview**。

從 `v6.0.0-rc12` 版本起，又可以用滑鼠操作了：

- **加入項目：** 從**工具箱**窗格拖到某個區段上，或者在工具箱中選取後在區段上畫出來。可用的有 `Label`、`DataField`、`Line`、`Rectangle`、`Circle`、`GroupHeader`、`DataRow` 和 `Image`。
- **修改項目：** 移動它（也可以移到另一個區段），或拖曳它的控點。拖出一個框可以選取多個項目，**屬性**窗格會顯示它們共有的屬性。
- **其他命令：** 在項目上按右鍵，有**剪下**、**複製**、**貼上**、**刪除**和 **View Code**。在區段的空白處只能**貼上**。區段本身不能刪除。

儲存用 SharpDevelop 4 製作的報表時，這個設計工具不認識的內容會保留下來。

目前還做不到的：

- IDE 不能把報表匯出為 PDF。計劃在下一個增益集版本中提供。
- 不能為圖片選擇檔案，這也在計劃中。如果報表裡已經指定了圖片檔案，它會保留。
- 如果電腦上沒有報表使用的某種字型，儲存時會把另一種字型寫進檔案。
- 文字超過 200 個字元的項目可能無法刪除。
- 焦點在設計檢視中時，按 Ctrl+O（開啟檔案）沒有反應。請先按一下別的窗格。

開發者在 Windows 上用自己建置的 RC12 和這個增益集試過。用正式發行的增益集時，他們試過移動項目、儲存報表和開啟快顯功能表。

### Stride Game Studio {#stride-game-studio}

OpenDevelop 的開發者在 macOS 上用 `v6.0.0-rc9` 版本開啟過場景。同一時間只能開啟一個 Stride 遊戲。

用舊版 Stride 製作的遊戲需要升級，例如從 4.3 升級到 4.4。OpenDevelop 會先詢問，並列出要變更的內容：

- **Skip**（略過）：什麼也不變更，遊戲不會開啟。
- **Upgrade**（升級）：修改專案並開啟遊戲。原來的專案檔保存在遊戲旁邊名為 `.stride-backup-` 加時間的資料夾中。

升級可能會損壞資產，所以請先提交或複製遊戲。在 `v6.0.0-rc9` 中，選擇 **Skip** 之後請重新啟動 OpenDevelop：在此之前任何 Stride 遊戲都無法開啟，儘管提示說可以關閉檔案再重新開啟。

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

此增益集也會為 Dockerfile 上色。請見 [Dockerfile 醒目提示與程式碼完成](dockerfile.md)。

**在容器中偵錯 .NET 專案。** 我沒有試過這項功能。專案的目標必須是 .NET 10 或更新版本。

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

### 圖示編輯器 {#addins-that-did-not-work}

從 `v6.0.0-rc12` 版本起，它能顯示圖示中各種色彩深度的影像。在更早的版本中，有些影像是空白的，舊的 16 色圖示打不開。開發者在 Windows 上試過。

### StyleCop 規則 {#stylecop}

用 StyleCop 檢查程式碼的 Source Analysis 增益集從 `v6.0.0-rc12` 版本起不再提供。如果你裝了它，請在**增益集管理器**中解除安裝。現在也不需要它了：為 C# 專案[加入 NuGet 套件](packages.md#add-a-package) `StyleCop.Analyzers` 即可。建置時，編譯器會以警告的形式回報這些規則，編號類似 SA1300。我在 macOS 上用一個小的主控台專案和 `dotnet build` 試過這個套件的 1.2.0-beta.556 版，沒有在 IDE 中試過。

## 移除增益集 {#remove-an-addin}

在**已安裝**中選取它，選擇**解除安裝**或**停用**，然後重新啟動。請見[增益集](addins.md)。
