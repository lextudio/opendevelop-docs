# PowerShell

PowerShell 增益集為 PowerShell 指令碼加入自動完成、檢查、格式化、說明、執行和偵錯。

> **全新的預覽版。**這個增益集包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 發行版本中，適用於 OpenDevelop 6.0.0 及更新版本。請依照[額外的增益集](extra-addins.md)的說明，從**增益集管理器**安裝。

## 需要什麼 {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 或更新版本（`pwsh`）。增益集包含 PowerShell Editor Services，由它提供自動完成和檢查。如果 `pwsh` 安裝在 OpenDevelop 找不到的位置，請在**工具 > 選項 > PowerShell** 中選擇它。

## 撰寫指令碼 {#write-a-script}

開啟 `.ps1`、`.psm1` 或 `.psd1` 檔案。你可以使用自動完成、導覽，以及在**錯誤清單**中看到 PSScriptAnalyzer 的檢查結果。編輯器的右鍵功能表還有 **Show PowerShell Help** 和 **Expand PowerShell Aliases**。

**Format Document** 依照**工具 > 選項 > PowerShell** 中的樣式和選項設定格式。同一頁面還有指令碼的引數和 PSScriptAnalyzer 的設定檔。

## 執行和偵錯 {#run-and-debug}

- **偵錯 > Run PowerShell Script** 在終端機中執行指令碼。
- **F8** 執行選取的行。
- **偵錯 > Debug PowerShell Script** 會偵錯指令碼。指令碼在終端機的 PowerShell 主控台中執行，暫停時可以在其中輸入命令。

## Pester 測試 {#pester-tests}

在名為 `*.Tests.ps1` 的檔案中，**Run Pester Tests** 執行插入點所在的 `Describe`、`Context` 或 `It` 區塊，或整個檔案。**Debug Pester Tests** 在偵錯工具中做相同的事。兩者都需要 Pester 5 或更新版本。

## 試過什麼 {#what-was-tried}

開發者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用增益集管理器安裝了這個增益集，並在已安裝 PowerShell 時看到 `.ps1` 檔案中的自動完成。這個版本沒有試過偵錯和 Pester 測試。我沒有試過這個增益集。
