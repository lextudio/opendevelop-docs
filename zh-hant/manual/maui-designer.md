# .NET MAUI 設計工具

.NET MAUI 設計工具在 macOS、Windows 和 Linux 上，將 MAUI 頁面顯示為一張可以修改的畫面。

> **全新的預覽版。**這個增益集包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 發行版本中，適用於 OpenDevelop 6.0.0 及更新版本。請依照[額外的增益集](extra-addins.md)的說明，從**增益集管理器**安裝。繪製頁面的程式是採用 GPL 3.0 授權的獨立程式；套件中指明了其原始碼。

## 需要什麼 {#what-you-need}

- **macOS：**不需要其他東西。
- **Windows：**[Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8。
- **Linux：**GTK 4.12 或更新版本。

沒有 Windows App Runtime 或 GTK 時，可以編輯頁面的 XAML，但不會繪製頁面。

## 設計頁面 {#design-a-page}

開啟 MAUI 頁面的 `.xaml` 檔案，選擇**設計**檢視。

- 按一下元素即可選取。**屬性**窗格和**文件大綱**會跟著更新。
- 將元素從**工具箱**拖曳到頁面中。
- 拖曳元素即可移動。拖曳控制點即可改變大小。在堆疊版面配置中，移動會改變順序。
- 刪除、剪下、複製、貼上和復原可透過按鍵和右鍵功能表使用。
- 按兩下文字即可就地修改。
- 畫面上方的清單提供手機、平板和桌面的尺寸，以及淺色和深色佈景主題。

每項變更都會寫入頁面的 XAML。

## 已知問題 {#known-issues}

- 當畫面與 XAML 並排顯示時，要按一下 XAML 之後，它才會顯示變更。變更不會遺失。
- MAUI XAML 沒有自動完成。
- 不包含 Android 模擬器和 iOS 模擬器中的預覽。
- 在兩個縮放比例不同的螢幕上，其中一個螢幕的畫面可能顯得模糊。

## 試過什麼 {#what-was-tried}

開發者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用增益集管理器安裝了這個增益集。頁面以 GTK 繪製，選取了一個按鈕、變更其文字並儲存檔案。在 Windows 上，他們使用發行前不久的組建，用滑鼠選取、移動和調整按鈕大小，並執行復原。在 macOS 上，他們在 OpenDevelop 6.0.1 中試過較早的組建。我沒有試過這個增益集。
