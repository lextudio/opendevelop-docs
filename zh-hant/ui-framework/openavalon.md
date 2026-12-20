# OpenAvalon

[OpenAvalon](https://github.com/lextudio/openavalon)（英文）是 LeXtudio 維護的 LibreWPF、LibreWinForms 和 ProGPU 發行版本。它在 Wiesław Šoltés 打下的基礎上繼續開發：由 ProGPU 驅動微軟 WPF 的上層。這個選擇讓 WPF 的程式設計模型得以跨平台，也是 LibreWPF 和 OpenAvalon 的核心。OpenDevelop 以 OpenAvalon 建置，OpenAvalon 也被視為 OpenDevelop 的一部分。

## OpenAvalon 還是 nuget.org 上的套件？ {#openavalon-or-the-packages-on-nugetorg}

nuget.org 上的套件來自主要專案。它們最後的版本是 2026 年 10 月的 `0.1.0-preview.69`。在那之後，LibreWPF 和 LibreWinForms 一直很安靜：

- [LibreWPF](https://github.com/wieslawsoltes/LibreWPF)（英文）和 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms)（英文）預設分支上的最後變更是 2026 年 10 月中旬；
- 三個上游專案最近的幾個 pull request 仍處於開啟狀態，沒有審查；
- 11 月 27 日提出的[關於發展藍圖的問題](https://github.com/wieslawsoltes/LibreWPF/discussions/316)（英文）沒有回覆。

nuget.org 上何時會有下一個版本，目前不得而知。

OpenAvalon 在這些工作之上，對 XAML 編譯、修剪、NativeAOT、行動裝置主機和協助工具做了重大變更，詳見下文。它也推進日常的桌面使用：

- Linux 上的原生 Wayland 視窗，在 Wayland 工作階段中不需要 X11；
- 在 X11 和 Wayland 上可以撕下並移動的停駐視窗；
- 在 macOS、X11 和 Wayland 上從視窗向外拖放；
- 跨平台的 WPF Fluent 佈景主題，包括桌面、iOS 和 Android 範例；
- 文字方塊中的輸入法組字，包括中文 IME 輸入；
- 把 WPF 的 RTF 文字和 FlowDocument 編輯接到可攜式的呈現與輸入路徑；
- Wayland 上的觸控。

RTF 文字支援仍在演進中：複雜的文件版面配置和平台涵蓋範圍有其限制。我們也把修正回饋給 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF/pull/313)（英文）、[LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms/pull/202)（英文）和 [ProGPU](https://github.com/wieslawsoltes/ProGPU/pull/539)（英文）。一些較早的貢獻已經合併，而上述這些例子仍處於開啟狀態、尚未審查。它們在被接受後才會進入上游專案。

Fluent 方面的工作也促成了對微軟 WPF 的貢獻，包括[觸控捲動](https://github.com/dotnet/wpf/pull/12211)（英文）和 [ComboBox 觸控版面配置](https://github.com/dotnet/wpf/pull/12212)（英文）的 pull request。這些 pull request 仍處於開啟狀態。

所以目前，如果你需要這些修正，OpenAvalon 是較好的選擇。nuget.org 上的套件是較簡單的起點，因為它們不需要 GitHub 權杖；[你的第一個 LibreWPF 程式](first-program.md)使用它們。

OpenAvalon 沒有發佈到 nuget.org。那裡的套件名稱屬於主要專案，我們不想與它們競爭。目前沒有用其他名稱發佈的計畫，所以它留在 GitHub Packages 上。如果我們發現 LibreWPF 和 LibreWinForms 長期不再更新，會考慮把 OpenAvalon 作為自有套件公開發佈。

我們只用 OpenAvalon 測試自己的工作，例如 OpenDevelop，以及我們送給 AvalonDock 等程式庫的變更。我們不用 nuget.org 上的舊套件測試它們。

## 文字如何繪製 {#how-text-is-drawn}

LibreWPF 決定每個字符的位置。使用受控（managed）轉譯器時，應用程式可以要求作業系統在這些位置繪製小型、未旋轉的灰階字符。OpenDevelop 在 macOS（Core Text）和 Linux（FreeType，X11 和 Wayland 皆是）上預設啟用此功能。其他 LibreWPF 應用程式可以用 `ProGPU.Wpf.UseNativeGlyphRasterization` AppContext 開關選擇啟用。Windows 與 WPF 一樣使用 ClearType。

在 Linux 上，轉譯器使用系統程式庫 `libfreetype.so.6`。它依據以實體像素計算的文字大小調整筆畫粗細和邊緣覆蓋率。因此同一字型在 100% 和 200% 顯示比例下看起來可能不同。系統提供者無法處理的字符（包括彩色字符）由 ProGPU 繪製。要在 OpenDevelop 中比較轉譯器，請見[字型、色彩和佈景主題](/zh-hant/manual/appearance#editor-font)。

## 主要專案沒有的功能 {#features-that-are-not-in-the-main-projects}

這些變更把架構延伸到新的部署目標和新的應用程式使用方式。它們是預覽性質的工作，仍可能變更或故障。

| 功能 | 作用 | 狀態 |
|---|---|---|
| XAML 原始碼產生器 | 建置時把 XAML 轉成 C#。如果 XAML 指明了資料型別，錯誤的繫結路徑會變成建置錯誤。 | 需要時可啟用。一般的 XAML 編譯器仍是預設。 |
| 修剪和 NativeAOT | XSG 減少執行時的反射，使應用程式得以修剪並編譯為原生程式。NativeAOT 發佈不需要即時編譯器的原生可執行檔。 | macOS Apple 晶片上的原型在支援的子集內可以運作；Windows 和 Linux 在規劃中。並非每個 WPF 功能或應用程式都已就緒。 |
| F# | 讓 F# 專案使用 XAML 原始碼產生器。 | 預覽。XAML 中的 C# 運算式無法運作。 |
| Android 和 iOS | 在行動裝置上執行同一個由 XSG 編譯的 LibreWPF 檢視，包含版面配置、文字和觸控。 | 範例主機可在 Android 模擬器和 iOS 模擬器上執行；還不是封裝好的行動視窗。 |
| 協助工具 | 把 WPF 自動化對等項接到原生協助工具 API，包括 macOS AppKit 以及行動裝置的 VoiceOver 和 TalkBack API。 | macOS 橋接層做過外部用戶端稽核；行動裝置橋接層有合約檢查。尚未以真實的螢幕助讀程式和裝置驗證，也未涵蓋 Linux。 |

詳情請見 OpenAvalon 存放庫：

- [README](https://github.com/lextudio/openavalon#readme)（英文）：各功能目前能做什麼；
- [範例](https://github.com/lextudio/openavalon/tree/main/samples)（英文）：`XsgMixed`、`XsgNativeAot` 和 `XsgApp`；
- [協助工具、NativeAOT 和列印的界限](https://github.com/lextudio/openavalon/blob/main/LibreWPF/docs/nativeaot-accessibility-printing.md)（英文）：平台涵蓋範圍和佐證；
- [把 WPF 程式移植到 NativeAOT](https://github.com/lextudio/openavalon/blob/main/doc/nativeaot-wpf-app-porting.md)（英文）：來自一個實際程式的筆記。

## 取得套件 {#get-the-packages}

套件在 GitHub Packages 上，不在 nuget.org 上，所以專案需要先設定套件來源和 GitHub 權杖。[使用 OpenAvalon 套件](use-openavalon.md)有操作步驟，也說明如何開啟 XAML 原始碼產生器。

## 回報問題 {#report-a-problem}

請在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose)（英文）開 issue，即使問題與 IDE 毫無關係也一樣。OpenAvalon 存放庫不受理 issue。請註明套件版本、作業系統及其架構，並附上能重現問題的小程式。
