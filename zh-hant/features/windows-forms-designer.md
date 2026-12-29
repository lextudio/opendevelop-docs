---
title: 'Windows Forms 視覺化設計工具，支援 Windows、macOS 和 Linux'
description: 免費開源的 Windows Forms 視覺化設計工具，在 macOS 和 Linux 上也能執行。把控制項拖曳到表單上，程式碼存放在 Designer.cs 檔案裡。
---

# Windows Forms 設計工具，支援 Windows、macOS 和 Linux

OpenDevelop 內建 Windows Forms 視覺化設計工具。它直接讀寫表單的 `.Designer.cs` 檔案，沒有自己的專用格式。

![設計工具中的表單，選取了新按鈕並顯示其屬性](../manual/images/designer-properties.png)

## 可以做什麼 {#what-you-can-do}

- 從**工具箱**把控制項拖曳到表單上。
- 在**屬性**面板中修改控制項，每次修改都會成為 `InitializeComponent` 裡的程式碼。
- 從事件清單加入事件處理常式。
- 在一處設定字型、大小和樣式。
- 從專案的資源中選擇圖片，不需要先建置，表單就會顯示它。
- 在容器和表單之間移動和貼上控制項。
- 設定 `ToolTip` 或 `ErrorProvider` 為控制項提供的文字。

操作步驟，以及在哪個系統上試過什麼，請見手冊的[視覺化設計工具](../manual/designers.md#windows-forms)。

## 在 macOS 和 Linux 上使用 {#on-macos-and-linux}

微軟的 Windows Forms 只能在 Windows 上執行。在 macOS 和 Linux 上，專案必須使用開源架構 OpenAvalon，它能在這些系統上執行 Windows Forms。許多程式只需要修改專案檔中的一行，請見[移轉 Windows Forms 程式](../ui-framework/migrating.md#windows-forms)，該頁也列出了需要額外處理的部分。

![在 macOS 上顯示的範例表單](../ui-framework/images/winforms-after.png)

## 注意事項 {#good-to-know}

一次修改只會變動與它有關的陳述式，順序與 Visual Studio 寫出的相同。在既有表單上試用之前，請先提交程式碼。

下一步：[安裝 OpenDevelop](../manual/installation.md)。
