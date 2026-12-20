# SharpDevelop，2000 至 2019 年

## .NET 預覽版的編輯器 {#an-editor-for-a-preview-of-net}

Mike Krüger 於 2000 年 9 月 11 日開始開發 SharpDevelop（也寫作 #develop），當時正在試用 .NET Framework 1.0 的第一個公開預覽版。那時還沒有大家拿得到的相應 IDE，所以 Mike 寫了一個可以執行編譯器的編輯器。最早的版本就已經有語法醒目提示、程式碼範本、專案總管和可設定的工具功能表（[Christoph Wille，"Happy Anniversary"][anniversary]（英文）、[變更記錄][changes]（英文））。

越來越多人加入，這個專案由位於奧地利 Leoben 的公司 AlphaSierraPapa 一起經營。團隊在《Dissecting a C# Application: Inside SharpDevelop》一書（Christian Holm、Mike Krüger 和 Bernhard Spuida 著，2003 年）中描述了這個程式的建構方式。

2003 年底，Pedro Abelleira 開始把編輯器和自動完成引擎移到 Gtk#，讓它們可以在 Linux 上執行。這就成了後來的 MonoDevelop，之後由 Todd Berman 維護（[Miguel de Icaza，2008 年][monodevelop]（英文））。MonoDevelop 後來成為 Xamarin Studio 和 Visual Studio for Mac 的基礎（[Wikipedia][mdwiki]（英文））。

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

- **AvalonEdit**：WPF 文字編輯器，於 2008 年 11 月加入 SharpDevelop。
- **ILSpy**：.NET 反編譯器，由團隊於 2011 年 2 月開始開發，就在 .NET Reflector 宣布不再免費之後不久（[Jeroen Wiert Pluimers，2011 年][reflector]（英文））。它的反編譯引擎於 2011 年 4 月併入 SharpDevelop。
- **NRefactory**：在 SharpDevelop 和 MonoDevelop 中分析 C# 程式碼。

## 授權 {#the-license}

SharpDevelop 最初採用 GPL。2005 年 12 月 18 日改為 LGPL（[4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)），2014 年 1 月 25 日改為 MIT 授權（[6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)）。OpenDevelop 同樣採用 MIT 授權。

## 開發結束 {#the-end-of-development}

2016 年 4 月的 5.1 版是最後一個版本。2017 年 9 月，Daniel Grunwald [確認][end]（英文）專案已不再開發。支援 C# 7 和 .NET Core 至少需要兩個人年，對業餘專案來說太多了。原始碼於 2019 年 10 月被標記為 `v5.1-archival`，[存放庫][repo]（英文）現在已封存。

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

還有許多人做出貢獻；[存放庫][repo]（英文）有完整記錄。

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
