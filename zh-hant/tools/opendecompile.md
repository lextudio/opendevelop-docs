# OpenDecompile {#opendecompile}

OpenDecompile 開啟 .NET 組件，並把它們顯示為 C#。它就是 OpenDevelop 的 ILSpy 增益集，單獨執行，不帶 IDE。請先讀[獨立工具](README.md)了解它的狀態：它只在 Apple 晶片的 macOS 上建置並試過，目前沒有可下載的內容。圖示來自 [Project Roma](https://github.com/lextudio/project-roma)（英文），使用 MIT 授權。

## 可以做什麼 {#what-you-can-do}

- 開啟組件，在**組件**面板中瀏覽它。
- 在**搜尋**面板中搜尋，在**分析**面板中尋找某項在哪裡被使用。
- 在編輯器中閱讀反編譯後的程式碼。
- 使用 ILSpy 的**檔案**、**檢視**和**視窗**功能表。
- 選擇介面語言。它像在 IDE 中一樣跟隨系統，語言也相同。

它的用法與 ILSpy 相同：組件以樹狀結構列在單獨的面板中。在 IDE 裡，組件則顯示為專案，但功能相同，請見[用 OpenDevelop 取代 ILSpy](../manual/ilspy.md)。

## 沒有的功能 {#what-it-does-not-have}

沒有專案、沒有建置，也沒有偵錯工具。文字編輯器只用來顯示程式碼。

## 沒有試過的內容 {#not-tried}

- Windows 和 Linux。
- [那一頁](../manual/ilspy.md#not-tried)列為沒有試過的所有內容。
