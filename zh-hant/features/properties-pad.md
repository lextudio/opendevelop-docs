---
title: 'WPF 與 Windows Forms 屬性編輯器，支援 Windows、macOS 和 Linux'
description: 在免費的 OpenDevelop 中設定字型、色彩、漸層、大小和邊界，不必手寫數值，WPF 視窗和 Windows Forms 表單都能用。
---

# WPF 與 Windows Forms 屬性編輯器

在設計檢視中選取元素後，OpenDevelop 的**屬性**面板會列出可以修改的內容。字型、色彩和版面配置在這裡有了專用的編輯器，WPF 視窗和 Windows Forms 表單使用相同的介面。

## 可以做什麼 {#what-you-can-do}

- **字型：** [在一處](../manual/designers.md#font-area)選擇字型、大小和樣式。
- **色彩：** [在屬性下方](../manual/designers.md#brush-area)選取色彩或輸入數值，設計檢視會立即更新。
- **漸層：** 為 WPF 元素設定包含多個色彩的筆刷，並在漸層列中移動它們。
- **大小和位置：** [在一行中](../manual/designers.md#layout-area)輸入兩個數字。WPF 沒有位置這一行，但有對齊按鈕。
- **邊界：** `Margin` 和 `Padding` 的每一邊各有一個方塊，也可以在一個方塊中輸入 `8,4`，一次設定四邊。
- **事件：** 在事件旁邊輸入處理常式的名稱，設計工具就會[寫好方法](../manual/designers.md#event-names)。

每次變更都可以用一次**復原**取消。

## 程式碼會如何變化 {#what-becomes-of-your-code}

屬性面板沒有自己的專用格式。在 WPF 視窗中，變更會寫成 XAML 中的屬性或元素；在表單中，變更會寫成 `InitializeComponent` 中的一行程式碼，例如使用有名稱的色彩：

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## 注意事項 {#good-to-know}

- Windows Forms 的色彩只是單一色彩，所以這個編輯器不為它提供漸層和影像。
- 使用微軟 WPF 或 Windows Forms 的專案，只有在 Windows 上才能顯示設計檢視。在 macOS 和 Linux 上，專案必須使用 [OpenAvalon](../ui-framework/migrating.md)。
- 我用 6.0.0 的測試版，在搭載 Apple 晶片的 macOS 上試過這些編輯器。手冊寫明了[試過什麼、沒有試過什麼](../manual/designers.md#brush-area)。

另請參閱 [WPF 設計工具](wpf-designer.md)和 [Windows Forms 設計工具](windows-forms-designer.md)。

下一步：[安裝 OpenDevelop](../manual/installation.md)。
