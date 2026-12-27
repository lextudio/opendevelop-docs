# OpenDevelop，2026 年至今

## 重新啟動 {#the-restart}

LeXtudio 於 2026 年 7 月 3 日分支出 SharpDevelop。同一天由 Lex Li 提交的第一個 commit，把最早的幾個專案移到 .NET 11，並開始移除 Windows Forms。這個分支保留了完整的 git 歷史，所以 SharpDevelop 團隊的工作在其中仍然看得到。

版本號碼也延續下來：OpenDevelop 的第一個版本是 5.2，接在 SharpDevelop 5.1 之後。

OpenDevelop 延續的是 SharpDevelop，不是 MonoDevelop。MonoDevelop 這條路線在 dotdevelop 中另外延續；請見 [MonoDevelop：另一條路線](sharpdevelop.md#monodevelop-a-separate-line)。

艱難時期早於 2026 年重新出發。微軟在 2020 年停止更新公開的 MonoDevelop 儲存庫，社群以 dotdevelop 繼續維護；微軟隨後在 2023 年宣布 Visual Studio for Mac 退役，並於 2024 年結束支援（[微軟公告](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)，英文）。這些事件發生在不同時間，卻共同讓依賴這個工具家族的開發者面臨越來越窄的道路。Lex Li 曾參與 dotdevelop，之後將目光重新轉回 SharpDevelop 的程式碼庫。dotdevelop 的 [GTK 現代化][gtk3]沒有完成，Mono 依賴也讓 MSBuild 等元件的升級更加困難。偵錯器是另一道門檻：微軟將 vsdbg 授權限定於指定產品，因此他在 2019 年把三星開源的 netcoredbg 接到 MonoDevelop（[作者記錄](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3)；[授權說明](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)，英文）。

## UnoDevelop 與 Project Roma {#unodevelop-and-project-roma}

LeXtudio 先前有兩個實驗以 [Uno Platform](https://platform.uno)（英文）取代 WPF。它們開始時，還沒有能在 macOS 和 Linux 上使用的開源 WPF：

- [Project Roma][roma]（英文）是以 ILSpy 和 Uno Platform 為基礎的組件瀏覽器和反編譯器，適用於 Windows 和 macOS。它於 2026 年 8 月 13 日封存，並註明已由 OpenDevelop 取代。它的圖示現在是 [OpenDecompile](../tools/opendecompile.md) 的圖示。
- [UnoDevelop][unodevelop]（英文）是把 SharpDevelop 移植到 Uno Platform 的專案，始於 2026 年 7 月。它也使用了 MonoDevelop（T4 和 NuGet 擴充功能）與 XAML Studio 中採用 MIT 授權的程式碼。它於 2026 年 8 月 30 日封存。

Wiesław Šoltés 於 2026 年 7 月 4 日宣布 LibreWPF（[公告][librewpf-announce]（英文））。有了它，SharpDevelop 的 WPF 使用者介面就能保留，因此 OpenDevelop 把 SharpDevelop 移到 LibreWPF 上，兩個專案並行了幾個星期。UnoDevelop 的[同步記錄][unosync]（英文）訂下規則：「Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop」（先把與介面無關的服務和合約移進 OpenDevelop，再連結回 UnoDevelop）。以 Microsoft.Testing.Platform 探索和執行單元測試的服務就是這樣進入 OpenDevelop 的，其他與介面無關的服務也以同樣方式共用。UnoDevelop 結束後，這些成果留在 OpenDevelop 中。

## 走向跨平台 {#becoming-cross-platform}

SharpDevelop 是 Windows 程式，因為 WPF 只能在 Windows 上執行。OpenDevelop 透過 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF)（英文）和 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms)（英文）在 macOS 和 Linux 上執行，它們把 WPF 和 Windows Forms 帶到這些系統上；請見 [UI 框架](../ui-framework/README.md)。

LibreWPF 和 LibreWinForms 是 Wiesław Šoltés 的專案。LibreWPF 保留了 WPF 的受控部分，例如版面配置、控制項、繫結和 XAML，並把只能在 Windows 上執行的轉譯換成以 WebGPU 繪製的 [ProGPU][progpu]（英文）（[LibreWPF README][librewpf-arch]（英文））。最早的版本有許多 IDE 一用就會遇到的問題。2026 年 7 月，Lex Li 回報了 macOS 上子功能表打不開（[#1][lw1]）、圖示沒有顯示（[#12][lw12]）、停駐視窗（[#26][lw26]）和視窗焦點（[#43][lw43]）等問題。LeXtudio 在自己的分支中修正這類問題，並把修正提交給上游；例如 Wiesław Šoltés 於 2026 年 8 月 12 日合併了 ProGPU 的線條縮放修正（[#86][pg86]），於 2026 年 10 月 11 日合併了 LibreWPF 在 macOS 上的中文、日文和韓文字型後援（[#262][lw262]）。2026 年 8 月，Lex Li 在 LeXtudio 建立了 [OpenAvalon][openavalon]（英文），它協調 LibreWPF、LibreWinForms 和 ProGPU 的原始碼，並發布一組版本相符的 OpenAvalon 套件供 OpenDevelop 使用。OpenAvalon 分支中的修改不屬於上游 LibreWPF。

其他部分則換成 .NET 世界現今使用的工具：

- 用 Roslyn 取代 NRefactory 來理解 C# 和 Visual Basic；
- 用 Microsoft.Testing.Platform 取代舊的測試執行器；
- 透過偵錯配接器通訊協定使用 SharpDbg，取代舊的偵錯工具；
- 設計工具在自己的處理序中執行，所以其中一個出錯不會讓 IDE 停止運作。

Microsoft 把 Roslyn 開源之後，MonoDevelop 也從 NRefactory 改用 Roslyn（Lex Li，《.NET 传奇》，Lulu.com，ISBN 978-1-387-06142-6，第十六章；簡體中文）。

[SharpDbg][sharpdbg]（英文）是 Matt Parker 開發的開源 .NET 偵錯工具，完全以 C# 撰寫，支援 Windows、macOS 和 Linux。它始於 2025 年 12 月，原本是為他自己的 IDE SharpIDE 準備的，能以 `DebuggerDisplay` 和 `DebuggerTypeProxy` 顯示變數。OpenDevelop 使用的是加入自己修改的 LeXtudio [分支](https://github.com/lextudio/sharpdbg)（英文）。LeXtudio 的第一個修改用來啟動要偵錯的程式，於 2026 年 1 月 25 日合併進 SharpDbg（[#6][sd6]（英文））；之後的幾項修改由 Matt Parker 自己在 main 分支上實作（[一個例子][sd65]（英文））。

SharpIDE 和原版 SharpDbg 仍是獨立專案。據 Lex Li 觀察，SharpIDE 推進較慢，而 LeXtudio 的 SharpDbg 分支持續為 OpenDevelop 加入行動偵錯與受控／原生混合偵錯等功能。不同維護者有自己的工作重點；[上游儲存庫](https://github.com/MattParkerDev/sharpdbg)和[分支](https://github.com/lextudio/sharpdbg)各自保留開發記錄。

反編譯器使用 ILSpy 的引擎，這是 ILSpy 團隊的成果，而這個團隊最初就是 SharpDevelop 團隊的一部分。

有些部分來自 MonoDevelop，這個專案當初就是從 SharpDevelop 起步的。README 把 MonoDevelop 和 Visual Studio for Mac 列為 OpenDevelop 所依據的專案（[README][readme]（英文）），[第三方聲明][notices]（英文）列出每個套件及其授權。Xamarin 當年也把 Visual Studio 編輯器 API 帶進了 Visual Studio for Mac（《.NET 传奇》第一部，第十六章）；OpenDevelop 使用的這套 API 由 Microsoft 以 MIT 授權發布的原始碼建置，一份[技術說明][editor-gap]（英文）列出了還缺少的部分。停駐視窗使用 Adolfo Marinucci 建立的 [AvalonDock][avalondock]（英文），採用的是另外維護的分支。

## 更廣闊的開放平台 {#a-broader-open-platform}

保留原有的 WPF 工作台只是開始。OpenAvalon 還發布 `OpenAvalon.Sdk` 和版本相符的預覽套件，也加入可選用的 XAML 原始碼產生器。專案範例包括 macOS ARM64 上的 Native AOT 應用程式，並同時記錄 AOT 子集尚未涵蓋的功能（[OpenAvalon README][openavalon]，英文）。

OpenDevelop 重用了 MonoDevelop 的 T4 等元件，也採用微軟的開源專案：Roslyn、Visual Studio 編輯器 API，以及透過 CPS 墊片接入的 [.NET 專案系統](https://github.com/lextudio/cps-shims)。IDE 使用偵錯配接器通訊協定連接偵錯器。選用的 [HTML 語言伺服器](../manual/html-intellisense.md)來自 VS Code 語言伺服器家族，需要另外安裝。這些是各有作者、版本與授權條款的不同專案，並不表示整個 Visual Studio 都已開源。它們和 SharpDevelop 工作台組合起來，為專案提供比移植舊 IDE 更廣闊的基礎（[第三方聲明][notices]；[編輯器 API 技術說明][editor-gap]，英文）。

工作也走出傳統桌面。截至 2026 年 12 月，[Chromium 瀏覽器預覽](../features/mobile-and-web.md)已經推出，在 iPad 和 Android 平板上執行的 IDE 版本仍在開發。這與使用桌面 IDE 為 iOS、Android **開發與偵錯應用程式**是兩回事（[行動開發](../features/mobile.md)）。開發工作也推進了 C# 與 XAML 熱重載，以及[受控與原生程式碼混合偵錯](../manual/debugging.md#native-code)；後者在文件中限於 Windows x64，使用該模式時會關閉熱重載；開發者測試時使用的是由同一份原始碼建置的偵錯器，尚未使用 RC12 隨附的偵錯器。熱重載支援取決於目標和組態，瀏覽器預覽不支援它。平板與瀏覽器各自的發行狀態和測試範圍見連結頁面。

Lex Li 也直接主導 OpenAvalon 的演進，維護 LibreWPF 分支，並協調它與 OpenDevelop 的發布；因此 IDE 和介面基礎可以一起調整。對他而言，這也是對開放性的選擇：開發者應能檢視、修改並維護工具所依賴的各層基礎設施。他認為，這讓 OpenDevelop 生態系比依賴 Avalonia 的商業生態系更自由、靈活。Avalonia 框架本身採 MIT 授權，其生態系中也有商業工具，各產品的授權條款不盡相同。OpenDevelop 的回答，是把開放的 IDE、偵錯器和介面基礎結合起來，同時承擔長期維護的責任。

SharpDbg 與 OpenDevelop 的組合，也在填補 .NET 生態系長期存在的空缺。此前並非沒有開源元件：三星的 [netcoredbg](https://github.com/Samsung/netcoredbg) 提供 .NET 偵錯器，MonoDevelop 和 dotdevelop 等專案也一直嘗試延續 IDE 的路線。但要建置並維護一套現代跨平台 .NET IDE，同時擁有可檢視、修改的偵錯器和介面基礎，仍然十分困難；微軟偵錯器的使用也受限於特定產品的授權（[授權說明](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)，英文）。SharpDbg 和 OpenDevelop 建立在前人的工作之上，共同填補這項空缺：前者提供可獨立演進的偵錯器，後者把它與編輯器、專案系統和設計工具整合進 IDE。

netcoredbg 的推進速度也逐漸成為問題。依 Lex Li 的觀察，它的發展已經放緩；2026 年末查閱預設分支時，netcoredbg 最新列出的 commit 日期是 6 月 19 日，而 SharpDbg 是 12 月 15 日（[netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/)；[SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)）。這些日期只說明當時可見的公開提交，不能解釋進度差異，也不表示任一專案已經結束。LeXtudio 的 SharpDbg 分支則繼續獨立推進，以支援 OpenDevelop。

這種開放性回應的是一項實際需求。團隊依賴一套 IDE 時，需要的不只是能夠執行它：當平台改變或缺陷妨礙工作，開發者還需要有辦法了解問題，讓工具繼續可用。藉由 OpenDevelop 和它的開放基礎，開發者可以在適用授權下檢視程式碼、提出修正或維護自己的修改。工作仍需要人投入與測試，上游維護者也不必接受每一項貢獻；但能夠動手解決問題，本身就是工具價值的一部分。

Visual Studio、Rider 和 C# Dev Kit 各有產品條款；C# Dev Kit 與開放原始碼的 VS Code 及微軟 C# 擴充功能也不是同一個產品（[C# Dev Kit 常見問題](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)，英文）。OpenDevelop 的存在，是因為一套能夠開放維護、以開放偵錯器和介面框架為基礎的 .NET IDE，仍然是桌面、行動裝置與瀏覽器開發中的實際需求。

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

2026 年 12 月 25 日的 6.0.0 RC10 改變了 OpenDevelop 使用 ILSpy 的方式：組件會以唯讀專案的形式在**專案**面板中開啟，也可以在反編譯出的程式碼中設定中斷點（[版本資訊][rc10]（英文））。版本資訊也列出了它的限制。它需要 .NET 11 執行階段，.NET 10 專案還需要在選項中選取 .NET 10 SDK。在 Linux 上「there can be many issues」（可能有許多問題）。從反編譯的 .NET Standard 組件儲存出來的專案，可能要手動修改才能建置。在 RC10 中，**專案**面板把反編譯出的檔案直接列在組件下面；命名空間、型別和成員是 RC11 才加入的（[閱讀沒有原始碼的組件](../manual/assemblies.md)）。README 寫道，OpenDevelop「is not yet a complete replacement for Visual Studio or Rider」（還不能完全取代 Visual Studio 或 Rider）（[README][readme]（英文））。

## 參與者與工具 {#people-and-tools}

OpenDevelop 由 Lex Li 在 LeXtudio 發起，但它執行時所依靠的大多是別人的成果：SharpDevelop 團隊，MonoDevelop 和 Visual Studio for Mac 的開發人員，ILSpy 團隊，開發 LibreWPF、LibreWinForms 和 ProGPU 的 Wiesław Šoltés，開發 SharpDbg 的 Matt Parker，以及 Roslyn 團隊。每個專案都保有自己的授權和維護者。

這項工作使用了 AI 程式設計工具。Anthropic 透過 Claude for Open Source 計畫支持 OpenDevelop 的開發（[README][readme]（英文）），有些 commit 把 Claude 列為共同作者，例如一項讓 AvalonDock 旋轉顯示的自動隱藏索引標籤能回應點按的 ProGPU 修正（[commit][pg-claude]（英文））。這樣的署名表示有工具參與，卻無法說明每一行程式碼是誰寫的。這些工具讓人更快讀懂陌生的程式碼、嘗試修改；方向由人決定，結果也由人審查和測試。

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
