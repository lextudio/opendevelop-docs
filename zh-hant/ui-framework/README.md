# UI 框架

OpenAvalon 將熟悉的 WPF 應用程式模型帶到桌面、行動裝置和瀏覽器。OpenDevelop 使用 OpenAvalon，讓以 WPF 建構的 IDE 執行於 Windows、macOS 和 Linux。OpenAvalon 是預覽版軟體，請先在目標平台上測試自己的應用程式。

[探索 OpenAvalon](/zh-hant/openavalon/)，或繼續閱讀它與 LibreWPF、LibreWinForms 和 ProGPU 的關係。

## 從這裡開始 {#start-here}

1. [你的第一個 LibreWPF 程式](first-program.md)：建立一個小程式並在你的系統上執行。
2. [移轉 WPF 或 Windows Forms 程式](migrating.md)：一步一步修改現有專案。
3. [OpenAvalon](openavalon.md)：建立在 LibreWPF 之上的工作，包括 XAML 編譯、行動裝置主機和協助工具。
4. [使用 OpenAvalon 套件](use-openavalon.md)：加入套件來源並開啟 XAML 原始碼產生器。

## 四個專案 {#the-four-projects}

![程式使用 LibreWPF、LibreWinForms 或兩者。兩者都用 ProGPU 繪圖，ProGPU 使用 Metal、Vulkan 或 Direct3D 12。](../../ui-framework/diagrams/projects.svg)

| 專案 | 說明 |
|---|---|
| [LibreWPF](https://github.com/wieslawsoltes/LibreWPF)（英文） | 適用於 Windows、macOS 和 Linux 的 WPF |
| [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms)（英文） | 適用於 Windows、macOS 和 Linux 的 Windows Forms |
| [ProGPU](https://github.com/wieslawsoltes/ProGPU)（英文） | 兩者底層的圖形引擎 |
| [OpenAvalon](https://github.com/lextudio/openavalon)（英文） | LeXtudio 獨立維護的 UI 框架，建立在其他專案的工作之上 |

LibreWPF、LibreWinForms 和 ProGPU 由 Wiesław Šoltés 主導，套件在 [nuget.org](https://www.nuget.org/packages/LibreWPF.Sdk)（英文）上。OpenAvalon 由 LeXtudio 經營，與 OpenDevelop 相同。本節把前三者稱為*主要專案*。它們全部採用 MIT 授權。

### LibreWPF {#librewpf}

LibreWPF 以微軟 WPF 的原始碼為起點。它保留以 C# 撰寫的部分：版面配置、控制項、資料繫結、樣式和 XAML。Wiesław Šoltés 選擇 ProGPU 來跨平台呈現這層 WPF。這是一個很強的架構選擇：它建立在 WPF 現有的應用程式模型上，同時給它一個跨平台的圖形引擎。現有的 XAML、程式碼和程式庫常常可以重複使用，但相容性取決於應用程式。

### LibreWinForms {#librewinforms}

LibreWinForms 對 Windows Forms 做同樣的事。它保留控制項和應用程式模型，取代對 Windows 使用者介面和 GDI+ 的呼叫。LibreWPF 和 LibreWinForms 可以在同一個程式中一起使用。

### ProGPU {#progpu}

ProGPU 用圖形處理器繪製圖形、文字和影像。它使用 WebGPU，可在 Metal、Vulkan 和 Direct3D 12 之上運作。你通常不需要直接使用 ProGPU：LibreWPF 和 LibreWinForms 會附帶它。

## 與微軟的 WPF 和 Windows Forms 比較 {#compared-with-microsofts-wpf-and-windows-forms}

| | 微軟 | LibreWPF 和 LibreWinForms |
|---|---|---|
| 系統 | Windows | Windows、macOS 和 Linux |
| 狀態 | 有支援的正式產品 | 預覽版 |
| 是否屬於 .NET SDK | 是 | 否，由專案檔指定 NuGet 套件 |
| 列印和協助工具 | 支援 | 依發行版本和平台而異；請見 [OpenAvalon](openavalon.md) |

如果你的程式只需要在 Windows 上執行，請繼續使用微軟的版本。OpenDevelop 兩者都能搭配使用。使用微軟版本的專案，其設計檢視只能在 Windows 上使用。

## 取得協助 {#getting-help}

歡迎以 GitHub issue 提出問題、想法和錯誤回報：

- 如果與 IDE 有關，或你不確定，請到 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues)（英文）；
- 如果是使用上游 LibreWPF、LibreWinForms 或 ProGPU 套件時發生，請到 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF/issues)（英文）、[LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms/issues)（英文）或 [ProGPU](https://github.com/wieslawsoltes/ProGPU/issues)（英文）；
- 如果是使用 OpenAvalon 套件時發生，同樣請到 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues)（英文）。
