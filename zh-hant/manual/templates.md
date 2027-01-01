# 專案類型與語言

**檔案 > 新增 > 方案**會開啟「新增專案」視窗。其中的範本來自**工具 > 選項 > 一般 > .NET SDK** 中選定的 .NET SDK，所以清單就是 `dotnet new list` 針對該 SDK 顯示的內容。你用 `dotnet new install` 新增的範本也會出現。

視窗分兩步：先選擇範本，再為專案命名和設定。本頁描述的是 macOS 上 OpenDevelop 6.0 的視窗。更舊的版本只有單一頁面。

## 第 1 步：選擇範本 {#step-1-choose-a-template}

![「新增專案」視窗的第一步，搜尋結果已縮小到 Console App](images/new-project.png)

每個範本會列出圖示、說明，以及一行它的語言和標籤，例如 `C# · F# · VB · Common · Console`。清單下方那一行說明目前顯示多少個範本。

- **搜尋方塊。** 輸入名稱、簡短名稱、說明或標籤的一部分，例如 `console` 或 `blazor`。方塊顯示捷徑 Ctrl+E，我沒有試過。輸入 `console` 時，該行顯示 "1 of 238 template(s) match."。IDE 使用其他語言時，如果 SDK 有譯名，其範本會顯示該語言的名稱。這時搜尋不到英文名稱，但仍可以用簡短名稱搜尋，例如 `console`、`classlib`、`xunit` 或 `webapi`。
- **左側。** **專案類型**把清單縮小到某一組：**主控台**、**桌面**、**Web**、**行動裝置**、**程式庫**、**測試**、**雲端和服務**、**AI** 或**其他**。**平台**把清單縮小到 **Windows**、**macOS**、**Linux**、**Android**、**iOS**、**Mac Catalyst**、**瀏覽器**或 **Tizen** 的範本。**所有專案類型**顯示全部；在撰寫本頁所用的建置版本上是 55 個項目。建立過專案之後，最上方會出現**最近使用**項目，列出你用過的範本。視窗也會記住你上次選擇的分組。
- **語言方塊。** 搜尋欄旁的方塊依語言篩選，一開始是**所有語言**。我無法確認它提供哪些選項，因為測試工具讀不到它展開後的清單。

選取範本後按**下一步**。

## 第 2 步：設定專案 {#step-2-set-up-the-project}

![Console App 的「新增專案」視窗第二步](images/new-project-configure.png)

標題會寫出範本和語言，例如 "Configure your new project: Console App (C#)"。

1. 輸入**專案名稱**並檢查**位置**，第一次時尤其要注意。**方案名稱**會跟著專案名稱，除非你另外修改。底部的**建立於**顯示即將建立的資料夾。
2. 保持勾選**建立方案的目錄**，讓方案檔放在自己的資料夾中。
3. **Language** 顯示範本的語言及 .NET 版本，例如 `C# (.NET 10)`。
4. 視需要設定**範本選項**。它們是範本本身的選項。例如主控台應用程式提供 **Framework**、**Target framework override**、**Language version**、**Skip restore**、**Do not use top-level statements** 和 **Enable native AOT publish**。**其他範本選項（進階）** 接受任何其他選項，寫法就像你在 `dotnet new` 之後輸入的那樣。
5. 按**建立**。專案名稱空白時按鈕是停用的。**上一步**回到第一步。

我按下**建立**時，OpenDevelop 寫出了 `HelloWorld.slnx` 和專案資料夾。在開啟方案之前，它詢問我是否信任該資料夾；請見[第一個專案](first-project.md#open-a-project-you-already-have)。

## 非 .NET 專案 {#folder-projects}

從 6.0.1 起，「新增專案」也能建立方案無法包含的專案，例如 Lazarus 專案。OpenDevelop 本身沒有這類範本；它來自擴充功能，或是您以 `dotnet new install` 加入的範本。

使用這類範本時，OpenDevelop 不會寫入方案，並隱藏方案的欄位。新專案以資料夾方式開啟，與[開啟資料夾](projects.md#open-a-folder)相同。保持選取**建立專案的目錄**，專案會放在以其名稱命名的資料夾中；取消選取後，檔案直接放在所選位置。將專案加入已開啟的方案時，不會列出這些範本。

如果您撰寫這類範本，請在它的 `template.json` 中加上標記 `"opens": "folder"`。

## 什麼工作用哪個範本 {#which-template-for-which-job}

| 你想要 | 尋找 |
|---|---|
| 命令列程式 | **主控台應用程式**（Console App） |
| 用來共用程式碼的程式庫 | **類別庫**（Class Library） |
| Windows 桌面應用程式 | **WPF 應用程式**（WPF Application）或 **Windows Forms 應用程式**（Windows Forms App）；請見 [UI 架構](../ui-framework/README.md) |
| 適用於 Windows、macOS 和 Linux 的 WPF 應用程式 | **WPF Application (OpenAvalon)**。在 macOS 上試過：可以建置、用 F5 啟動，也能在設計工具中開啟 |
| 網站或服務 | **ASP.NET Core** 範本、**Blazor Web 應用程式**（Blazor Web App）、**Web API**、**背景工作服務**（Worker Service） |
| 測試 | **xUnit**、**MSTest** 或 **NUnit** 測試專案；請見[單元測試](unit-testing.md) |
| 手機或跨平台應用程式 | **.NET MAUI**、**Avalonia**、**Uno Platform** |

自 6.0.1 起，在 macOS 和 Linux 上，Microsoft 的 WPF 和 Windows Forms 範本排在清單最後，標示為**僅限 Windows**，並指出可在各平台執行的 OpenAvalon 範本。當你在這些系統上建立這類專案時，OpenDevelop 會詢問是否加入 `EnableWindowsTargeting`，專案需要它才能在 Windows 以外建置。**取消**會回到該視窗。

WPF 和 Windows Forms 的設計工具說明在[視覺化設計工具](designers.md)。
