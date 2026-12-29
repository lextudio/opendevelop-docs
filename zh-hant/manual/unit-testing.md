# 單元測試

**單元測試**面板會找出方案中的測試、執行它們並顯示哪些通過。它在左側、**專案**面板旁邊。如果看不到，請從**檢視**功能表開啟。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[測試您的程式碼](walkthroughs/unit-tests.md)。
<!-- /walkthroughs -->

## 使用 Microsoft.Testing.Platform {#microsoft-testing-platform}

面板透過 [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro)（內建於測試專案本身的測試執行器）執行測試。較舊的 VSTest 執行器不支援。這對專案範本有影響：.NET 10 SDK 的 **xUnit 測試專案**（xUnit Test Project）、**MSTest 測試專案**（MSTest Test Project）和 **NUnit 測試專案**（NUnit Test Project）範本會建立 VSTest 專案。面板會從原始碼列出它們的測試，但無法執行，並會說明原因，附上指向本節的連結。

### 新專案 {#a-new-project}

較新 .NET SDK 的範本可能在新專案視窗中提供正確執行器的選項，例如 xUnit v3 選項，或 MSTest 和 NUnit 的測試執行器選項。在那裡選擇。.NET 10 的 xUnit 和 NUnit 範本沒有這個選項，所以請在建立專案後修改專案檔。

### 現有的 VSTest 專案 {#an-existing-vstest-project}

依下列方式修改專案檔，三種情況都要把 `OutputType` 設為 `Exe`：

- **xUnit：** 改參考 `xunit.v3` 而非 `xunit`，並把 `UseMicrosoftTestingPlatformRunner` 設為 `true`。移除 `Microsoft.NET.Test.Sdk` 和 `xunit.runner.visualstudio` 參考。
- **MSTest：** 把 `EnableMSTestRunner` 設為 `true`。
- **NUnit：** 把 `EnableNUnitRunner` 設為 `true`。

然後建置方案。面板會在建置後抓到專案。

在 OpenDevelop 6.0.0 及更早版本中，要關閉方案再重新開啟，面板才看得到變更。

## 執行測試 {#run-tests}

![成功執行後的單元測試面板](images/unit-tests.png)

請先建置方案，因為面板列出的是上次建置的測試。然後使用**分析 > 測試**功能表：

| 要做的事 | 指令 |
|---|---|
| 執行方案中的所有測試 | **分析 > 測試 > 執行所有測試** |
| 執行單一專案的測試 | **分析 > 測試 > 在目前專案中執行單元測試** |
| 停止執行 | **分析 > 測試 > 停止測試** |

面板的工具列上也有相同的指令。只想執行部分測試時，在面板中對專案、類別或測試按右鍵，選擇**執行測試**。

綠色圓圈是通過的測試，紅色圓圈是失敗的測試。面板底部的一行會統計數量。**輸出**面板的**單元測試**類別有執行過程的文字，每個測試一行。

## 偵錯測試 {#debug-a-test}

在面板中對測試按右鍵，選擇**帶偵錯器執行**。偵錯器會像偵錯程式一樣停在你設定的中斷點上；判斷提示失敗時，會停在測試中的那一行。請見[偵錯](debugging.md)。

## 前往測試 {#go-to-a-test}

在面板中對測試按右鍵，選擇**移至定義**開啟它的原始碼。

## 選項 {#options}

**工具 > 選項 > 工具 > 單元測試**中有面板的選項。
