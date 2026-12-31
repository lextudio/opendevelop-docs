# 鍵盤快速鍵

從 6.0.1 起，可以在 **工具 > 選項 > 一般 > 鍵盤** 的 **配置** 中選擇按鍵配置：

- **Visual Studio** 是預設配置，更新之後也是如此。它的按鍵列在從[檔案](#files)開始的前幾個表格中。
- **[SharpDevelop](#sharpdevelop)** 使用 6.0.0 的按鍵。選擇它即可恢復原來的按鍵。
- **[Rider](#rider)** 使用該程式的按鍵。

您自己修改過的快速鍵會保留。您可以在同一頁面上修改任何快速鍵，並把自己的按鍵儲存成自訂配置。

逗號表示按鍵依序按下，分號分隔功能相同的兩個按鍵，`/` 分隔同一列中的多個命令。短橫線表示沒有按鍵。鍵盤和桌面環境可能會佔用某些按鍵：請參閱 [macOS](#macos)、[Linux](#linux) 和 [Windows](#windows)。

## 檔案 {#files}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 建立檔案 | **檔案 > 新增 > 檔案** | Ctrl+N | Cmd+N |
| 建立方案 | **檔案 > 新增 > 方案** | Ctrl+Shift+N | Cmd+Shift+N |
| 將新項目加入專案 | **新增 > 新增項目** | Ctrl+Shift+A | Cmd+Shift+A |
| 將現有檔案加入專案 | **新增 > 現有項目** | Alt+Shift+A | Cmd+Option+A |
| 開啟檔案 | **檔案 > 開啟 > 檔案** | Ctrl+O | Cmd+O |
| 開啟專案或方案 | **檔案 > 開啟 > 專案/方案** | Ctrl+Shift+O | Cmd+Shift+O |
| 儲存 | **檔案 > 儲存** | Ctrl+S | Cmd+S |
| 全部儲存 | **檔案 > 全部儲存** | Ctrl+Shift+S | Cmd+Shift+S |
| 關閉檔案 | **檔案 > 關閉 > 檔案** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| 關閉方案 | **檔案 > 關閉 > 方案** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 從磁碟重新載入檔案 | **檔案 > 重讀檔案** | – | – |
| 列印 | **檔案 > 列印** | Ctrl+P | Cmd+P |

## 編輯 {#editing}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 復原、重做 | **編輯 > 復原**、**編輯 > 重做** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 剪下、複製、貼上 | **編輯 > 剪下**、**複製**、**貼上** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 從剪貼簿記錄貼上 | **編輯 > 插入 > 從剪貼簿環貼上** | Ctrl+Shift+V | Cmd+Shift+V |
| 插入新的 GUID | **編輯 > 插入 > 插入新 GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| 全選 | **編輯 > 全選** | Ctrl+A | Cmd+A |
| 刪除行 | **刪除行** | Ctrl+Shift+L | Cmd+Shift+L |
| 用程式碼包圍選取範圍 | **編輯 > 格式化 > 用…包圍** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| 把選取範圍註解掉 | **編輯 > 格式化 > 將區域設為註解** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| 縮排 | **編輯 > 格式化 > 縮排** | Ctrl+I | Cmd+I |
| 重新格式化 | **編輯 > 格式化 > 重新格式化** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| 移除並排序 using | **移除及排序 using** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| 顯示快速修正 | 燈泡圖示 | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| 摺疊或展開插入點所在的區塊 | **編輯 > 摺疊 > 展開資料夾** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| 摺疊或展開所有區塊 | **編輯 > 摺疊 > 展開所有資料夾** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| 摺疊方法主體 | **編輯 > 摺疊 > 只顯示定義** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## 搜尋與巡覽 {#search-and-navigation}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 尋找 | **搜尋 > 尋找** | Ctrl+Shift+F | Cmd+Shift+F |
| 尋找下一個相符項目 | **搜尋 > 尋找下一個** | F3 | F3 |
| 取代 | **搜尋 > 取代** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| 移至某一行、型別或檔案 | **搜尋 > 移至** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| 移至定義 | **搜尋 > 移至定義** | F12 | F12 |
| 移至型別的定義 | **移至型別定義** | – | – |
| 尋找所有使用處 | **搜尋 > 尋找參考** | Shift+F12 | Shift+F12 |
| 尋找呼叫端 | **尋找呼叫端** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| 移至實作 | **搜尋 > 移至實作** | Ctrl+F12 | Cmd+F12 |
| 尋找衍生符號 | **搜尋 > 尋找衍生符號** | F6 | F6 |
| 尋找基底符號 | **搜尋 > 尋找基底符號** | Alt+Home | Option+Home |
| 移至相符的括號 | **搜尋 > 移至相符的括號** | Ctrl+] | Cmd+] |
| 上一步、下一步 | **回退**、**向前** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| 重新命名符號 | **搜尋 > 重新命名** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| 設定或移除書籤 | **搜尋 > 設定/取消書籤** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| 移至下一個或上一個書籤 | **搜尋 > 下一書籤**、**前一書籤** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| 移除所有書籤 | **搜尋 > 清除所有書籤** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## 建置與偵錯 {#building-and-debugging}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 建置方案 | **建置 > 建置方案** | Ctrl+Shift+B | Cmd+Shift+B |
| 重新建置方案 | **建置 > 重新建置方案** | Alt+F8 | Option+F8 |
| 建置或重新建置選取的專案 | **建置**功能表中針對專案的命令 | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| 停止正在進行的建置 | **建置 > 放棄建置** | Ctrl+Break; Pause | Cmd+Break; Pause |
| 執行，或在停住後繼續 | **偵錯 > 執行**、**繼續偵錯** | F5 / F5 | F5 / F5 |
| 不帶偵錯器執行 | **偵錯 > 執行（不偵錯）** | Ctrl+F5 | Option+F5 |
| 執行最後一次建置 | **偵錯 > 執行最後一次成功建置** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 停止程式 | **偵錯 > 終止處理序** | Shift+F5 | Shift+F5 |
| 暫停程式 | **偵錯 > 中斷** | Ctrl+Alt+Break | Cmd+Option+Break |
| 附加至執行中的程式 | **偵錯 > 附加至處理序** | Ctrl+Alt+P | Cmd+Option+P |
| 將程式碼變更套用到執行中的程式 | **套用熱重新載入變更** | Alt+F10 | Option+F10 |
| 逐過程、逐陳述式、跳出 | **偵錯 > 逐過程**、**逐陳述式**、**跳出** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| 逐步執行進入該行中的某一個呼叫 | **逐步執行特定函式** | Shift+Alt+F11 | Shift+Option+F11 |
| 設定或移除中斷點 | **偵錯 > 設定中斷點** | F9 | F9 |
| 偵錯時執行到插入號所在的行（從 6.0.1 起） | **執行到游標處** | Ctrl+F10 | Cmd+F10 |
| 執行到插入號所在的行並忽略中斷點 | **強制執行至游標處** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| 下一步執行另一行的陳述式 | **設定目前陳述式** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| 回到接下來要執行的行 | **顯示下一個陳述式** | Alt+Num * | Option+Num * |
| 在程式停止時查看某個值 | **快速監看式** | Shift+F9 | Shift+F9 |
| 把程式碼傳送到 [C# 或 F# 互動視窗](interactive.md) | **編輯 > 傳送到 C# 互動視窗**、**傳送到 F# 互動視窗** | Alt+Enter | Option+Enter |
| 監看運算式 | **偵錯 > 新增監看運算式** | Ctrl+F7 | Cmd+F7 |

從 6.0.1 起，在**專案**窗格和偵錯工具窗格中，按 Shift+F10 或功能表鍵會開啟內容功能表。在編輯器中，功能表會開在插入號處。

## 視窗與面板 {#windows-and-pads}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 顯示「屬性」面板 | **檢視 > 屬性** | F4 | F4 |
| 顯示「專案」面板 | **檢視 > 專案** | Ctrl+Alt+L | Cmd+Option+L |
| 顯示「工具」面板 | **檢視 > 工具** | Ctrl+Alt+X | Cmd+Option+X |
| 顯示「輸出」面板 | **檢視 > 輸出** | Ctrl+Alt+O | Cmd+Option+O |
| 顯示「大綱」面板 | **檢視 > 大綱** | Ctrl+Alt+T | Cmd+Option+T |
| 顯示錯誤清單 | **檢視 > 錯誤清單** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| 顯示工作清單 | **檢視 > 工作清單** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| 顯示「搜尋結果」面板 | **檢視 > 工具 > 搜尋結果** | – | – |
| 顯示「書籤」面板 | **檢視 > 工具 > 書籤** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| 顯示「單元測試」面板 | **檢視 > 工具 > 單元測試** | – | – |
| 顯示「Git 變更」面板 | **檢視 > Git 變更** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| 開啟 Git Workbench | **Git Workbench** | – | – |
| 顯示偵錯器面板：中斷點、呼叫堆疊、執行緒 | **檢視 > 偵錯** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| 顯示偵錯器面板：已載入的模組、暫存器、反組譯碼 | **檢視 > 偵錯** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| 顯示偵錯器面板：處理序、主控台 | **檢視 > 偵錯** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| 顯示終端機 | **檢視 > 終端機** | `` Ctrl+` `` | `` Control+` `` |
| 啟動另一個終端機 | **檢視 > 新增終端機** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 移至下一個或上一個索引標籤 | **視窗 > 下一個視窗**、**前一個視窗** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| 讓預覽索引標籤保持開啟 | **視窗 > 讓索引標籤保持開啟** | Ctrl+Alt+Home | Cmd+Option+Home |
| 全螢幕 | **全屏模式** | Alt+Shift+Enter | Option+Shift+Enter |
| 顯示 Windows Forms 設計的程式碼 | **檢視程式碼** | F7 | F7 |
| 開啟選項 | **工具 > 選項** | – | – |
| 內容說明 | **說明 > 內容說明** | F1 | F1 |
| 說明主題 | **說明 > 說明主題** | Alt+F1 | Option+F1 |

## SharpDevelop 配置 {#sharpdevelop}

這些是 6.0.0 的按鍵。

### 檔案 {#sd-files}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 建立檔案 | **檔案 > 新增 > 檔案** | Ctrl+N | Cmd+N |
| 建立方案 | **檔案 > 新增 > 方案** | Ctrl+Shift+N | Cmd+Shift+N |
| 開啟檔案 | **檔案 > 開啟 > 檔案** | Ctrl+O | Cmd+O |
| 開啟專案或方案 | **檔案 > 開啟 > 專案/方案** | Ctrl+Shift+O | Cmd+Shift+O |
| 儲存 | **檔案 > 儲存** | Ctrl+S | Cmd+S |
| 全部儲存 | **檔案 > 全部儲存** | Ctrl+Shift+S | Cmd+Shift+S |
| 關閉檔案 | **檔案 > 關閉 > 檔案** | Ctrl+F4 | Cmd+F4 |
| 關閉方案 | **檔案 > 關閉 > 方案** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 從磁碟重新載入檔案 | **檔案 > 重讀檔案** | Ctrl+Shift+U | Cmd+Shift+U |
| 列印 | **檔案 > 列印** | Ctrl+P | Cmd+P |

### 編輯 {#sd-editing}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 復原、重做 | **編輯 > 復原**、**編輯 > 重做** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 剪下、複製、貼上 | **編輯 > 剪下**、**複製**、**貼上** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 從剪貼簿記錄貼上 | **編輯 > 插入 > 從剪貼簿環貼上** | Ctrl+Shift+V | Cmd+Shift+V |
| 插入新的 GUID | **編輯 > 插入 > 插入新 GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| 全選 | **編輯 > 全選** | Ctrl+A | Cmd+A |
| 刪除行 | **刪除行** | Ctrl+D | Cmd+D |
| 用程式碼包圍選取範圍 | **編輯 > 格式化 > 用…包圍** | Ctrl+J | Cmd+J |
| 把選取範圍註解掉 | **編輯 > 格式化 > 將區域設為註解** | Ctrl+/ | Cmd+/ |
| 縮排 | **編輯 > 格式化 > 縮排** | Ctrl+I | Cmd+I |
| 重新格式化 | **編輯 > 格式化 > 重新格式化** | Ctrl+Shift+I | Cmd+Shift+I |
| 顯示快速修正 | 燈泡圖示 | Ctrl+T | Cmd+T |
| 摺疊或展開插入點所在的區塊 | **編輯 > 摺疊 > 展開資料夾** | Ctrl+Shift+M | Cmd+Shift+M |
| 摺疊或展開所有區塊 | **編輯 > 摺疊 > 展開所有資料夾** | Ctrl+Shift+L | Cmd+Shift+L |
| 摺疊方法主體 | **編輯 > 摺疊 > 只顯示定義** | Ctrl+Shift+P | Cmd+Shift+P |

### 搜尋與導覽 {#sd-search-and-navigation}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 尋找 | **搜尋 > 尋找** | Ctrl+Shift+F | Cmd+Shift+F |
| 尋找下一個相符項目 | **搜尋 > 尋找下一個** | F3 | F3 |
| 取代 | **搜尋 > 取代** | Ctrl+H | Control+H |
| 移至某一行、型別或檔案 | **搜尋 > 移至** | Ctrl+G | Cmd+G |
| 移至定義 | **搜尋 > 移至定義** | Ctrl+Enter | Cmd+Enter |
| 尋找所有使用處 | **搜尋 > 尋找參考** | F12 | F12 |
| 移至實作 | **搜尋 > 移至實作** | Ctrl+F12 | Cmd+F12 |
| 尋找衍生符號 | **搜尋 > 尋找衍生符號** | F6 | F6 |
| 尋找基底符號 | **搜尋 > 尋找基底符號** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| 移至相符的括號 | **搜尋 > 移至相符的括號** | Ctrl+B | Cmd+B |
| 重新命名符號 | **搜尋 > 重新命名** | Ctrl+R | Cmd+R |
| 設定或移除書籤 | **搜尋 > 設定/取消書籤** | Ctrl+M | Control+M |
| 移至下一個或上一個書籤 | **搜尋 > 下一書籤**、**前一書籤** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### 建置與偵錯 {#sd-building-and-debugging}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 建置方案 | **建置 > 建置方案** | F8 | F8 |
| 重新建置方案 | **建置 > 重新建置方案** | Alt+F8 | Option+F8 |
| 建置或重新建置選取的專案 | **建置**功能表中針對專案的命令 | F9 / Alt+F9 | F9 / Option+F9 |
| 停止正在進行的建置 | **建置 > 放棄建置** | Pause | Pause |
| 執行，或在停住後繼續 | **偵錯 > 執行**、**繼續偵錯** | F5 / F5 | F5 / F5 |
| 不帶偵錯器執行 | **偵錯 > 執行（不偵錯）** | Ctrl+F5 | Control+F5 |
| 執行最後一次建置 | **偵錯 > 執行最後一次成功建置** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 停止程式 | **偵錯 > 終止處理序** | Shift+F5 | Shift+F5 |
| 逐過程、逐陳述式、跳出 | **偵錯 > 逐過程**、**逐陳述式**、**跳出** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| 逐步執行進入該行中的某一個呼叫 | **逐步執行特定函式** | Shift+Alt+F11 | Shift+Option+F11 |
| 設定或移除中斷點 | **偵錯 > 設定中斷點** | F7 | F7 |
| 偵錯時執行到插入號所在的行（從 6.0.1 起） | **執行到游標處** | Ctrl+F10 | Cmd+F10 |
| 執行到插入號所在的行並忽略中斷點 | **強制執行至游標處** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| 在程式停止時查看某個值 | **快速監看式** | Shift+F9 | Shift+F9 |
| 把程式碼傳送到 [C# 或 F# 互動視窗](interactive.md) | **編輯 > 傳送到 C# 互動視窗**、**傳送到 F# 互動視窗** | Alt+Enter | Option+Enter |
| 監看運算式 | **偵錯 > 新增監看運算式** | Ctrl+F7 | Cmd+F7 |

### 視窗與面板 {#sd-windows-and-pads}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 顯示「屬性」面板 | **檢視 > 屬性** | F4 | F4 |
| 顯示終端機 | **檢視 > 終端機** | `` Ctrl+` `` | `` Control+` `` |
| 啟動另一個終端機 | **檢視 > 新增終端機** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 移至下一個或上一個索引標籤 | **視窗 > 下一個視窗**、**前一個視窗** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| 讓預覽索引標籤保持開啟 | **視窗 > 讓索引標籤保持開啟** | Ctrl+Alt+Home | Cmd+Option+Home |
| 內容說明 | **說明 > 內容說明** | F1 | F1 |
| 說明主題 | **說明 > 說明主題** | Alt+F1 | Option+F1 |

## Rider 配置 {#rider}

這裡只列出在此配置中設有按鍵的命令。

### 檔案 {#rider-files}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 建立檔案 | **檔案 > 新增 > 檔案** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| 開啟檔案 | **檔案 > 開啟 > 檔案** | Ctrl+O | Cmd+O |
| 開啟專案或方案 | **檔案 > 開啟 > 專案/方案** | Ctrl+Shift+O | Cmd+Shift+O |
| 儲存 | **檔案 > 儲存** | Ctrl+S | Cmd+S |
| 全部儲存 | **檔案 > 全部儲存** | Ctrl+Shift+S | Cmd+Shift+S |
| 關閉檔案 | **檔案 > 關閉 > 檔案** | Ctrl+F4 | Cmd+F4 |
| 關閉方案 | **檔案 > 關閉 > 方案** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 列印 | **檔案 > 列印** | Ctrl+P | Cmd+P |

### 編輯 {#rider-editing}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 復原、重做 | **編輯 > 復原**、**編輯 > 重做** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 剪下、複製、貼上 | **編輯 > 剪下**、**複製**、**貼上** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 從剪貼簿記錄貼上 | **編輯 > 插入 > 從剪貼簿環貼上** | Ctrl+Shift+V | Cmd+Shift+V |
| 插入新的 GUID | **編輯 > 插入 > 插入新 GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| 全選 | **編輯 > 全選** | Ctrl+A | Cmd+A |
| 用程式碼包圍選取範圍 | **編輯 > 格式化 > 用…包圍** | Ctrl+Alt+T | Cmd+Option+T |
| 把選取範圍註解掉 | **編輯 > 格式化 > 將區域設為註解** | Ctrl+/ | Cmd+/ |
| 縮排 | **編輯 > 格式化 > 縮排** | Ctrl+Alt+I | Cmd+Option+I |
| 重新格式化 | **編輯 > 格式化 > 重新格式化** | Ctrl+Alt+L | Cmd+Option+L |
| 顯示快速修正 | 燈泡圖示 | Alt+Enter | Option+Enter |
| 摺疊或展開插入點所在的區塊 | **編輯 > 摺疊 > 展開資料夾** | Ctrl+. | Cmd+. |
| 摺疊或展開所有區塊 | **編輯 > 摺疊 > 展開所有資料夾** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| 摺疊方法主體 | **編輯 > 摺疊 > 只顯示定義** | Ctrl+Shift+P | Cmd+Shift+P |

### 搜尋與導覽 {#rider-search-and-navigation}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 尋找 | **搜尋 > 尋找** | Ctrl+Shift+F | Cmd+Shift+F |
| 尋找下一個相符項目 | **搜尋 > 尋找下一個** | F3 | F3 |
| 取代 | **搜尋 > 取代** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| 移至某一行、型別或檔案 | **搜尋 > 移至** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| 移至定義 | **搜尋 > 移至定義** | Ctrl+B | Cmd+B |
| 移至型別的定義 | **移至型別定義** | Ctrl+Shift+B | Cmd+Shift+B |
| 尋找所有使用處 | **搜尋 > 尋找參考** | Alt+F7 | Option+F7 |
| 移至實作 | **搜尋 > 移至實作** | Ctrl+Alt+B | Cmd+Option+B |
| 尋找衍生符號 | **搜尋 > 尋找衍生符號** | F6 | F6 |
| 尋找基底符號 | **搜尋 > 尋找基底符號** | Ctrl+U | Cmd+U |
| 移至相符的括號 | **搜尋 > 移至相符的括號** | Ctrl+Shift+M | Cmd+Shift+M |
| 上一步、下一步 | **回退**、**向前** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| 重新命名符號 | **搜尋 > 重新命名** | Shift+F6 | Shift+F6 |
| 設定或移除書籤 | **搜尋 > 設定/取消書籤** | F11 | F11 |

### 建置與偵錯 {#rider-building-and-debugging}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 建置方案 | **建置 > 建置方案** | Ctrl+F9 | Cmd+F9 |
| 停止正在進行的建置 | **建置 > 放棄建置** | Pause | Pause |
| 執行，或在停住後繼續 | **偵錯 > 執行**、**繼續偵錯** | Shift+F9 / F9 | Shift+F9 / F9 |
| 不帶偵錯器執行 | **偵錯 > 執行（不偵錯）** | Shift+F10 | Shift+F10 |
| 執行最後一次建置 | **偵錯 > 執行最後一次成功建置** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 停止程式 | **偵錯 > 終止處理序** | Ctrl+F2 | Cmd+F2 |
| 附加至執行中的程式 | **偵錯 > 附加至處理序** | Ctrl+Alt+F5 | – |
| 逐過程、逐陳述式、跳出 | **偵錯 > 逐過程**、**逐陳述式**、**跳出** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| 逐步執行進入該行中的某一個呼叫 | **逐步執行特定函式** | Shift+F7 | Shift+F7 |
| 設定或移除中斷點 | **偵錯 > 設定中斷點** | Ctrl+F8 | Cmd+F8 |
| 偵錯時執行到插入號所在的行（從 6.0.1 起） | **執行到游標處** | Alt+F9 | Option+F9 |
| 執行到插入號所在的行並忽略中斷點 | **強制執行至游標處** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| 在程式停止時查看某個值 | **快速監看式** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| 把程式碼傳送到 [C# 或 F# 互動視窗](interactive.md) | **編輯 > 傳送到 C# 互動視窗**、**傳送到 F# 互動視窗** | Ctrl+\\ | Cmd+\\ |
| 監看運算式 | **偵錯 > 新增監看運算式** | Ctrl+F7 | Cmd+F7 |

### 視窗與面板 {#rider-windows-and-pads}

| 要做什麼 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 顯示「屬性」面板 | **檢視 > 屬性** | F4 | F4 |
| 顯示「專案」面板 | **檢視 > 專案** | Alt+1 | Cmd+1 |
| 顯示「輸出」面板 | **檢視 > 輸出** | Alt+4 | Cmd+4 |
| 顯示「大綱」面板 | **檢視 > 大綱** | Alt+7 | Cmd+7 |
| 顯示錯誤清單 | **檢視 > 錯誤清單** | Alt+6 | Cmd+6 |
| 顯示「搜尋結果」面板 | **檢視 > 工具 > 搜尋結果** | Alt+3 | Cmd+3 |
| 顯示「書籤」面板 | **檢視 > 工具 > 書籤** | Shift+F11 | Shift+F11 |
| 顯示「單元測試」面板 | **檢視 > 工具 > 單元測試** | Alt+Shift+8 | Cmd+Shift+8 |
| 顯示「Git 變更」面板 | **檢視 > Git 變更** | Alt+0 | Cmd+0 |
| 開啟 Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| 顯示偵錯器面板：中斷點、呼叫堆疊、執行緒 | **檢視 > 偵錯** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| 顯示終端機 | **檢視 > 終端機** | Alt+F12 | Option+F12 |
| 啟動另一個終端機 | **檢視 > 新增終端機** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 移至下一個或上一個索引標籤 | **視窗 > 下一個視窗**、**前一個視窗** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| 讓預覽索引標籤保持開啟 | **視窗 > 讓索引標籤保持開啟** | Ctrl+Alt+Home | Cmd+Option+Home |
| 開啟選項 | **工具 > 選項** | Ctrl+Alt+S | Cmd+Option+S |
| 內容說明 | **說明 > 內容說明** | F1 | F1 |
| 說明主題 | **說明 > 說明主題** | Alt+F1 | Option+F1 |

## macOS {#macos}

在表格中，macOS 欄依 Mac 上的名稱列出按鍵。凡是 Command 鍵可用的地方，Control 鍵也可用，因此 macOS 為自己保留 Command 組合的按鍵以 Control 書寫。

- 在按住 Fn 之前，或在 macOS 的鍵盤設定中開啟**將 F1、F2 等鍵用作標準功能鍵**之前，F 鍵控制的是 Mac 本身。
- macOS 按 F11 顯示桌面。請在鍵盤設定中變更該按鍵，或替指令指定其他按鍵。
- Mac 鍵盤沒有 Pause 或 Break 鍵。

## Linux {#linux}

Linux 的按鍵與 Windows 相同。桌面環境可能在 OpenDevelop 收到之前就佔用某個按鍵。例如在 Ubuntu 上，Ctrl+Alt+T 開啟終端機，Ctrl+Alt+L 可能鎖定螢幕，Ctrl+Alt+F10 不會傳到程式，Ctrl+Alt+Left 和 Ctrl+Alt+Right 可能切換工作區，Alt+F7、Alt+F8 和 Alt+F10 用於移動、調整大小和最大化視窗。請在**工具 > 選項 > 一般 > 鍵盤**中替指令指定其他按鍵，或變更桌面的快捷鍵。

## Windows {#windows}

AltGr 加字母一律輸入對應的字元。需要使用 Ctrl+Alt 快捷鍵時，請按左側的 Alt 鍵。
