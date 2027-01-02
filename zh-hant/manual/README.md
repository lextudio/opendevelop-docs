# OpenDevelop 使用手冊

這本手冊是寫給用 OpenDevelop 寫程式的人。內容說明 6.0.2 版。[官方支援的系統](installation.md#supported-systems)是 Windows、macOS 和 Ubuntu，對其他 Linux 發行版只是盡力而為。

## 從這裡開始 {#start-here}

1. [安裝 OpenDevelop](installation.md)：下載、啟動並選擇 .NET SDK。
2. [第一個專案](first-project.md)：建立、建置並執行一個主控台應用程式。
3. [專案與方案](projects.md)：開啟方案、新增檔案和參考，並選擇啟動專案。

下面的頁面依需求分類：教學課程讓你動手學習，操作指南幫助你完成某項工作，參考頁面列出可查閱的事實。

## 教學課程 {#tutorials}

- [第一個專案](first-project.md)：建立、建置並執行一個主控台應用程式。
- [一個方案中的多個專案](several-projects.md)：新增類別庫、參考它，然後執行。
- [學習導覽](walkthroughs.md)：C#、桌面、Web 和行動程式，偵錯、Git、聊天和增益集的簡短指南。

## 操作指南 {#everyday-work}

### 設定環境 {#setting-up-the-ide}

- [安裝 OpenDevelop](installation.md)：下載、啟動並選擇 .NET SDK。
- [網頁版 OpenDevelop](web.md)：不用安裝，在 Chrome 或 Edge 中使用 IDE（預覽版），以及檔案存放在哪裡。
- [把網頁版放到自己的伺服器上](web-server.md)：用自己的位址提供網頁版。
- [字型、色彩與主題](appearance.md)：IDE 主題、編輯器字型和程式碼的色彩。
- [視窗、窗格與版面配置](windows.md)：顯示與隱藏窗格、儲存和套用版面配置，以及版面配置存放在哪裡。
- [增益集](addins.md)：用增益集管理器安裝、更新和移除增益集。
- [額外的增益集（預覽）](extra-addins.md)：opendevelop-addins 存放庫中的增益集。
- [HTML IntelliSense](html-intellisense.md)：安裝 HTML 檔案用的語言伺服器。
- [Dockerfile 醒目提示與程式碼完成](dockerfile.md)：為 Dockerfile 上色並安裝其語言伺服器。

### 撰寫程式碼 {#write-code}

- [專案與方案](projects.md)：開啟方案、新增檔案和參考，並選擇啟動專案。
- [編輯程式碼](editor.md)：程式碼完成、導覽、搜尋、重構和格式化。
- [書籤](bookmarks.md)：標記行並在之間跳轉。
- [Chat 與 AI 程式碼完成](chat.md)：搭配你自行安裝的程式設計代理程式工作。
- [翻譯 .resx 檔案](translator.md)：編輯翻譯並檢查。
- [一起翻譯多個檔案](translation-projects.md)：應用程式的所有檔案在一個清單裡，使用同一套術語。
- [搜尋](search.md)：在檔案中尋找文字，並閱讀「搜尋結果」窗格。
- [NuGet 套件](packages.md)：新增、移除和還原專案的套件。
- [文字範本（T4）](text-templates.md)：執行會寫出程式碼或文字的 `.tt` 範本。
- [視覺化設計工具](designers.md)：XAML 檔案和表單的設計檢視。
- [F# 專案](fsharp.md)：F# 有哪些功能可用、檔案的順序、指令碼、測試和偵錯。
- [搭配 WPF 和 Windows Forms 的 Visual Basic 與 F#](vb-fsharp-desktop.md)：範本、設計工具和一項建置限制。
- [C++ 專案](cpp-projects.md)：在 Windows 上需要安裝什麼，以及錯誤訊息的意思。
- [Python](python.md)：Python 的自動完成、執行、偵錯和測試（預覽版增益集）。
- [PowerShell](powershell.md)：撰寫、執行和偵錯指令碼及 Pester 測試（預覽版增益集）。
- [.NET MAUI 設計工具](maui-designer.md)：在 macOS、Windows 和 Linux 上設計 MAUI 頁面（預覽版增益集）。

### 建置、執行與測試 {#build-run-and-test}

- [建置](building.md)：建置命令、組態、錯誤和套件。
- [錯誤與工作](problems.md)：「錯誤清單」和「工作清單」窗格。
- [偵錯](debugging.md)：中斷點、逐步執行、變數和啟動設定檔。
- [單元測試](unit-testing.md)：用「單元測試」窗格尋找、執行和偵錯測試。
- [Web 專案](web-projects.md)：建立並執行 ASP.NET Core 專案：Web API、Razor Pages、MVC、Blazor、gRPC。
- [Android SDK 與模擬器](android.md)：Android SDK 管理員和裝置管理員。
- [Android 應用程式](android-apps.md)：建置 Android 應用程式，並從命令列和用偵錯在模擬器中執行。
- [iOS 應用程式](ios-apps.md)：建置 iOS 應用程式，並從命令列和用偵錯在模擬器中執行。
- [發佈程式](publishing.md)：產生磁碟映像檔、安裝套件、Android 應用程式或用於 Web 伺服器的資料夾。
- [閱讀沒有原始碼的組件](assemblies.md)：把 .dll 或 .exe 當成由 C# 檔案組成的唯讀專案開啟。
- [用 OpenDevelop 取代 ILSpy](ilspy.md)：搜尋、分析、中繼資料、IL、比較和 PDB 檔案。

### 其他工具 {#other-tools}

- [Git](git.md)：查看變更的檔案和行、提交、比較並閱讀歷程記錄。
- [GitHub](github.md)：登入，以及複製並開啟儲存庫。
- [終端機](terminal.md)：IDE 內的命令列。
- [C# 和 F# 互動視窗](interactive.md)：不需要專案，輸入程式碼就能執行。
- [Google Cloud](google-cloud.md)：查看 Cloud Run 服務和記錄，並用 `gcloud` 部署到 Cloud Run（預覽增益集）。
- [AWS Lambda](aws-lambda.md)：查看 Lambda 函式和記錄，並用 `dotnet lambda` 部署到 Lambda（預覽增益集）。
- [Azure Functions](azure-functions.md)：用 Core Tools 在本機建立並執行 Azure Functions 專案（預覽增益集）。

### 解決問題 {#fix-problems}

- [疑難排解](troubleshooting.md)：建置、設計工具、測試或編輯器無法運作時該怎麼辦。

## 參考 {#reference}

- [專案類型與語言](templates.md)：「新專案」視窗，以及哪個範本適合哪種工作。
- [鍵盤快速鍵](shortcuts.md)：功能表的快速鍵集中列表。
- [「選項」視窗](options.md)：「工具 > 選項」各頁的用途，並附上說明各頁的頁面連結。
- [起始頁與說明功能表](start-page.md)：重新開啟最近的方案、Web 連結和「關於」視窗。

## 說明 {#explanation}

- [.NET 執行階段與 .NET SDK](dotnet-sdks.md)：哪個 .NET 執行 IDE，哪個 .NET 建置你的專案。
- [OpenDevelop 為什麼詢問你是否信任資料夾](workspace-trust.md)：受限模式會阻止什麼，以及原因。
- [程式碼如何上色](coloring.md)：文法、語言服務，以及各自的設定。

## 撰寫頁面 {#write-a-page}

如果缺少某個頁面或內容有誤，請見 [CONTRIBUTING.md（英文）](../../CONTRIBUTING.md)。

## 取得協助 {#getting-help}

歡迎以 [GitHub issues](https://github.com/lextudio/OpenDevelop/issues) 提出問題、想法和錯誤回報。請說明你使用的版本（從**說明 > 關於**查看），以及作業系統。

## 慣例 {#conventions}

**建置 > 建置方案**的意思是：開啟**建置**功能表並選擇**建置方案**。**工具 > 選項**會開啟選項視窗；其後的名稱是該視窗中的類別和頁面。

快速鍵以 Windows 和 Linux 為準。在 macOS 上，Command 可代替 Ctrl，所以 Ctrl+S 也是 Command+S。macOS 保留了一些快速鍵供自己使用，因此少數指令在那裡使用另一個按鍵：**執行（不偵錯）**是 Alt+F5。你可以在**工具 > 選項 > 一般 > 鍵盤**中修改任何快速鍵。

自 6.0.1 起，按鍵與 Visual Studio 相同，除非你另選一種[鍵盤配置](shortcuts.md)。
