---
description: 不用安裝，直接在 Chrome 或 Edge 中使用免費的 OpenDevelop IDE。介紹哪些功能可用、哪些不可用，檔案存放在哪裡，以及如何避免遺失檔案。
---

# 網頁版 OpenDevelop

網頁版就是在網頁中執行的 IDE：[ide.opendevelop.net](https://ide.opendevelop.net/)。什麼都不用安裝，連 .NET 也不用。伺服器只負責傳送檔案，編輯器、編譯器和你的程式都在你電腦上的瀏覽器中執行。

::: warning 這是預覽版
它是比 OpenDevelop 6.0.0 RC11 更新的開發版，不如桌面版穩定。請把重要的專案放在[電腦的資料夾](#where-your-files-are)中。日常工作請[安裝 OpenDevelop](installation.md)。
:::

## 完全開放原始碼，沒有隱藏的後台 {#open-source}

- **任何人都可以取得程式碼。** OpenDevelop 以 MIT 授權條款開放原始碼，網頁版也一樣：這裡是[它的原始碼](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)，這裡是[做好的網站](https://github.com/lextudio/opendevelop-web)。你可以閱讀、建置和修改它，也可以[放到自己的伺服器上](web-server.md)。網站儲存庫的提交歷史寫明了每次更新是用 OpenDevelop 的哪個提交建置的。
- **在一個網頁中完成開發。** 建立、編輯、設計、建置、執行和偵錯程式，都在這裡進行。每種專案能做什麼，請見[下面的表格](#project-types)。
- **一切都在瀏覽器的沙箱中執行。** IDE、編譯器和你的程式都是 WebAssembly，在 Chrome 或 Edge 中執行。伺服器只傳送檔案，不做別的事：不需要帳號，網頁背後也沒有接收你程式碼的服務。

這些你都可以自己檢查：開啟瀏覽器的開發人員工具，查看**網路**索引標籤。除了網站本身，IDE 只在搜尋或還原套件時連線到 nuget.org 和你新增的套件來源。你執行的程式可以自行連線到其他伺服器。請見[隱私權頁面](../privacy.md#opendevelop-in-the-browser)。

## 需要準備什麼 {#what-you-need}

- 電腦上較新的 Chrome 或 Edge，並啟用圖形加速。Firefox、Safari 和手機都不能使用。
- 第一次造訪需要較好的網路：視窗出現之前大約要下載 90 MB；第一次開啟專案時，還要為 .NET SDK、建置過程和 C# 服務再下載大約 130 MB。這兩個數字是依網站的檔案計算的。瀏覽器會保留這些檔案，以後啟動會更快。

如果瀏覽器缺少什麼，網頁會在開始大量下載之前告訴你。

## 試試範例 {#try-a-sample}

1. 選擇**檔案 > 開啟 > 專案/方案**。視窗一開始就在 `samples` 資料夾中。
2. 開啟 `Menu`，選取 `Menu.csproj`。OpenDevelop 會問你是否信任這個資料夾，請選擇**信任此資料夾**。
3. 按 Ctrl+F5。程式建置後會在**終端機**面板中執行，並詢問你的名字。
4. 要偵錯它，請在 `Program.cs` 中設定中斷點，然後按 F5。請見[偵錯](debugging.md)。

其他範例是 `FSharp`、`VisualBasic` 和 `Mouse`。

## 能使用哪些專案 {#project-types}

**檔案 > 新增 > 方案**中提供前四種專案，還有在這裡不能使用的 **Node Project**。新增的主控台程式和類別庫以 .NET 11 為目標；新增的 WPF 程式以 .NET 10 為目標，除非你選擇了別的 **Framework**。兩種都能執行。

| 專案 | 編輯 | 建置 | 設計 | 執行 | 偵錯 |
|---|---|---|---|---|---|
| **Console App**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 可以，在**終端機**面板中 | 可以 |
| **Class Library**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 由使用它的程式執行 | 透過使用它的主控台程式偵錯 |
| **OpenAvalon WPF Application**（C# 或 Visual Basic） | 可以 | 可以 | 可以 | 可以，在[單獨的分頁](#run-a-wpf-program)中 | [可以](#debug-a-wpf-program) |
| **OpenAvalon WPF Application**（F#） | 可以 | 可以 | 沒有試過 | 可以，在[單獨的分頁](#run-a-wpf-program)中 | [可以](#debug-a-wpf-program) |
| OpenAvalon Windows Forms 專案 | 可以，以文字形式 | 可以 | 不可以 | 不可以 | 不可以 |
| 測試專案（xUnit、NUnit、MSTest） | 可以 | 可以 | | 不可以 | 不可以 |
| ASP.NET Core 和 Node.js | 以文字形式 | 不可以 | | 不可以 | 不可以 |

後三種專案可以開啟現有的，但要執行它們，請用[桌面版](installation.md)。

## 建立第一個專案 {#make-a-project}

這裡的步驟與[桌面版的步驟](first-project.md)不同。

1. 選擇**檔案 > 新增 > 方案**，選取 **Console App**，然後選擇 **Next**。如果清單很短，表示它只顯示你用過的範本，請選擇 **All project types**。
2. 輸入名稱 `HelloWorld`。位置可以保留 `/home/OpenDevelop Projects`，它在瀏覽器中；也可以填 `/folders` 下面你電腦上的資料夾，請見[下一節](#open-a-folder-of-your-computer)。
3. 保持**建立方案的目錄**為選取狀態，然後選擇**建立**。直接放在 `/home` 或 `/folders` 中的專案不能建置。
4. 第一次建立專案時，網頁會下載 .NET SDK，並顯示 **Loading the .NET SDK…**。請等到專案出現在**專案**面板中。
5. 按 Ctrl+F5。程式建置後會在**終端機**面板中執行，因為這裡沒有主控台視窗。
6. 按 F5 偵錯。這個偵錯工具是專為瀏覽器製作的，功能[比桌面版少](#what-does-not-work)。

Chrome 和 Edge 會保留一些快速鍵，例如 Ctrl+N、Ctrl+T 和 Ctrl+W。這些命令請用功能表執行。

## 執行 WPF 程式 {#run-a-wpf-program}

按 Ctrl+F5，或選擇**偵錯 > 執行（不偵錯）**。程式會在瀏覽器的新分頁中開啟。

- 如果沒有開啟分頁，表示瀏覽器封鎖了它。這時 IDE 的網頁中會出現一個 **Show** 加程式名稱的連結，按一下即可。
- 程式的所有視窗都在這一個分頁中。關閉最後一個視窗或關閉分頁，程式就會結束。
- 程式這樣結束時，它修改過的檔案會回到 IDE。如果從 IDE 中停止程式，這些修改會遺失。
- 背景的分頁會暫停，所以查看 IDE 時，沒有在偵錯的程式會停在原處。
- 視窗由網頁自帶的 OpenAvalon 繪製，而不是專案中指定的版本。

### 偵錯 WPF 程式 {#debug-a-wpf-program}

按 F5。程式會在單獨的瀏覽器視窗中開啟，方便你把它放在 IDE 旁邊。中斷點、區域變數和逐步執行的用法與主控台程式相同。程式停下時，它的視窗不接受輸入。按 Shift+F5 會結束程式並關閉它的視窗。

**偵錯 > 中斷**只有在程式的視窗中發生了什麼時才會讓 WPF 程式停下，例如你按了一個按鈕。

在 F# 專案中，XAML 的錯誤只出現在建置的輸出中，**錯誤清單**面板只會說建置失敗。

## 開啟電腦上的資料夾 {#open-a-folder-of-your-computer}

1. 選擇**檔案 > 開啟 > 專案/方案**，然後選擇 **Open a folder of this computer...**。也可以把資料夾拖曳到網頁上。
2. 瀏覽器會詢問是否允許網頁檢視和修改這些檔案，請選擇允許。
3. 資料夾會出現在 `/folders` 中，名稱不變。從那裡開啟你的專案。

你儲存的內容會寫入磁碟，其他程式在那裡做的修改也會進入網頁。如果兩邊都改了同一個檔案，OpenDevelop 會詢問保留哪一個。如果你刪除了十個以上的檔案，它會先詢問，再從磁碟上刪除。

- `bin`、`obj`、`.git` 和 `node_modules` 不會同步。
- 一個資料夾最多可以有 20,000 個檔案，總大小不超過 1 GB。超過 100 MB 的檔案會被略過。
- 下次造訪時，瀏覽器可能會再次請求許可。

## 檔案存放在哪裡 {#where-your-files-are}

| 檔案 | 位置 | 什麼時候會遺失 |
|---|---|---|
| 你開啟的電腦資料夾 | 在你的磁碟上 | 與其他程式的檔案一樣 |
| 其他所有內容：新增的專案、套件、設定 | 在這部電腦的這個瀏覽器中，只屬於這個位址 | 刪除瀏覽器中 `ide.opendevelop.net` 的資料，或關閉無痕視窗時 |

伺服器上不儲存任何內容，所以遺失的檔案誰也找不回來，在其他瀏覽器或電腦上也看不到它們。要把專案從瀏覽器移到磁碟，請先開啟電腦上的一個資料夾，再在**終端機**面板中複製專案，例如 `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`。

請只用一個分頁。在第二個分頁中，網頁會提示 OpenDevelop 已在另一個分頁中開啟，那裡的修改不會保留。

## 可以使用的功能 {#what-works}

- 編輯 C# 和 Visual Basic，有自動完成和錯誤提示。F# 只有語法上色。
- 建置、執行和偵錯 C#、Visual Basic 和 F# 主控台程式，可以使用條件中斷點、逐步執行、呼叫堆疊、變數和例外狀況。
- 設計 WPF 視窗，適用於使用 [OpenAvalon](../ui-framework/use-openavalon.md) 的專案；用 C#、Visual Basic 和 F# 撰寫的程式都可以[執行和偵錯](#run-a-wpf-program)。沒有用 F# 專案試過設計工具。
- 從 nuget.org 還原 NuGet 套件。其他套件來源只有允許網頁讀取（CORS）時才能使用。
- 用[反編譯器](assemblies.md)查看組件。
- 使用**終端機**面板中的一小組指令，包括 `dotnet build` 和 `dotnet run`。輸入 `help` 可以查看其他指令。使用 `dotnet build` 時，請給出專案的完整路徑，例如 `dotnet build /home/Projects/Hello/Hello.csproj`；否則指令會失敗，並顯示 `DllNotFoundException: libc`。

## 與桌面版相比缺少什麼 {#what-does-not-work}

- **你的程式：** 不能執行 Windows Forms 和 ASP.NET Core 程式；程式不能啟動其他程式，也不能開啟網路通訊端。沒有 `dotnet publish`，發佈程式請用桌面版。不能執行沒有專案的 C# 檔案。
- **設計工具：** 沒有 Windows Forms 設計工具，表單會以文字形式開啟。
- **偵錯工具：** 沒有熱重新載入，不能附加至程式，沒有記憶體傾印，不能設定下一個陳述式，監看運算式中不能使用 lambda，也不能進入沒有符號的程式碼，例如 .NET 本身。
- **測試：** 「單元測試」面板不能執行測試。
- **工具：** 沒有 Git、Chat、C# 和 F# Interactive、Android 和 iOS 工具，以及其他語言的語言伺服器。不能安裝增益集。
- **SDK：** 網頁自帶一個 .NET 11 SDK，不能選擇其他 SDK。

## 判斷作業系統的專案檔 {#msbuild}

專案檔中可以有針對作業系統的條件，也可以有啟動其他程式的步驟。在網頁版中，MSBuild 看到的是：

| 運算式 | 值 |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`，換成 `'Linux'` 或 `'OSX'` 也一樣 | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

目錄分隔符號是 `/`。在這裡請不要依賴 `$(NETCoreSdkRuntimeIdentifier)`：它的值與瀏覽器無關，而且可能會變。

因此，`'$(OS)' != 'Windows_NT'` 這樣的條件會成立，但網頁中沒有 shell，也沒有系統指令。`Exec` 工作，或者其他要啟動 Git、npm 等程式的工作，會失敗並回報錯誤 MSB6003，指出無法執行 `sh`。如果設定了 `ContinueOnError="true"`，它只是一則警告，建置會繼續。

如果只想在網頁版中略過這樣的步驟，可以判斷是否在瀏覽器中：

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

在桌面版中，這個步驟照常執行。上面的值、這個條件和這個錯誤，我於 2026 年 12 月 26 日在公開的網站上用 .NET SDK 11.0.101 核實過；這個條件我也在 macOS 上試過，步驟會執行。

## 只執行你信任的程式碼 {#only-run-code-that-you-trust}

程式只能取得目前開啟的方案的檔案。但它和 IDE 使用同一個位址，其中如果有直接使用瀏覽器功能的程式碼，就能讀取和修改瀏覽器為這個位址保存的所有內容，包括你在那裡的其他專案和設定。所以執行別人的專案之前，請先看看它的程式碼，和在桌面版中一樣。請見[OpenDevelop 為什麼詢問你是否信任資料夾](workspace-trust.md)。

## 如果它停止執行 {#if-it-stops}

- 如果 OpenDevelop 因錯誤而停止，網頁會自動重新啟動。如果三分鐘內發生兩次，它會提供 **Start again** 和 **Start with nothing open** 兩個按鈕。
- 等待輸入的主控台程式可能自行結束，代碼為 134。我啟動四次，遇到了兩次。再啟動一次即可。
- 已儲存的檔案會保留。沒有儲存的文字也會復原，關閉分頁後再開啟也一樣。無法復原的文字會放在 `/home/unsaved-` 開頭、後面帶有時間的資料夾中。
- 網站有新版本時，網頁會告訴你。選擇 **Load it now** 會保留你的檔案。

## 使用自己的伺服器 {#use-your-own-server}

你可以[把網頁版放到自己的伺服器上](web-server.md)，例如由自己決定何時更換版本。

## 授權條款與隱私權 {#licenses-and-privacy}

請見網頁所含全部內容的[授權條款（英文）](https://ide.opendevelop.net/licenses/)，以及[隱私權頁面](../privacy.md#opendevelop-in-the-browser)。

## 試過什麼 {#what-was-tried}

2026 年 12 月 23 日，我在 macOS 上用 Chrome 試過一個開發版：範例，三種語言的建置、執行和中斷點，電腦上的資料夾，反編譯器，更新套件，重新載入後已儲存的檔案，以及第二個分頁。2026 年 12 月 26 日，我在 macOS 上用另一個程式中內嵌的瀏覽器（以 Chromium 為基礎）試過公開的網站：C# 範例的中斷點和逐步執行，新增主控台專案，**終端機**面板中的指令，以及新增 C# 的 WPF 專案。我在 XAML 中修改了它的視窗，在設計工具中看到了變化，執行了程式，並在按鈕的 Click 事件處理常式中設定中斷點偵錯。重新載入後，檔案都還在。這個瀏覽器不能開啟電腦上的資料夾，也沒有自動開啟程式的分頁，所以這兩項我沒有在公開的網站上試過。

開發者也用 Ardia（另一個以 Chromium 為基礎的瀏覽器）在公開的網站上執行並偵錯過 C# 的 WPF 程式。F# 的 WPF 程式，他們是在網站發佈之前，用做好的網站執行和偵錯的。他們沒有偵錯過 Visual Basic 的 WPF 程式。本頁的其他內容來自網頁版的原始碼及其開發者，他們的自動測試也包括 WPF 設計工具和執行 WPF 程式。沒有試過 Edge、Windows 和 Linux。
