# 字型、色彩與主題

## IDE 的主題 {#theme-of-the-ide}

在**工具 > 選項 > 一般 > IDE 主題**中選擇視窗和功能表的主題：Visual Studio Light、Dark 或 Blue。

從 6.0.0 RC11 起，在 Windows 上，視窗和對話方塊的標題列會跟隨主題；在 Windows 10 上只區分淺色和深色。在 Linux 上，如果桌面環境允許程式自己決定，標題列也會跟隨主題。這一點我沒有試過。

從 6.0.0 RC12 起，macOS 上對話方塊的標題列也會依主題顯示為淺色或深色。以前它跟隨系統。

在 macOS 上，**工具 > 選項 > 一般 > macOS Window** 決定功能表是否放在 macOS 功能表列，以及視窗是否半透明。

## 提問和警告 {#message-boxes}

從 6.0.0 RC12 起，提問和警告的對話方塊會跟隨主題。按 Y 或 N 可以回答「是」或「否」，按 Ctrl+C 可以複製文字，例如用於回報問題。按 Esc 表示取消，但只有**是**和**否**的提問會保持開啟。這一點我還沒有試過。

## 編輯器字型 {#editor-font}

在**工具 > 選項 > 文字編輯器 > 一般**中選擇字型和大小。同一頁可以開啟連字。編輯器字型不會改變功能表和窗格。

預設是 OpenDevelop 隨附的 OpenMono，所以不需要另外安裝。終端機有自己的字型，位於**工具 > 選項 > 一般 > 終端機**。

在 6.0.0 RC7 及更早版本中，如果電腦上的字型很多，開啟帶有字型清單的頁面可能佔用數 GB 記憶體。從 RC8 起，佔用會少得多。

要使用其他字型，請先安裝到作業系統中：

- Windows：在字型檔案的快顯功能表中選擇**安裝**。
- macOS：用「字體簿」開啟檔案。
- Linux：把檔案複製到 `~/.local/share/fonts` 並執行 `fc-cache`。

如果清單中沒有該字型，請重新啟動 OpenDevelop。請選擇等寬字型，否則程式碼的欄位不會對齊。字型中沒有的字元（例如中文或表情符號）會用另一個字型顯示。

請注意

- 在 Windows 上，OpenDevelop 使用 ClearType。
- 在 macOS 上，OpenDevelop 對編輯器、功能表和窗格中的小字使用 Core Text。
- 在 Linux 上，OpenDevelop 使用 FreeType。如果缺少系統的 FreeType 程式庫，OpenDevelop 會使用內建的轉譯器。

## 程式碼的色彩 {#colors-of-the-code}

**工具 > 選項 > 文字編輯器 > 語法主題**選擇所有有上色的檔案（包括 C#）中程式碼的色彩。你為淺色 IDE 主題選一個主題，為深色的選一個。編輯器會隨 IDE 在兩者之間切換，新的選擇立即生效。

| 適用於 | 主題 |
|---|---|
| 淺色 IDE 主題 | AtomOneLight、HighContrastLight、Light、LightPlus（預設）、QuietLight、SolarizedLight、VisualStudioLight |
| 深色 IDE 主題 | Abbys、AtomOneDark、Dark、DarkPlus（預設）、DimmedMonokai、Dracula、HighContrastDark、KimbieDark、Monokai、OneDark、Red、SolarizedDark、TomorrowNightBlue、VisualStudioDark |

主題也會為語言服務辨識的名稱上色，例如類別、方法、參數和欄位。

### 自己的語法主題 {#your-own-syntax-themes}

自訂語法主題是 6.0.0 RC3 的新功能。它們在**工具 > 選項 > 文字編輯器 > 自訂語法主題**頁面。每個主題有一個名稱，會一直保留到你刪除它。它會出現在**語法主題**下的淺色或深色一側，顯示為「*名稱* (custom)」。

要修改你喜歡的主題中的某些色彩：

1. 在**語法主題**下選擇該主題。
2. 在**自訂語法主題**上選擇**複製目前主題...**，並為複本命名。
3. 選擇**編輯色彩...**。每個項目（例如註解、Keyword 或 class name）有一個色彩（`#RRGGBB`）、一個**粗體**方塊和**重設**。色彩留空則保留主題的色彩。
4. 在**語法主題**下選擇該複本。

要引入其他編輯器的主題，請在**自訂語法主題**上選擇**匯入...**，並為主題命名。每次匯入都會建立新的主題。可匯入的內容：

| 檔案 | 說明 |
|---|---|
| Visual Studio `.vssettings` | 程式碼的色彩。Plain Text 的背景決定是淺色還是深色。設為自動的色彩取自 Visual Studio Light 或 Dark 主題。 |
| Visual Studio `.vstheme` | 只有 Text Editor 的色彩。此格式沒有粗體，所以不會有粗體。 |
| VS Code 色彩主題 `.json` | 由它的 `type` 決定淺色或深色。主題沒有指定色彩的程式碼種類，會使用 Light+ 或 Dark+ 的色彩，而不是一般文字色彩。 |

不會讀取 VS Code 擴充功能（`.vsix`）。請將它解壓縮，再匯入其中 `themes` 資料夾裡的 `.json` 檔案。`.tmTheme` 檔案也不會讀取。

**重新命名**和**刪除**在同一頁；刪除前會先詢問。如果你刪除正在使用的主題，編輯器會回到 LightPlus 或 DarkPlus。

這些步驟是在 macOS 上的 6.0.0 RC3 中透過 IDE 的自動化驗證的，不是手動操作。**編輯色彩**視窗本身沒有開啟過。

**工具 > 選項 > 文字編輯器 > 醒目提示**用來修改程式碼周圍的色彩：背景和一般文字、選取範圍、行號、標記和欄尺規。它的匯入按鈕會從 Visual Studio `.vssettings` 檔案取得這些色彩，並忽略程式碼的色彩。匯入功能沒有試過。

這些設定只改變色彩。程式碼完成、錯誤和導覽並不依賴它們。

## 如果檔案沒有顏色 {#if-a-file-has-no-colors}

檔案的語言依副檔名辨識，所以請先檢查副檔名。受限模式中的方案只有基本上色；請見[第一個專案](first-project.md#open-a-project-you-already-have)。
