---
title: 'WPF 視覺化設計工具，支援 Windows、macOS 和 Linux'
description: 免費開源的 WPF 視覺化設計工具，在 macOS 和 Linux 上也能執行。拖放控制項、設定屬性與事件，直接修改 XAML。
---

# WPF 設計工具，支援 Windows、macOS 和 Linux

OpenDevelop 內建 WPF 視窗的視覺化設計工具。設計畫面與 XAML 並排顯示，在設計工具裡的修改會直接寫入 XAML 檔案。

![設計工具中的 WPF 視窗，旁邊是工具箱](../manual/images/designer-tools.png)

## 可以做什麼 {#what-you-can-do}

- 從**工具箱**把控制項拖曳到視窗上。
- 輸入 XAML 時，設計畫面會[隨著輸入更新](../manual/designers.md#live-design)。
- 在設計畫面或**大綱**中選取元素，在**屬性**面板中修改。
- 加入事件處理常式：設計工具會在 XAML 中寫入屬性，並在程式碼中產生空的方法。支援 C# 和 Visual Basic，也支援 F#。
- 透過 XAML 熱重新載入，在執行中的程式裡查看修改結果。

操作步驟請見手冊的[視覺化設計工具](../manual/designers.md)。

## 支援哪些專案 {#which-projects-work-where}

| 專案使用 | Windows | macOS 和 Linux |
|---|---|---|
| 微軟 WPF | 由微軟 WPF 繪製 | 無法顯示，因為微軟 WPF 只能在 Windows 上執行 |
| [OpenAvalon](../ui-framework/README.md) | 支援 | 支援 |

OpenAvalon 是開源架構，能在這三個系統上執行 WPF 程式。許多程式只需要修改專案檔的第一行，XAML 和 C# 檔案都不必更動。[移轉 WPF 程式](../ui-framework/migrating.md)以範例示範做法，並列出需要額外處理的部分。

![改用 OpenAvalon 後，在 macOS 上顯示的同一個視窗](../ui-framework/images/wpf-after.png)

## 常見問題 {#questions}

### 設計工具免費嗎？ {#is-the-designer-free}

免費。OpenDevelop 採用 MIT 授權，商業開發也可以使用。

### 可以在 Mac 上設計 WPF 視窗嗎？ {#can-i-design-a-wpf-window-on-a-mac}

可以，前提是專案使用 OpenAvalon。從零開始的做法請見[第一個 OpenAvalon 程式](../ui-framework/first-program.md)。

下一步：[安裝 OpenDevelop](../manual/installation.md)。
