---
title: 認識 OpenAvalon
description: 認識 OpenAvalon：WPF 和 Windows Forms 的開放原始碼發行版，將熟悉的程式設計模型帶到更多平台。
---

# 認識 OpenAvalon

**熟悉的 WPF，更多可能。**

OpenAvalon 是 WPF 和 Windows Forms 的開放原始碼發行版，由 LeXtudio 維護。它把 LibreWPF、LibreWinForms 和 ProGPU 這些開放原始碼專案整合在一起，並加入我們自己的設計和修補，讓開發者能在桌面、行動裝置和 Web 上運用既有的 XAML 和 .NET 經驗。

## 從熟悉的地方出發 {#a-familiar-place-to-start}

使用 XAML、控制項、版面配置、樣式和資料繫結建立應用程式。探索 Windows、macOS 和 Linux 桌面，以及 iOS、Android 和瀏覽器中的 WebAssembly。同一個檢視可在多個目標之間共用，同時讓應用程式適應各平台與螢幕。

OpenDevelop 使用 OpenAvalon，讓以 WPF 建構的 IDE 執行於 Windows、macOS 和 Linux。它是用 OpenAvalon 建置的一個應用程式；你的應用程式不依賴 OpenDevelop 也能使用 OpenAvalon。

## 探索更多可能 {#a-path-to-new-possibilities}

XAML 原始碼產生器在建置時將 XAML 轉換為程式碼，並支援具型別的繫結路徑；F# 專案也可以使用產生的 XAML。對於支援的應用程式，NativeAOT 提供提前編譯成原生程式的途徑；瀏覽器主機使用 WebGPU。

OpenAvalon 開發套件目前是預覽版本。API 相容性、繪製、協助工具、列印與部署能力因平台及應用程式而異；請測試專案實際需要的路徑。行動裝置與瀏覽器開發需要對應的平台工作負載和工具。

## 開放地開發 {#built-in-the-open}

OpenAvalon 建立在 Microsoft 開放原始碼的 WPF 和 Windows Forms，以及 LibreWPF、LibreWinForms 和 ProGPU 之上。我們吸收這些專案的新成果，也把自己的修正和改進提交回去。感謝它們的維護者和貢獻者：沒有他們，就沒有 OpenAvalon。

OpenAvalon 自己的程式碼使用 [MIT 授權](https://github.com/lextudio/openavalon/blob/main/LICENSE)（英文）。它包含的專案及其授權列在[第三方聲明](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md)（英文）中。

[取得開發套件](/zh-hant/ui-framework/use-openavalon) · [查看原始碼](https://github.com/lextudio/openavalon) · [探索範例](https://github.com/lextudio/openavalon/tree/main/samples)
