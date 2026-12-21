# OpenAvalon

[OpenAvalon](/zh-hant/openavalon/) 是由 LeXtudio 開發的開放原始碼 .NET UI 框架。它將熟悉的 WPF 應用程式模型帶到桌面、行動裝置和瀏覽器。OpenDevelop 使用 OpenAvalon，其他應用程式也能獨立使用它。開發套件為預覽版本，相容性取決於應用程式和平台。

OpenAvalon 建立在 Microsoft WPF 以及 LibreWPF、LibreWinForms 和 ProGPU 的工作之上。感謝這些專案的維護者和貢獻者打下的基礎。

## 使用 OpenAvalon 還是 nuget.org 上的套件？ {#openavalon-or-the-packages-on-nugetorg}

OpenAvalon 獨立開發，並以 `OpenAvalon.*` 套件名稱發行於 GitHub Packages。nuget.org 上的 LibreWPF 和 LibreWinForms 是獨立發行的版本。請選擇適合專案的套件，並遵循對應專案的安裝和相容性說明。OpenDevelop 使用 OpenAvalon 套件。

## 文字如何繪製 {#how-text-is-drawn}

在可攜式平台上，OpenAvalon 圖形堆疊使用可用的平台和繪製路徑來呈現文字。字型與輸入法的可用性因平台而異。OpenDevelop 的設定請見[字型、色彩和佈景主題](../manual/appearance.md#editor-font)。

## 擴充能力 {#features-that-are-not-in-the-main-projects}

- **XAML 原始碼產生器：**在建置時將 XAML 編譯成程式碼，並在指定資料型別時支援具型別的繫結路徑。
- **NativeAOT：**結合編譯時 XAML，探索支援之應用程式路徑的原生發行；並非所有 WPF 功能和相依項目都適合裁剪或 AOT。
- **F#：**在 F# 專案中使用產生的 XAML。
- **行動裝置和瀏覽器：**使用 SDK 的 iOS、Android 和瀏覽器進入點執行共用應用程式。瀏覽器繪製使用 WebGPU。
- **協助工具：**平台橋接將 WPF 自動化對等項目連接到原生協助工具 API；涵蓋範圍因平台而異，請使用目標輔助技術測試應用程式。

請參閱 [OpenAvalon 範例](https://github.com/lextudio/openavalon/tree/main/samples)了解具體設定。

## 取得套件 {#get-the-packages}

[使用 OpenAvalon 套件](use-openavalon.md)介紹套件來源、SDK 版本和 XAML 原始碼產生器。

## 回報問題 {#report-a-problem}

請在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue，並註明套件版本、作業系統、架構和可重現問題的小程式。
