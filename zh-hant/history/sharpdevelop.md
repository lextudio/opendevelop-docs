# SharpDevelop，2000 至 2019 年

## .NET 預覽版的編輯器 {#an-editor-for-a-preview-of-net}

Mike Krüger 於 2000 年 9 月 11 日開始開發 SharpDevelop（也寫作 #develop），當時正在試用 .NET Framework 1.0 的第一個公開預覽版。那時還沒有大家拿得到的相應 IDE，所以 Mike 寫了一個可以執行編譯器的編輯器。最早的版本就已經有語法醒目提示、程式碼範本、專案總管和可設定的工具功能表（[Christoph Wille，"Happy Anniversary"][anniversary]（英文）、[變更記錄][changes]（英文））。

Mike 後來寫道，這個專案讓他的大學學業延後了好幾年。專案開始大約半年後，Christoph Wille 表示願意贊助，並成為團隊的負責人（[Mike Krüger，2008 年][kruger]（英文））。第一版 C# 語法剖析器由 Andrea Krüger 貢獻（Lex Li，《.NET 传奇》，Lulu.com，ISBN 978-1-387-06142-6，第十六章；簡體中文）。

越來越多人加入，這個專案由位於奧地利 Leoben 的公司 AlphaSierraPapa 一起經營。團隊在《Dissecting a C# Application: Inside SharpDevelop》一書（Christian Holm、Mike Krüger 和 Bernhard Spuida 著，2003 年）中描述了這個程式的建構方式。

Visual Studio .NET 於 2002 年 2 月推出。完整版本價格不低，學術版本也不是人人都買得到，所以免費的 IDE 有它的空間。SharpDevelop 整合了當時的 NAnt、NUnit 和 NCover 等開源工具，在 Visual Studio 推出之後，仍因為方便進行測試驅動開發而受到歡迎（《.NET 传奇》第一部，第十六章）。

2005 年，1.1 到 2.0 的工作大致完成後，Mike 離開了專案。Daniel Grunwald 大約在那時加入開發（[Mike Krüger，2008 年][kruger]（英文）），後來成為技術負責人。

## MonoDevelop：另一條路線 {#monodevelop-a-separate-line}

2003 年底，Pedro Abelleira 開始把編輯器和自動完成引擎移到 Gtk#，讓它們可以在 Linux 上執行。這就成了後來的 MonoDevelop，之後由 Todd Berman 維護（[Miguel de Icaza，2008 年][monodevelop]（英文））。Mike Krüger 於 2007 年 4 月加入 MonoDevelop（[Mike Krüger，2008 年][kruger]（英文））。兩個 IDE 自分支後各自發展。

從 2008 年起，MonoDevelop 也是 Unity 隨附的 IDE。Xamarin 後來推出 Xamarin Studio，把 MonoDevelop 的核心和 Xamarin 自己不開源的增益集組合在一起，支援 Windows 和 OS X，但不支援 Linux（《.NET 传奇》第一部，第十六章）。Microsoft 收購 Xamarin 之後，Xamarin Studio 改名為 Visual Studio for Mac（[Wikipedia][mdwiki]（英文））。在 Unity 2018.1 中，Mac 安裝程式隨附的是 Visual Studio for Mac，不再是 MonoDevelop（[Jb Evain，2018 年][evain]（英文））。Visual Studio for Mac 已於 2024 年 8 月 31 日停止支援（見同一頁面頂端的說明）。

Microsoft 在 GitHub 上的 MonoDevelop 存放庫，開發止於 2020 年 1 月 29 日的 commit（[Lex Li，2020 年][mdend]（英文））。2021 年只有幾個維護性的 commit，之後存放庫已封存。社群專案 [dotdevelop][dotdevelop]（英文）從這最後一個開發 commit 繼續開發，使用者介面以 GTK 為基礎。它 2023 年的路線圖計畫從 GTK 2 移到 GTK 3；截至 2026 年 12 月，這個 issue 仍未關閉（[dotdevelop #109][gtk3]（英文））。

所以現在有兩條各自獨立的路線：dotdevelop 延續 MonoDevelop，[OpenDevelop](opendevelop.md) 延續 SharpDevelop。兩者早期的歷史相連，但多年來已經各自演進。

## 發行版本 {#releases}

git 歷史始於 2005 年 1 月，當時程式碼存放在 Subversion 中。

| 版本 | 日期 | 主要變更 |
|---|---|---|
| 2.0 | 2006 年 7 月 | 程式碼涵蓋範圍、Boo 支援、ASP.NET 範本 |
| 2.1 | 2007 年 3 月 | 以多個架構為目標、FxCop、WiX、資源工具組 |
| 2.2 | 2007 年 6 月 | 更好的範本、SharpDevelop Reports 2.2 |
| 3.0 | 2009 年 2 月 | C# 3.0 自動完成、F# 和 IronPython、重寫的偵錯工具、平行建置 |
| 3.1 | 2009 年 9 月 | 效能分析工具；IronPython 的 Windows Forms 設計工具 |
| 3.2 | 2010 年 5 月 | IronRuby 支援 |
| 4.0 | 2011 年 1 月 | 全新的工作區和文字編輯器，兩者皆以 WPF 實作；.NET 4.0 支援；Git 增益集 |
| 4.1 | 2011 年 9 月 | NuGet、T4 範本、偵錯工具視覺化工具 |
| 4.2 | 2012 年 5 月 | .NET 4.5 支援、ASP.NET MVC 3、程式碼品質分析 |
| 4.3 | 2013 年 3 月 | 可攜式程式庫、Entity Framework 移轉 |
| 4.4 | 2013 年 12 月 | .NET 4.5.1 支援 |
| 5.0 | 2014 年 10 月 | 以 NRefactory 5 為基礎的新 C# 引擎；僅支援 C# |
| 5.1 | 2016 年 4 月 | TypeScript 支援、WPF 設計工具改進 |

[變更記錄][changes]（英文）列出每一個版本。

git 歷史中每年的提交數可以看出專案的活躍程度：

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## 衍生的成果 {#what-came-out-of-it}

SharpDevelop 的幾個部分在它以外被廣泛使用：

- **AvalonEdit**：WPF 文字編輯器，由 SharpDevelop 團隊撰寫（[存放庫][avalonedit]（英文）），於 2008 年 11 月加入 SharpDevelop。
- **ILSpy**：.NET 反編譯器，由團隊於 2011 年 2 月開始開發，就在 .NET Reflector 宣布不再免費之後不久（[Jeroen Wiert Pluimers，2011 年][reflector]（英文））。它的反編譯引擎於 2011 年 4 月併入 SharpDevelop。Visual Studio 2017 15.6 在沒有原始碼時移至定義，會用 ILSpy 顯示反編譯出的原始碼（[版本資訊][vs156]（英文））。2026 年 8 月 12 日推出的 ILSpy 11.0 以 Avalonia 介面取代了 WPF 介面，也能在 Linux 和 macOS 上執行（[版本資訊][ilspy11]（英文））。
- **NRefactory**：在 SharpDevelop 和 MonoDevelop 中分析 C# 程式碼，兩個專案的開發人員都參與了它的開發（《.NET 传奇》第一部，第十六章）。

工作區裡的東西並不全是這個團隊做的。WPF 工作區所用的停駐元件 **AvalonDock** 由 Adolfo Marinucci 建立，SharpDevelop 依照他的授權保留了一份副本（[授權][avalondock-license]（英文））。

## 授權 {#the-license}

SharpDevelop 最初採用 GPL。2005 年 12 月 18 日改為 LGPL（[4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)），2014 年 1 月 25 日改為 MIT 授權（[6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)）。OpenDevelop 同樣採用 MIT 授權。

## 開發結束 {#the-end-of-development}

2016 年 4 月的 5.1 版是最後一個版本。2017 年 9 月，Daniel Grunwald [確認][end]（英文）專案已不再開發。支援 C# 7 和 .NET Core 至少需要兩個人年，對業餘專案來說太多了。原始碼於 2019 年 10 月被標記為 `v5.1-archival`，[存放庫][repo]（英文）於 2020 年 10 月 16 日封存。

MIT 授權允許任何人修改和發布程式碼，卻不會帶來有時間維護它的人。有自己的使用者和維護者的部分，例如 ILSpy 和 AvalonEdit，繼續發展下去；整個 IDE 則停了下來。

## 團隊 {#the-team}

最終版本的 README 列出：

- Mike Krüger，創始人
- Daniel Grunwald，技術負責人
- Matt Ward
- Siegfried Pammer
- David Srbecky，偵錯工具
- Peter Forstmeier，SharpDevelop Reports
- Andreas Weizel
- Christoph Wille，專案管理
- Bernhard Spuida

還有許多人做出貢獻；[存放庫][repo]（英文）有完整記錄。OpenDevelop 在 git 中保留了他們的歷史，授權中也保留了「Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team」這段聲明（[OpenDevelop](https://github.com/lextudio/OpenDevelop)（英文））。

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
