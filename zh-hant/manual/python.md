# Python

Python 增益集為 Python 檔案和專案加入自動完成、檢查、執行、偵錯和測試。

> **全新的預覽版。**這個增益集包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 發行版本中，適用於 OpenDevelop 6.0.0 及更新版本。請依照[額外的增益集](extra-addins.md)的說明，從**增益集管理器**安裝。

## 需要什麼 {#what-you-need}

增益集不包含 Python 或其工具。請自行安裝：

- **Python。**
- **ty**，用於自動完成、型別檢查和導覽：`uv tool install ty`。沒有它時，Python 檔案只有語法上色，**錯誤清單**會指出需要 ty。
- **Ruff**，用於 lint 修正和格式化。沒有它時，ty 會單獨運作，也不會有任何訊息指出缺少 Ruff。
- **debugpy**，用於偵錯，需安裝在執行你的程式的 Python 中：`python -m pip install debugpy`。
- **pytest**，用於測試。

OpenDevelop 使用檔案所在位置或其上層的虛擬環境（`.venv` 或 `venv`），否則使用 `PATH` 上的 `python3`。可以在**工具 > 選項 > Python** 中選擇其他環境。

## 執行和偵錯檔案 {#run-and-debug-a-file}

開啟 `.py` 檔案，選擇**偵錯 > Run Python File** 在終端機中執行，或選擇**偵錯 > Debug Python File** 進行偵錯，支援中斷點、逐步執行、**呼叫堆疊**、**區域變數**和**監看**。兩者也在編輯器的右鍵功能表中。

**偵錯 > Attach to debugpy...** 連接到你用 `python -m debugpy --listen 5678 app.py` 啟動的程式。

**工具 > 選項 > Python** 頁面包含直譯器、程式引數、**Just My Code**、輸出位置，以及開啟專案時是否安裝專案的套件。

## 專案 {#projects}

「新增專案」視窗有 **Python Application** 範本。它會建立含 `main.py` 的 `.pyproj` 專案。**F5** 偵錯它，**Ctrl+F5** 執行它。在**專案**功能表中，**Create Python Environment** 建立虛擬環境，**Select Python Interpreter** 選擇專案的直譯器。

## 測試 {#tests}

**單元測試**窗格列出 Python 專案，以及含有 pytest 或 Python 專案檔的資料夾中的 pytest 測試。請參閱[單元測試](unit-testing.md)。

## 試過什麼 {#what-was-tried}

開發者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用增益集管理器安裝了這個增益集。`.py` 檔案開啟後有語法上色，沒有 ty 時**錯誤清單**要求安裝它。這個版本沒有試過自動完成、偵錯、測試和 `.pyproj` 範本。我沒有試過這個增益集。
