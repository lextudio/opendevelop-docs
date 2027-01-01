---
description: 在 Windows、macOS 和 Ubuntu 上下載並安裝免費開源的 OpenDevelop，以及執行時需要的 .NET 版本。
---

# 安裝 OpenDevelop

不想安裝？可以先在 Chrome 或 Edge 中試用[網頁版](web.md)。它是預覽版，不如安裝的版本穩定。

## 需要準備什麼 {#what-you-need}

- 一台執行 Windows、macOS 或 Ubuntu 的電腦，請見[支援的系統](#supported-systems)。[Android 平板版](../features/mobile-and-web.md#on-an-android-tablet)和 [iPad 版](../features/mobile-and-web.md#on-the-ipad)即將推出。
- [.NET 11 執行階段](https://dotnet.microsoft.com/download/dotnet/11.0)，用來執行 OpenDevelop。
- .NET SDK，用來建置您的專案。SDK 的安裝程式已包含對應的執行階段，所以安裝 .NET 11 SDK 就夠了。如果也安裝了 .NET 10 執行階段，新專案預設以 .NET 10 為目標，否則以已安裝的最新版本為目標。
- 如果要開啟現有的專案，它們必須是 [SDK 樣式](projects.md#sdk-style)。不支援舊的專案檔。

## 支援的系統 {#supported-systems}

| 系統 | 處理器 | 支援方式 |
|---|---|---|
| Windows | x64、ARM64 | 官方支援 |
| macOS | Apple 晶片 | 官方支援 |
| Ubuntu 26.04 或更新版本 | x64、ARM64 | 官方支援 |
| 其他 Linux 發行版 | x64、ARM64 | 盡力而為 |

**官方支援**：我們為這個系統建置並測試 OpenDevelop，也會處理在它上面發生的問題。

**盡力而為**：OpenDevelop 也許能執行，但我們不做測試。發行版需要 glibc 2.43 或更新版本。你可以回報問題，但我們不承諾修正。如果同樣的問題在 Ubuntu 上也會發生，請在回報中寫明。

這本手冊中關於 IDE 在 Linux 上的說明，以 Ubuntu 為準。

## 下載並啟動 {#download-and-start}

從[發行頁面](https://github.com/lextudio/OpenDevelop/releases)下載適合您系統的檔案，並閱讀版本資訊中的已知問題。

**Windows：** 解壓縮 `OpenDevelop-win.7z`，執行 `OpenDevelop.exe`；ARM64 電腦請執行 `OpenDevelopARM64.exe`。Windows 11 可以直接開啟 `.7z` 檔案，較舊的版本需要 7-Zip。

還會提供適用於 Windows 11 的安裝程式 `OpenDevelop-setup.exe`。它會下載 OpenDevelop，詢問安裝位置並完成安裝。它安裝最新發行的版本。安裝在自己的使用者資料夾中不需要系統管理員權限。安裝程式不會安裝 .NET，缺少執行階段時會提醒您。如果 IDE 無法啟動，請見[在 Windows 上啟動 OpenDevelop（英文）](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md)。

**macOS：** 開啟 `OpenDevelop-macos.dmg`，把 OpenDevelop 複製到「應用程式」檔案夾。第一次啟動時，macOS 會詢問是否開啟從網際網路下載的程式：選擇**打開**。從 6.0.0 起，OpenDevelop 帶有簽章，並通過了 Apple 的檢查。

如果 macOS 拒絕開啟更早的版本，請移除隔離標記後再啟動：

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu 和其他 Linux 發行版：** 解壓縮 `OpenDevelop-linux-x64.tar.xz` 或 `OpenDevelop-linux-arm64.tar.xz`，執行其中的 `OpenDevelop`。如果無法啟動，請見[所需的程式庫（英文）](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md)。

從 6.0.1 起，`OpenDevelop` 啟動指令碼也能找到不在 `PATH` 上的 .NET SDK，例如位於 `~/.dotnet` 中的 SDK。如果找不到 .NET 11 執行階段，它會說明需要安裝什麼。

開啟和儲存檔案、資料夾的對話方塊由 `zenity` 或 `kdialog` 提供。兩個都沒有安裝時，對話方塊不會出現。在 Ubuntu 上可以執行 `sudo apt install zenity` 安裝。

## 選擇 .NET SDK {#choose-the-net-sdk}

OpenDevelop 使用**工具 > 選項 > 一般 > .NET SDK** 中選定的 SDK 來建置、偵錯和測試專案，預設是系統中安裝的 SDK。

該頁列出 OpenDevelop 找到的 SDK，最高到 .NET SDK 11。要使用其他 SDK，例如更新的版本或自行解壓縮的版本，請選擇**新增自訂路徑...**。

### Windows 上的建置工具 {#build-tools}

在 Windows 上，同一頁還有**建置工具**這一組，用來決定由哪個程式建置 .NET 專案：

- **使用 .NET CLI 建置 .NET 專案**，這是預設值。
- **使用 Visual Studio 的 MSBuild 建置 .NET 專案**。之後還原、建置、重建、清除和發佈都用該程式執行，SDK 仍是上面所選的那個。發佈在這個選項下還沒有試過。

下面選擇要使用的 Visual Studio 或 Build Tools：**自動**（取最新的一個）、清單中的某一個，或你指定的資料夾。[C++ 專案](cpp-projects.md)以及參考了 C++ 專案的專案一律需要它，與上面的選擇無關。如果你選取的那個已經不存在，會顯示訊息，OpenDevelop 不會改用別的。變更立即生效，不需要重新啟動。

使用 MSBuild 時請注意：

- F# 專案需要 F# 編譯器，用 Visual Studio 安裝程式新增。沒有它時請用 .NET CLI。
- 如果該 Visual Studio 對所選 SDK 來說太舊，OpenDevelop 會在同一資料夾中取它能用、又能滿足你專案的最新的較舊 SDK。如果沒有，或者 `global.json` 固定了 SDK，會顯示相應的訊息。這種情況還沒有試過。
- 使用 OpenAvalon 的專案需要 OpenDevelop 6.0.1 附帶的 OpenAvalon 版本或更新版本。更早的版本無法用 MSBuild 建置。
- 帶有第二種語言資源的專案可能以 `MSB3086` 停止。請見[疑難排解](troubleshooting.md#al-exe)。

## 更新 {#updates}

用**說明 > 檢查更新**查看有沒有新版本。更新時，下載新版本並取代舊版本即可。設定存放在您的使用者資料夾中，不會遺失。

::: tip 如果你使用 6.0.0 的候選版本
RC9 及之後的版本會在**檢查更新**中提示最新版本。RC8 及更早的版本會說已經是最新版本，請自行到[發行頁面](https://github.com/lextudio/OpenDevelop/releases)下載最新版本。
:::

如果是在 Windows 上用 `OpenDevelop-setup.exe` 安裝的，再執行一次就能更新。要解除安裝，請開啟 Windows 的**設定 > 應用程式**。

## 介面語言 {#language-of-the-ide}

在 **Tools > Options > General > UI Language** 中選擇功能表和視窗的語言。介面已經是中文時，這一頁叫做**工具 > 選項 > 一般 > 使用者介面語言(UI)**。除英文外共有 21 種語言，包括繁體中文和簡體中文。

從 OpenDevelop 6.0.2 起，你也可以使用功能表列右端的語言按鈕，它位於 **登入** 或你的 GitHub 帳戶左側。它以各語言自己的名稱列出語言，目前的語言帶有勾選記號，選擇後立即生效。此按鈕供滑鼠使用；使用鍵盤時，請用選項頁面。

所有語言的翻譯都是完整的；較舊的版本有部分文字顯示為英文。許多翻譯由 AI 產生，還沒有經過母語人士校對。發現翻譯有誤或不通順，請到[繁體中文翻譯意見回饋](https://github.com/lextudio/OpenDevelop/issues/58)留言，可以直接用中文撰寫。

下一步：[第一個專案](first-project.md)。
