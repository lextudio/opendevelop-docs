# Web 專案

OpenDevelop 可以建立、建置和執行 .NET SDK 的 ASP.NET Core 專案類型。本頁說明每種類型提供什麼，以及怎麼執行。它們的步驟都一樣，所以先講步驟。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[您的第一個網頁](walkthroughs/first-web-page.md)、[用 Blazor 撰寫 Web 應用程式](walkthroughs/first-blazor-app.md)、[撰寫 Web API](walkthroughs/first-web-api.md)。
<!-- /walkthroughs -->

## 建立、執行和停止 {#create-run-and-stop}

1. 選擇**檔案 > 新增 > 方案**，搜尋範本（請見[專案類型與語言](templates.md)），輸入名稱，確認位置，然後選擇**建立**。
2. 檢查 `Properties/launchSettings.json` 中的連接埠。請見[設定連接埠](#set-the-ports)。
3. 選擇**建置 > 建置方案**。
4. 選擇**偵錯 > 執行（不偵錯）**。應用程式以 `dotnet` 啟動。伺服器會印出它接聽的位址，例如 `Now listening on: http://localhost:5101`。這段文字顯示在 IDE 的哪裡，撰寫本頁時沒有查過。
5. 在瀏覽器中開啟該位址。如果 `launchSettings.json` 中的啟動設定檔有 `"launchBrowser": true`，伺服器一有回應，頁面就會自動開啟。**偵錯 > 執行**也是如此。這由 OpenDevelop 的開發者測試過，我沒有試過。即使程式啟動時沒有輸出任何內容，瀏覽器也會開啟。如果想先執行起始頁的程式碼，讓其中的中斷點在瀏覽器開啟之前命中，請在專案選項的 **ASP.NET Core 啟動**頁勾選**開啟瀏覽器前先要求起始頁**。它預設關閉。

要停在中斷點上，請改用**偵錯 > 執行**。請見[偵錯 Web 應用程式](#debug-a-web-app)。

## 設定連接埠 {#set-the-ports}

`Properties/launchSettings.json` 記錄應用程式接聽的位址，每個設定檔一份清單（`http` 和 `https`）。撰寫本頁時使用的版本中，在 OpenDevelop 裡建立的專案，每個位址的連接埠可能是 `0`：

```json
"applicationUrl": "http://localhost:0"
```

應用程式會在啟動時停止，訊息是「Dynamic port binding is not supported when binding to localhost」。這在 **ASP.NET Core Web API** 中看到過。你建立的任何 Web 專案都請查看這個檔案，把 `0` 換成固定的數字，例如：

```json
"applicationUrl": "http://localhost:5100"
```

`https` 設定檔的值有兩個位址，例如 `"https://localhost:7100;http://localhost:5100"`。執行專案前先儲存檔案。本頁其他專案都是用這種方式設定固定連接埠後執行的。

## 專案類型 {#the-project-types}

| 範本 | 得到什麼 | 執行後 |
|---|---|---|
| **空的 ASP.NET Core**（ASP.NET Core Empty） | `Program.cs`，對每個要求回傳一段文字 | `GET /` 回傳 `Hello World!` |
| **ASP.NET Core Web API** | 有 `/weatherforecast` 端點的 `Program.cs`、`.http` 檔案、OpenAPI 文件 | `GET /weatherforecast` 回傳 JSON |
| **ASP.NET Core Web 應用程式 (Razor Pages)**（ASP.NET Core Web App (Razor Pages)） | `Pages/`，含 `.cshtml` 頁面及其 `.cshtml.cs` 類別 | `GET /` 回傳首頁 |
| **ASP.NET Core Web 應用程式 (Model-View-Controller)**（ASP.NET Core Web App (Model-View-Controller)） | `Controllers/`、`Models/` 和 `Views/` | `GET /` 回傳首頁 |
| **Blazor Web 應用程式**（Blazor Web App） | `Components/`，含 `App.razor`、版面配置和 `Counter.razor` 等頁面 | `GET /` 回傳應用程式頁面 |
| **Blazor WebAssembly 獨立應用程式**（Blazor WebAssembly Standalone App） | `App.razor`、`Layout/`、`Pages/`；在瀏覽器中執行 | `GET /` 回傳載入應用程式的頁面 |
| **ASP.NET Core gRPC 服務**（ASP.NET Core gRPC Service） | `Protos/greet.proto` 和 `Services/GreeterService.cs` | 回應 gRPC 用戶端 |
| **背景工作服務**（Worker Service） | `Program.cs` 和 `Worker.cs`；沒有網頁 | 每秒記錄一行 |

每一種都能在 OpenDevelop 中建置和啟動。下面逐一說明，之後是它們共有的功能。

### Web API {#web-api}

`Program.cs` 對應 `GET /weatherforecast`，以 JSON 回傳五筆預報。在 Development 環境中，範本也在 `/openapi/v1.json` 提供 OpenAPI 文件。專案有一個含範例要求的 `.http` 檔案。

### Razor Pages 和 MVC {#razor-pages-and-mvc}

兩者都在伺服器上產生頁面。Razor Pages 專案中，每個頁面是一個 `.cshtml` 檔案，旁邊有 `.cshtml.cs` 類別，共用版面配置在 `Pages/Shared`。MVC 專案在 `Controllers/` 中有 `HomeController`，每個動作在 `Views/Home` 中有一個檢視。

### Blazor {#blazor}

**Blazor Web 應用程式**在伺服器上轉譯元件，例如 `Counter.razor`。**Blazor WebAssembly 獨立應用程式**本身沒有伺服器程式碼：瀏覽器下載 .NET 執行階段並執行元件。兩者中，元件都是含標記和 `@code` 區塊的 `.razor` 檔案。編輯器把 `.razor` 檔案視為 Razor，把 `.razor.css` 檔案視為 CSS。

### gRPC {#grpc}

服務定義在 `Protos/greet.proto` 中，由 `Services/GreeterService.cs` 實作。瀏覽器向服務位址發出的一般要求會得到 `400 Bad Request`，因為該位址使用 gRPC 而非一般 HTTP。請用 gRPC 用戶端呼叫它。本頁沒有試過任何用戶端。

### 背景工作服務（Worker Service） {#worker-service}

背景工作服務是在背景執行、沒有網頁的程式。`Worker.cs` 有一個每秒記錄一次時間的迴圈，由 `Program.cs` 啟動。用**偵錯 > 執行（不偵錯）**執行；記錄行出現在程式的主控台輸出中。

新專案視窗可能列出兩個名為**背景工作服務**的範本。其中一個來自 Microsoft 身分識別範本套件（如果你的 .NET SDK 安裝了該套件），是另一個較舊的專案。請選簡短名稱為 `worker` 的項目；視窗在範本說明下方顯示簡短名稱。

## 偵錯 Web 應用程式 {#debug-a-web-app}

在處理要求的程式碼中設定中斷點，例如 Web API 專案 `/weatherforecast` 處理常式中的某一行，然後選擇**偵錯 > 執行**。應用程式啟動後，從瀏覽器或 `.http` 檔案發出要求。偵錯器會停在該行，**區域變數**面板顯示處理常式的變數。在試過的 Web API 專案中，面板列出了 `index` 和 `summaries`。之後用[偵錯](debugging.md)中說明的指令繼續。

頁面本身的程式碼在 Chrome、Edge 或 Chromium 中偵錯。不支援 Arc。要使用其他 Chromium 瀏覽器，啟動 OpenDevelop 前把變數 `CHROME_PATH` 設為它的程式。我沒有試過。

瀏覽器使用全新的空白設定檔啟動，所以你在其中沒有登入任何網站。Edge 以來賓身分開啟，因為它原本會用 Windows 的公司帳號登入並同步你的資料。偵錯結束時，OpenDevelop 會刪除這個設定檔。這些來自原始碼，我還沒有試過。

## 在 Firefox 中偵錯 {#debug-in-firefox}

來自[額外的增益集](extra-addins.md)的增益集 **Firefox debugger** 可偵錯 Firefox 及以它為基礎的瀏覽器中的網頁。它需要 [Node.js](https://nodejs.org/)。它用於你以 `.vscode/launch.json` 檔案開啟的資料夾。新增含 `"type": "firefox"` 和 `"request": "launch"` 的組態，磁碟上的網頁用 `"file"`，來自伺服器的網頁用 `"url"` 和 `"webRoot"`。然後選擇**偵錯 > 執行**。不支援 `attach` 組態。網頁載入時執行的程式碼中的中斷點，第一次可能錯過。請重新載入網頁。

在 Ubuntu 上，Firefox 是 snap 套件，無法讀取暫存設定檔。偵錯會以「connect ECONNREFUSED」結束，而 Firefox 仍保持開啟。請將組態中的 `"tmpDir"` 設為工作區中的資料夾。

開發者在 macOS 上以較早的組建在 Zen 中偵錯過一個網頁。我沒有試過。

## 編輯 Web 專案的檔案 {#editing-the-files-of-a-web-project}

編輯器以 Razor 為 `.razor` 檔案上色，以 CSS 為 `.razor.css` 檔案上色，以 C# 為 `.cs` 檔案上色。`.razor` 和 `.cshtml` 檔案中的程式碼完成，以及執行中 Web 應用程式的熱重新載入，撰寫本頁時沒有試過。

## 發佈 {#publish}

在**專案**面板中對 Web 專案按右鍵，選擇**發佈至資料夾...**。ASP.NET Core 專案才有這個指令，其他程式使用[**發佈…**](publishing.md)。依照背後的程式碼，它會詢問設定檔、組態和輸出資料夾（預設是 `bin/Release/publish`），執行 `dotnet publish`，成功後開啟資料夾。它能讀取 `.pubxml` 設定檔。本頁沒有實際執行過發佈。其他目標（例如容器或雲端服務），請在[終端機](terminal.md)中以該目標需要的選項執行 `dotnet publish`。

## 未涵蓋的內容 {#not-covered}

新專案視窗中的其他 Web 範本，例如含 Microsoft 身分識別、Angular 或 React 的範本，撰寫本頁時沒有執行過。
