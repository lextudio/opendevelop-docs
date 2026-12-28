# UI 框架

OpenAvalon 將熟悉的 WPF 應用程式模型帶到桌面、行動裝置和瀏覽器。OpenDevelop 使用 OpenAvalon，讓以 WPF 建構的 IDE 執行於 Windows、macOS 和 Linux。OpenAvalon 是預覽版軟體，請先在目標平台上測試自己的應用程式。

[探索 OpenAvalon](/zh-hant/openavalon/)，了解它在每個平台上提供什麼。

## 從這裡開始 {#start-here}

1. [你的第一個 OpenAvalon 程式](first-program.md)：建立一個小程式並在你的系統上執行。
2. [移轉 WPF 或 Windows Forms 程式](migrating.md)：一步一步修改現有專案。
3. [OpenAvalon](openavalon.md)：它提供什麼，包括 XAML 編譯、行動裝置和瀏覽器主機、協助工具和列印。
4. [使用 OpenAvalon 套件](use-openavalon.md)：加入套件來源並開啟 XAML 原始碼產生器。

## 它由什麼組成 {#what-it-is-made-of}

OpenAvalon 在 Windows、macOS 和 Linux 上執行 WPF 程式和 Windows Forms 程式，在 iOS、Android 和瀏覽器（WebAssembly）中執行 WPF 程式。一個程式可以用 WPF、Windows Forms 或兩者。它們底下的圖形引擎用 Metal、Vulkan 或 Direct3D 12 繪製，在瀏覽器中用 WebGPU。你通常不需要自己選擇這些部分：`OpenAvalon.Sdk` 會把它們帶進來。

OpenAvalon 與 OpenDevelop 一樣由 LeXtudio 維護。它自己的程式碼使用 [MIT 授權](https://github.com/lextudio/openavalon/blob/main/LICENSE)（英文）。它包含的專案及其授權列在[第三方聲明](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md)（英文）中。

## 它從哪裡來 {#where-it-comes-from}

OpenAvalon 整合了 Wiesław Šoltés 的三個開放原始碼專案的程式碼：LibreWPF、LibreWinForms 和 ProGPU。它們使用 MIT 授權，我們很感謝。LeXtudio 加入自己的設計和修補，吸收這些專案的新成果，把自己的變更提交回去，並發布彼此搭配的套件。

## 與 Microsoft 的 WPF 和 Windows Forms 相比 {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| 系統 | Windows | Windows、macOS 和 Linux |
| 狀態 | 受支援的產品 | 預覽版 |
| 是否為 .NET SDK 的一部分 | 是 | 否，專案檔指定 `OpenAvalon.Sdk` 套件 |
| 列印和協助工具 | 支援 | 因發行版和平台而異；見 [OpenAvalon](openavalon.md) |

OpenDevelop 兩者都支援。新專案可以考慮直接從 `OpenAvalon.Sdk` 開始，即使程式首先以 Windows 為目標：它與 OpenDevelop 搭配得最好。IDE 內建專案範本，設計檢視在 Windows、macOS 和 Linux 上都能用，程式日後也可以在其他系統上執行。如何開始請見[你的第一個 OpenAvalon 程式](first-program.md)。

如果你需要的是受支援的產品，而不是預覽版，請選擇 Microsoft 的版本。使用 Microsoft 版本的專案，其設計檢視僅在 Windows 上可用。

## 取得協助 {#getting-help}

歡迎以 [OpenDevelop 的 GitHub issue](https://github.com/lextudio/OpenDevelop/issues) 的形式提問、提建議和回報缺陷，無論它們與 IDE 有關還是與 OpenAvalon 有關。請註明套件版本、作業系統和架構，以及可重現問題的小程式。
