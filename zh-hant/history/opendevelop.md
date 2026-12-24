# OpenDevelop，2026 年至今

## 重新啟動 {#the-restart}

LeXtudio 於 2026 年 7 月 3 日分支出 SharpDevelop。同一天由 Lex Li 提交的第一個 commit，把最早的幾個專案移到 .NET 11，並開始移除 Windows Forms。這個分支保留了完整的 git 歷史，所以 SharpDevelop 團隊的工作在其中仍然看得到。

版本號碼也延續下來：OpenDevelop 的第一個版本是 5.2，接在 SharpDevelop 5.1 之後。

## 走向跨平台 {#becoming-cross-platform}

SharpDevelop 是 Windows 程式，因為 WPF 只能在 Windows 上執行。OpenDevelop 透過 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF)（英文）和 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms)（英文）在 macOS 和 Linux 上執行，它們把 WPF 和 Windows Forms 帶到這些系統上；請見 [UI 框架](../ui-framework/README.md)。

其他部分則換成 .NET 世界現今使用的工具：

- 用 Roslyn 取代 NRefactory 來理解 C# 和 Visual Basic；
- 用 Microsoft.Testing.Platform 取代舊的測試執行器；
- 透過偵錯配接器通訊協定使用 SharpDbg，取代舊的偵錯工具；
- 設計工具在自己的處理序中執行，所以其中一個出錯不會讓 IDE 停止運作。

有些部分來自 MonoDevelop，這個專案當初就是從 SharpDevelop 起步的。

## 發行版本 {#releases}

| 版本 | 日期 | 主要變更 |
|---|---|---|
| 5.2 | 2026 年 8 月 13 日 | macOS 和 Linux、Roslyn、新的測試平台、ILSpy 整合 |
| 5.3 | 2026 年 8 月 21 日 | HTML、CSS、JavaScript 和 TypeScript；設計工具在獨立處理序中執行；Visual Studio 編輯器 API |
| 5.4 | 2026 年 8 月 28 日 | 增益集 SDK；MewUI 和 GTK 4 的設計工具 |
| 5.5 | 2026 年 9 月 2 日 | 實驗性的 Windows 版本 |
| 5.6 | 2026 年 10 月 17 日 | 設計工具改進、更好的 WPF XAML 剖析器 |
| 5.7 | 2026 年 10 月 30 日 | 整合終端機；x64 和 ARM64 的 Linux 套件 |
| 5.8 | 2026 年 11 月 12 日 | 啟動設定檔、Android 和 iOS 應用程式偵錯、Device Manager、新的 NuGet 視窗 |
| 5.9 | 2026 年 11 月 15 日 | 在 .NET 11 上執行；後續更新加入 Razor、`.editorconfig` 和 OpenMono 字型 |
| 6.0 | 2026 年 12 月（候選版本） | 新的[擴充功能 API](../extensibility/README.md)；從 SharpDevelop 沿襲下來的增益集 API 已淘汰 |

[發行頁面](https://github.com/lextudio/OpenDevelop/releases)（英文）有每個版本的版本資訊。
