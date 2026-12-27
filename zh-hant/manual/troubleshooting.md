# 疑難排解

找到你遇到的症狀，然後點選連結。每一項描述的是目前版本的 OpenDevelop 中會發生的情況。

## 建置沒有開始，或一開始就失敗 {#the-build-does-not-start-or-it-fails-at-once}

- **方案處於受限模式。** OpenDevelop 不信任的方案可以閱讀和編輯，但不能建置、執行、偵錯或測試。選擇**工具 > 工作區信任**來信任它的資料夾。請見[第一個專案](first-project.md#open-a-project-you-already-have)。
- **專案需要更新的 .NET。** 建置使用**工具 > 選項 > 一般 > .NET SDK** 中選定的 SDK。如果專案的目標是這個 SDK 不支援的 .NET 版本，請選擇其他 SDK，或選擇**新增自訂路徑**指定某個資料夾中的 SDK。請見[安裝 OpenDevelop](installation.md#choose-the-net-sdk) 和[建置](building.md)。
- **專案檔是舊格式。** OpenDevelop 只支援 SDK 樣式的專案。請見[如何辨識和轉換舊專案](projects.md#sdk-style)。

## 第一次建置要花很久 {#the-first-build-takes-a-long-time}

專案的第一次建置會下載它的 NuGet 套件，可能要幾分鐘。使用 OpenAvalon 的專案也會下載它的套件。之後的建置就很快。請見[建置](building.md#packages)。

## 編輯器標出建置時並不存在的錯誤 {#the-editor-marks-errors-that-the-build-does-not-have}

第一次建置之前，編輯器會標出它還找不到的型別，WPF 專案中還有 `InitializeComponent`。建置會下載套件並產生缺少的程式碼，之後這些標記就會消失。請建置方案。請見[第一個 OpenAvalon 程式](../ui-framework/first-program.md)。

## 設計檢視是空白的，或顯示無法繪製 {#the-design-view-is-empty-or-says-it-cannot-draw}

- **從未建置過的程式沒有東西可以顯示。** 請先建置方案。請見[視覺化設計工具](designers.md)。
- **在 macOS 和 Linux 上，使用微軟 WPF 的程式無法繪製。** 設計檢視會說明這一點。請把專案改用 OpenAvalon。請見[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md)。

- **Windows 表單只顯示方框，不顯示控制項。** 在較慢的電腦上，對於使用 OpenAvalon 的專案，啟動 IDE 後開啟的第一個表單可能一直顯示為線框。選擇任何一個控制項，表單就會繪製出來。程式碼不受影響。這是 6.0.0 RC11 的已知問題。從 RC12 起，畫面準備好後，表單會自動繪製出來。

## 「單元測試」面板沒有顯示測試，或無法執行測試 {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

該面板只透過 Microsoft.Testing.Platform 執行測試。用 .NET 10 的 xUnit、MSTest 或 NUnit 範本建立的專案使用較舊的 VSTest 執行器。請見[使用 Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)。

## 中斷點永遠不會命中 {#a-breakpoint-is-never-hit}

請建置 Debug 組態；如果程式碼在上次建置後有變更，請重新建置。請見[偵錯](debugging.md#if-a-breakpoint-is-not-hit)。

## 檔案中沒有建議，或沒有顏色 {#no-suggestions-or-no-colors-in-a-file}

檔案的語言是依副檔名辨識的，請先檢查這一點。受限模式中的方案只有基本著色。請見[字型、色彩與主題](appearance.md)和 [HTML IntelliSense](html-intellisense.md)。

## 6.0 RC2 的已知問題 {#known-problems-in-60-rc2}

我在 macOS（Apple 晶片）上的 OpenDevelop 6.0 RC2 中遇到這些問題。除非該項另有說明，每個問題都有我在該版本中試過的因應方法。

- **新方案會詢問你是否信任它的資料夾。** 檔案 > 新增 > 方案建立方案後，會在開啟之前顯示「您信任此資料夾的作者嗎？」。因應方法：選擇**信任父資料夾**。這會信任你建立專案所在的資料夾，之後在那裡建立的方案開啟時就不會再詢問。我用同一資料夾中的兩個新方案試過。請見[第一個專案](first-project.md#open-a-project-you-already-have)。
- **在選項中新增的標記沒有作用。** 在**工具 > 選項 > 一般 > 工作清單**中，**新增**會把新標記放進清單，但**工作清單**面板不會顯示帶有它的註解，而且重新啟動後標記就不見了。因應方法：以五個內建標記之一作為註解開頭，例如 `// TODO REVIEW: check this`。`// TODO now` 註解有被列出；這裡的確切文字我沒有試過。要找你自己的詞，請使用**尋找 > 在檔案中尋找**並把範圍設為整個方案；它找到了一個 `// REVIEW:` 註解。請見[錯誤與工作](problems.md#tags)。
- **帶底線的標籤。** 同一個選項頁把它的部分標示為 "_Token list" 和 "_Name"。這只是標籤的外觀問題；該頁的運作如上所述。
- **被截斷的選項名稱。** 在「新增專案」視窗的第二步，Console App 顯示選項 "Do not use top-level staten"。完整名稱是 "Do not use top-level statements"。它是 `dotnet new console` 的 `--use-program-main` 選項；依照 `dotnet new console --help`，它會產生含 `Main` 方法的 `Program` 類別，而不使用最上層陳述式。我沒有在勾選它的情況下建立過專案。

## 仍然無法解決 {#still-stuck}

請在 [GitHub](https://github.com/lextudio/OpenDevelop/issues) 上開立 issue。說明你使用的版本（從**說明 > 關於**取得）、作業系統，以及你做了什麼。也歡迎在那裡提問和提出想法。
