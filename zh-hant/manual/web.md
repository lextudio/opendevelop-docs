---
description: 不用安裝，直接在 Chrome 或 Edge 中使用免費的 OpenDevelop IDE。介紹哪些功能可用、哪些不可用，檔案存放在哪裡，以及如何避免遺失檔案。
---

# 網頁版 OpenDevelop

網頁版就是在網頁中執行的 IDE：[ide.opendevelop.net](https://ide.opendevelop.net/)。什麼都不用安裝，連 .NET 也不用。編輯器、編譯器和你的程式都在你電腦上的瀏覽器中執行。有了想法，隨時可以[新增專案](#make-a-project)來試驗。你還可以用網址直接[開啟 GitHub 儲存庫](#open-a-repository)。

::: warning 這是預覽版
它是開發版，可能比最新發行的版本更新，不如桌面版穩定。請把重要的專案放在[電腦的資料夾](#where-your-files-are)中，或推送到 GitHub。日常工作請[安裝 OpenDevelop](installation.md)。
:::

## 什麼時候用桌面版 {#desktop-version}

網頁版適合隨時新增專案試驗想法、查看儲存庫和撰寫小程式。如果你想做下面這些事，請[安裝桌面版](installation.md)：

- 執行 ASP.NET Core 程式，或執行單元測試
- 用熱重新載入在程式執行時修改程式碼
- 發佈程式
- 在 **Chat** 面板中使用程式設計代理程式，或安裝增益集
- 使用 GitHub 以外的 Git 伺服器

[這張表](../features/mobile-and-web.md#at-a-glance)比較了所有版本，[下面的清單](#what-does-not-work)有詳細說明。

## 完全開放原始碼，沒有隱藏的後台 {#open-source}

- **任何人都可以取得程式碼。** OpenDevelop 以 MIT 授權條款開放原始碼，網頁版也一樣：這裡是[它的原始碼](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)，這裡是[做好的網站](https://github.com/lextudio/opendevelop-web)。你可以閱讀、建置和修改它，也可以[放到自己的伺服器上](web-server.md)。網站儲存庫的提交歷史寫明了每次更新是用 OpenDevelop 的哪個提交建置的。
- **在一個網頁中完成開發。** 建立或複製專案，編輯、設計、建置、執行和偵錯程式，再推送你的修改，都在這裡進行。每種專案能做什麼，請見[下面的表格](#project-types)。
- **一切都在瀏覽器的沙箱中執行。** IDE、編譯器和你的程式都是 WebAssembly，在 Chrome 或 Edge 中執行。不需要在我們這裡註冊帳號。
- **伺服器只做兩件事。** 一是傳送網站的檔案；二是在你透過 Git 使用 GitHub 時轉送 Git 的要求，因為 GitHub 不回應其他網站的網頁。這時，你複製或推送的內容會經過它，但它沒有儲存這些內容的程式碼。Cloudflare 可能記錄什麼，請見[隱私權頁面](../privacy.md#opendevelop-in-the-browser)。[它的程式](https://github.com/lextudio/opendevelop-web/blob/master/server.js)你也可以閱讀。

這些你都可以自己檢查：開啟瀏覽器的開發人員工具，查看**網路**索引標籤。除了網站本身，IDE 只在搜尋或還原套件時連線到 nuget.org 和你新增的套件來源。Git 的要求傳送給網站本身，位址以 `/github/` 開頭。你執行的程式可以自行連線到其他伺服器。請見[隱私權頁面](../privacy.md#opendevelop-in-the-browser)。

## 需要準備什麼 {#what-you-need}

- 電腦上較新的 Chrome 或 Edge，並啟用圖形加速。Firefox、Safari 和手機都不能使用。
- 螢幕至少 1440 × 900；使用設計工具時，1920 × 1080 更合適。這是系統縮放後的尺寸，例如 2880 × 1800 的螢幕縮放到 200% 時，相當於 1440 × 900。如果螢幕較短的一邊小於 500，網頁不會啟動。
- 第一次造訪需要較好的網路：視窗出現之前大約要下載 90 MB；第一次開啟專案時，還要為 .NET SDK、建置過程和 C# 服務再下載大約 130 MB。這兩個數字是依網站的檔案計算的。瀏覽器會保留這些檔案，以後啟動會更快。

螢幕較小時，可以替設計工具騰出空間：把**輸出**和 **Git 變更**等面板設為[自動隱藏](windows.md)，或關閉它們。

如果瀏覽器或螢幕不能執行 OpenDevelop，網頁會在開始大量下載之前說明缺少什麼，並提供桌面版的連結。

## 新增專案，試驗想法 {#make-a-project}

想試點什麼，就新增一個專案：不用登入，不用安裝，也不用選擇電腦上的資料夾。依你的想法選擇範本：

| 想試驗 | 範本 |
|---|---|
| 一段程式碼、一個演算法或一個 NuGet 套件 | **Console App** |
| 用 XAML 撰寫的視窗 | **OpenAvalon WPF Application** |
| 有控制項的表單 | **OpenAvalon Windows Forms App** |
| 供多個程式共用的程式碼 | **Class Library** |

每種範本都有 C#、Visual Basic 和 F# 版本。各自能做什麼，請見[這張表](#project-types)。

下面以主控台程式為例，步驟與[桌面版](first-project.md)不同。

1. 選擇**檔案 > 新增 > 方案**，選取 **Console App**，然後選擇 **Next**。如果清單很短，表示它只顯示你用過的範本，請選擇 **All project types**。
2. 輸入名稱 `HelloWorld`。位置可以保留 `/home/OpenDevelop Projects`，它在瀏覽器中；也可以填 `/folders` 下面你電腦上的資料夾，請見[下文](#open-a-folder-of-your-computer)。
3. 保持**建立方案的目錄**為選取狀態，然後選擇**建立**。直接放在 `/home` 或 `/folders` 中的專案不能建置。
4. 第一次建立專案時，網頁會下載 .NET SDK，並顯示 **Loading the .NET SDK…**。請等到專案出現在**專案**面板中，隨後會開啟它的主要原始程式檔。
5. 按 Ctrl+F5。程式建置後會在**終端機**面板中執行，因為這裡沒有主控台視窗。
6. 按 F5 偵錯。這個偵錯工具是專為瀏覽器製作的，功能[比桌面版少](#what-does-not-work)。

Chrome 和 Edge 會保留一些快速鍵，例如 Ctrl+N、Ctrl+T 和 Ctrl+W。這些命令請用功能表執行。

WPF 和 Windows Forms 專案的建立步驟相同。它們的視窗或表單會在設計工具中開啟（F# 表單除外），[程式在單獨的分頁中執行](#run-a-wpf-program)。

想試用某個套件，請選擇**專案 > 管理套件...**。想保留專案，請[複製到自己的磁碟或推送到 GitHub](#where-your-files-are)。

### 如果你正在學 C# {#learn-csharp}

不用先設定電腦，就能寫出並執行第一個程式。你不需要 Visual Studio、Visual Studio Code、.NET SDK，也不需要帳號：開啟網頁，新增一個 **Console App**，再按 Ctrl+F5。自動完成、錯誤提示和有中斷點的偵錯工具一開始就有。如果電腦不允許你安裝程式，只要有 Chrome 或 Edge，也可以這樣學。

Visual Studio Code 也有網頁版，但它主要用來閱讀和編輯程式碼。它的[文件](https://code.visualstudio.com/docs/setup/vscode-web)說明，網頁版沒有終端機和偵錯工具；要執行程式碼，建議改用桌面版、GitHub Codespaces，或透過通道連線到另一台電腦。OpenDevelop 直接在網頁中建置、執行和偵錯你的程式，背後沒有另一台電腦。

開始之前請注意：第一次造訪的[下載量很大](#what-you-need)；你的程式只存放在這個瀏覽器中，直到你把它們[儲存到別處](#where-your-files-are)。

## 試試範例 {#try-a-sample}

1. 選擇**檔案 > 開啟 > 專案/方案**。視窗一開始就在 `samples` 資料夾中。
2. 開啟 `Menu`，選取 `Menu.csproj`。OpenDevelop 會問你是否信任這個資料夾，請選擇**信任此資料夾**。
3. 按 Ctrl+F5。程式建置後會在**終端機**面板中執行，並詢問你的名字。
4. 要偵錯它，請在 `Program.cs` 中設定中斷點，然後按 F5。請見[偵錯](debugging.md)。

其他範例是 `FSharp`、`VisualBasic` 和 `Mouse`。

## 開啟 GitHub 儲存庫 {#open-a-repository}

### 從 IDE 開啟 {#from-the-ide}

1. 選擇**檔案 > 開啟 GitHub 儲存庫**，或使用起始頁上的按鈕。
2. [登入](#github-sign-in)。之後視窗會列出你的儲存庫。
3. 選取一個儲存庫，或在**儲存庫**中輸入 `擁有者/名稱` 或 github.com 上的位址。你可以選擇其他分支。
4. 選擇**複製**。OpenDevelop 會複製儲存庫和它的子模組，然後開啟它。

### 用位址開啟 {#by-an-address}

在 `https://ide.opendevelop.net/open/` 後面寫上儲存庫的擁有者和名稱：

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. 在 Chrome 或 Edge 中開啟這個位址。IDE 載入時，網頁會請你登入 GitHub。選擇**登入**，然後在開啟的視窗中允許 **OpenDevelop Web** 這個應用程式。請見[登入 GitHub](#github-sign-in)。
2. 儲存庫會連同子模組一起複製，網頁會顯示進度。選擇**取消**可以停止。
3. OpenDevelop 會問你是否信任這個資料夾，然後開啟方案。如果沒有方案，就開啟專案或 README。

複製的儲存庫在瀏覽器中的 `/home/repos/<owner>/<repository>`。再次開啟同一個位址時，OpenDevelop 會直接開啟它，你的修改都在，不會重新下載。要取得新的提交，請用 `git pull`。

### 連結到你自己的儲存庫 {#link-to-your-repository}

把這樣的位址寫進 README，別人不用安裝任何東西就能開啟你的專案。複製下面這一行，填上儲存庫的擁有者和名稱：

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- 訪客需要使用電腦上的 Chrome 或 Edge，並登入 GitHub，公開儲存庫也一樣。請在連結旁邊說明這一點。
- 請先自己開啟這個連結，並在那裡建置專案。[不是所有專案都能用](#project-types)。

## 使用 Git {#git}

[Git 變更和 Git Workbench](git.md) 的用法與桌面版相同：暫存、提交、比較檔案和檢視歷史都可以在那裡完成。你也可以在**終端機**面板中輸入 `git` 指令。網頁中執行的就是 [Git 本身](https://github.com/lextudio/web-git)，版本為 2.98。第一次提交之前，請告訴 Git 你是誰，填寫希望在提交中顯示的姓名和電子郵件：

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

然後在儲存庫的資料夾中：

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

分支、`merge`、`rebase`、`stash`、`tag`、`submodule` 和帶 `--depth` 的複製也能使用。需要啟動其他程式的功能不能使用：hook、SSH、Git LFS、分頁程式和編輯器。因此，提交說明請用 `-m` 填寫。

如果你和別人都有新的提交，`git pull` 會要求你指定合併方式。請用 `git pull --rebase` 或 `git pull --no-rebase`。

要在新專案中使用 Git，請在專案的資料夾中輸入 `git init`。新專案沒有 `.gitignore`，請在第一次 `git add .` 之前建立一個，寫入 `bin/`、`obj/` 和 `.od/` 三行。

- 只支援 github.com 上的儲存庫，透過 HTTPS 連線。GitHub 的 SSH 位址會當作 HTTPS 位址使用。
- [電腦上的資料夾](#open-a-folder-of-your-computer)中不能使用 Git，因為其中的 `.git` 不會進入網頁。在那裡請使用電腦上的 Git。
- 整個儲存庫必須能放進瀏覽器的記憶體，一次推送最多約 100 MB。
- 能開啟的儲存庫不一定能建置。有一個 Uno Platform 專案，還原套件時記憶體不足。

### 登入 GitHub {#github-sign-in}

所有要連線到 GitHub 的操作都需要登入：複製（包括公開的儲存庫）、`git pull` 和 `git push`。需要時網頁會提示你，登入在 GitHub 自己的網頁上進行。你也可以自己登入：選擇功能表列最右邊的**登入**。一個表格會說明登入前後各能做什麼。登入後，那裡會顯示你的圖片和名字，功能表中可以管理存取權和登出。

**OpenDevelop Web** 是一個 GitHub App，網站不儲存帳號和密碼。登入資訊只在網頁的記憶體中，關閉或重新載入網頁後就沒有了，最長保留八小時。

| 要做的事 | 需要什麼 |
|---|---|
| 複製公開的儲存庫 | 登入 |
| 複製私人的儲存庫 | 登入，並為這個儲存庫安裝該應用程式 |
| 推送 | 登入，為這個儲存庫安裝該應用程式，並且你有寫入權限 |

如果沒有為儲存庫安裝該應用程式，請在你名字下面的功能表中選擇**管理儲存庫存取權**。`git` 的錯誤訊息中也會給出位址。你可以在 GitHub 上選擇允許它使用哪些儲存庫。要修改別人的儲存庫，請先在 GitHub 上建立分支（fork），再開啟你自己的那一份。

新增專案、使用電腦上的資料夾、提交，以及編輯、建置、執行和偵錯，都不需要登入。

開發者用一個模擬 GitHub 的程式測試了**登入**和**開啟 GitHub 儲存庫**，還沒有用真正的 GitHub 測試過。

## 能使用哪些專案 {#project-types}

**檔案 > 新增 > 方案**中提供下表中除最後兩種以外的所有專案。新增的主控台程式和類別庫以 .NET 11 為目標；新增的 WPF 程式以 .NET 10 為目標，除非你選擇了別的 **Framework**。兩種都能執行。

| 專案 | 編輯 | 建置 | 設計 | 執行 | 偵錯 |
|---|---|---|---|---|---|
| **Console App**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 可以，在**終端機**面板中 | 可以 |
| **Class Library**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 由使用它的程式執行 | 透過使用它的主控台程式偵錯 |
| **OpenAvalon WPF Application**（C# 或 Visual Basic） | 可以 | 可以 | 可以 | 可以，在[單獨的分頁](#run-a-wpf-program)中 | [可以](#debug-a-wpf-program) |
| **OpenAvalon WPF Application**（F#） | 可以 | 可以 | 沒有試過 | 可以，在[單獨的分頁](#run-a-wpf-program)中 | [可以](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App**（C# 或 Visual Basic） | 可以 | 可以 | [可以](#design-a-form) | 可以，在[單獨的分頁](#run-a-wpf-program)中 | [可以](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App**（F#） | 可以 | 可以 | 不可以，請用程式碼撰寫表單 | 可以，在[單獨的分頁](#run-a-wpf-program)中 | [可以](#debug-a-wpf-program) |
| 測試專案（xUnit、NUnit、MSTest） | 可以 | 可以 | | 不可以 | 不可以 |
| ASP.NET Core 和 Node.js | 以文字形式 | 不可以 | | 不可以 | 不可以 |

後兩種專案可以開啟現有的，但要執行它們，請用[桌面版](installation.md)。

## 設計 Windows Forms 表單 {#design-a-form}

新增的 Windows Forms 專案會在[設計工具](designers.md#windows-forms-programs)中開啟表單，下方是原始碼。從**工具箱**面板把控制項拖到表單上，在**屬性**面板中修改，按兩下按鈕可以撰寫它的 Click 事件處理常式。

- **請先建置一次新專案。**在此之前，表單下方可能有一行提示，說找不到型別 `System.ComponentModel.Container`。建置後它就會消失。
- 你自己專案中的控制項，也要建置之後才會顯示在表單上。

## 執行 WPF 或 Windows Forms 程式 {#run-a-wpf-program}

按 Ctrl+F5，或選擇**偵錯 > 執行（不偵錯）**。程式會在瀏覽器的新分頁中開啟。

- 如果沒有開啟分頁，表示瀏覽器封鎖了它。這時 IDE 的網頁中會出現一個 **Show** 加程式名稱的連結，按一下即可。
- 程式的所有視窗都在這一個分頁中。關閉最後一個視窗或關閉分頁，程式就會結束。
- 程式這樣結束時，它修改過的檔案會回到 IDE。如果從 IDE 中停止程式，這些修改會遺失。
- 背景的分頁會暫停，所以查看 IDE 時，沒有在偵錯的程式會停在原處。
- 視窗由網頁自帶的 OpenAvalon 繪製，而不是專案中指定的版本。
- 對 Windows Forms 程式來說，分頁就是螢幕：每個表單在裡面都有自己的標題列，可以移動、調整大小、最大化和最小化，但不能移到分頁外面。拖放只能在程式內部使用，不能與其他視窗互相拖放。

### 偵錯 WPF 或 Windows Forms 程式 {#debug-a-wpf-program}

按 F5。程式會在單獨的瀏覽器視窗中開啟，方便你把它放在 IDE 旁邊。中斷點、區域變數和逐步執行的用法與主控台程式相同。程式停下時，它的視窗不接受輸入。按 Shift+F5 會結束程式並關閉它的視窗。

**偵錯 > 中斷**只有在程式的視窗中發生了什麼時才會讓這類程式停下，例如你按了一個按鈕。

在 F# 的 WPF 專案中，XAML 的錯誤只出現在建置的輸出中，**錯誤清單**面板只會說建置失敗。

## 開啟電腦上的資料夾 {#open-a-folder-of-your-computer}

1. 選擇**檔案 > 開啟 > 專案/方案**，然後選擇 **Open a folder of this computer...**。也可以把資料夾拖曳到網頁上。
2. 瀏覽器會詢問是否允許網頁檢視和修改這些檔案，請選擇允許。
3. 資料夾會出現在 `/folders` 中，名稱不變。從那裡開啟你的專案。

你儲存的內容會寫入磁碟，其他程式在那裡做的修改也會進入網頁。如果兩邊都改了同一個檔案，OpenDevelop 會詢問保留哪一個。如果你刪除了十個以上的檔案，它會先詢問，再從磁碟上刪除。

- `bin`、`obj`、`.git` 和 `node_modules` 不會同步，所以在這樣的資料夾中[不能使用 Git](#git)。
- 一個資料夾最多可以有 20,000 個檔案，總大小不超過 1 GB。超過 100 MB 的檔案會被略過。
- 下次造訪時，瀏覽器可能會再次請求許可。

## 檔案存放在哪裡 {#where-your-files-are}

| 檔案 | 位置 | 什麼時候會遺失 |
|---|---|---|
| 你開啟的電腦資料夾 | 在你的磁碟上 | 與其他程式的檔案一樣 |
| 其他所有內容：新增的專案、複製的儲存庫、套件、設定 | 在這部電腦的這個瀏覽器中，只屬於這個位址 | 刪除瀏覽器中 `ide.opendevelop.net` 的資料，或關閉無痕視窗時 |

**清除網站資料會刪除你的專案和複製的儲存庫，包括所有還沒有推送的提交。** 我們的伺服器上不儲存任何內容，所以遺失的檔案誰也找不回來，在其他瀏覽器或電腦上也看不到它們。請及時用 `git push` 推送提交，或把專案複製到磁碟。要把專案從瀏覽器移到磁碟，請先開啟電腦上的一個資料夾，再在**終端機**面板中複製專案，例如 `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`。

請只用一個分頁。在第二個分頁中，網頁會提示 OpenDevelop 已在另一個分頁中開啟，那裡的修改不會保留。

## 可以使用的功能 {#what-works}

- 編輯 C# 和 Visual Basic，有自動完成和錯誤提示。F# 只有語法上色。
- 建置、執行和偵錯 C#、Visual Basic 和 F# 主控台程式，可以使用條件中斷點、逐步執行、呼叫堆疊、變數和例外狀況。
- 設計 WPF 視窗，適用於使用 [OpenAvalon](../ui-framework/use-openavalon.md) 的專案；用 C#、Visual Basic 和 F# 撰寫的程式都可以[執行和偵錯](#run-a-wpf-program)。沒有用 F# 專案試過設計工具。
- [設計 Windows Forms 表單](#design-a-form)，支援 C# 和 Visual Basic；用 C#、Visual Basic 和 F# 撰寫的程式都可以[執行和偵錯](#run-a-wpf-program)。專案需要使用 OpenAvalon。
- [複製 GitHub 儲存庫](#open-a-repository)，並在 IDE 和**終端機**面板中[使用 Git](#git)。
- 從 nuget.org 還原 NuGet 套件。其他套件來源只有允許網頁讀取（CORS）時才能使用。
- 用[反編譯器](assemblies.md)查看組件。要取得程式碼，請在組件的**原始程式碼**資料夾上按右鍵，選擇**下載原始碼 (.zip)**。檔案中有全部 C# 檔案，但沒有專案檔和資源，所以不能直接建置。
- 使用**終端機**面板中的一小組指令，包括 `dotnet build` 和 `dotnet run`。輸入 `help` 可以查看其他指令。

## 與桌面版相比缺少什麼 {#what-does-not-work}

- **你的程式：** 不能執行 ASP.NET Core 程式；程式不能啟動其他程式，也不能開啟網路通訊端。沒有 `dotnet publish`，發佈程式請用桌面版。不能執行沒有專案的 C# 檔案。
- **偵錯工具：** 沒有熱重新載入，不能附加至程式，沒有記憶體傾印，不能設定下一個陳述式，監看運算式中不能使用 lambda，也不能進入沒有符號的程式碼，例如 .NET 本身。
- **測試：** 「單元測試」面板不能執行測試。
- **Git：** 伺服器只支援 [GitHub](#git)，沒有 hook、SSH 和 Git LFS。
- **工具：** 沒有 Chat、C# 和 F# Interactive、Android 和 iOS 工具，以及其他語言的語言伺服器。不能安裝增益集。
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
- 已儲存的檔案會保留。沒有儲存的文字也會復原，關閉分頁後再開啟也一樣。無法復原的文字會放在 `/home/unsaved-` 開頭、後面帶有時間的資料夾中。
- 網站有新版本時，網頁會告訴你。選擇 **Load it now** 會保留你的檔案。

## 使用自己的伺服器 {#use-your-own-server}

你可以[把網頁版放到自己的伺服器上](web-server.md)，例如由自己決定何時更換版本。

## 授權條款與隱私權 {#licenses-and-privacy}

請見網頁所含全部內容的[授權條款（英文）](https://ide.opendevelop.net/licenses/)。Git 有自己的授權條款 GPL 2，[它的原始碼](https://github.com/lextudio/web-git)也是公開的。另請見[隱私權頁面](../privacy.md#opendevelop-in-the-browser)。

## 試過什麼 {#what-was-tried}

2026 年 12 月 23 日，我在 macOS 上用 Chrome 試過一個開發版：範例，三種語言的建置、執行和中斷點，電腦上的資料夾，反編譯器，更新套件，重新載入後已儲存的檔案，以及第二個分頁。2026 年 12 月 26 日，我在 macOS 上用另一個程式中內嵌的瀏覽器（以 Chromium 為基礎）試過公開的網站：C# 範例的中斷點和逐步執行，新增主控台專案，**終端機**面板中的指令，以及新增 C# 的 WPF 專案。我在 XAML 中修改了它的視窗，在設計工具中看到了變化，執行了程式，並在按鈕的 Click 事件處理常式中設定中斷點偵錯。重新載入後，檔案都還在。這個瀏覽器不能開啟電腦上的資料夾，也沒有自動開啟程式的分頁，所以這兩項我沒有在公開的網站上試過。

開發者也用 Ardia（另一個以 Chromium 為基礎的瀏覽器）在公開的網站上執行並偵錯過 C# 的 WPF 程式。F# 的 WPF 程式，他們是在網站發佈之前，用做好的網站執行和偵錯的。他們沒有偵錯過 Visual Basic 的 WPF 程式。本頁的其他內容來自網頁版的原始碼及其開發者，他們的自動測試也包括 WPF 設計工具和執行 WPF 程式。沒有試過 Edge、Windows 和 Linux。2026 年 12 月 27 日，我用同一個瀏覽器在公開的網站上試了新版本：用網址開啟公開的儲存庫，`git status`、`git log`、`git pull`（當時還不需要登入），`dotnet build` 和 `dotnet run`，以及新增一個 C# 的 Windows Forms 專案，它可以建置並顯示表單。當天稍晚，登入 GitHub 的功能開通了，我看到網頁要求登入，但沒有登入。

當天晚上，我在公開的網站上試了帶有 Windows Forms 設計工具和 Git 本身的版本：新增 C# 和 Visual Basic 的 Windows Forms 專案各一個，從**工具箱**面板拖入按鈕，並在 Visual Basic 專案中產生按鈕的 Click 事件處理常式。在瀏覽器中新建的儲存庫裡，我在**終端機**面板中試了提交、標籤、`git stash` 和 `git rebase`，在 **Git 變更**中試了提交，還開啟了 **Git Workbench**。`git push`、子模組、表單中的圖片、表單中的專案自有控制項、偵錯 Windows Forms 程式、下載反編譯程式碼和完整的登入過程，我還沒有試過，這些內容根據原始碼和開發者的測試寫成。登入和推送，開發者只用模擬的 GitHub 試過。

螢幕尺寸來自開發者 2026 年 12 月 28 日的測試：在 Ardia 中開啟公開的網站，新增 WPF 專案，並開啟所有面板。Windows Forms 設計工具，以及單獨開啟 C# 檔案的情況，沒有在不同尺寸下測試。
