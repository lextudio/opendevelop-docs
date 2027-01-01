---
description: 在 Windows 上用 OpenDevelop 開啟和建置 C++ 與 C++/CLI 專案：需要安裝什麼，怎樣檢查，以及各則錯誤訊息的意思。
---

# C++ 專案

在 Windows 上，**C++ Binding** 增益集可以開啟和建置 C++ 專案（`.vcxproj`）。本頁說明需要安裝什麼、OpenDevelop 怎樣找到它，以及專案無法載入或建置時怎樣自己找出原因。

需要 OpenDevelop 6.0.0 或更新的版本，以及這個[增益集](extra-addins.md)。在 macOS 和 Linux 上不能開啟 C++ 專案。

## 需要什麼 {#what-you-need}

| 方案中有 | 用 Visual Studio 安裝程式安裝 |
|---|---|
| 只有 C#、Visual Basic 或 F# 專案 | 什麼都不用裝，有 .NET SDK 就夠了 |
| C++ 專案 | **使用 C++ 的桌面開發**工作負載 |
| C++/CLI 專案（用 `/clr` 建置） | 同一個工作負載，以及與 C++ 建置工具版本對應的個別元件 **C++/CLI 支援** |

Visual Studio 和較小的 **Visual Studio 建置工具**都包含這些內容。OpenDevelop 本身不附帶它們。兩者都可以從微軟的[下載頁面](https://visualstudio.microsoft.com/downloads/)取得，各有自己的[授權條款](https://visualstudio.microsoft.com/license-terms/)。只安裝建置工具就夠了，使用 C++/CLI 程式庫的 .NET 11 C# 專案也一樣。以後要新增內容，請參閱[修改 Visual Studio](https://learn.microsoft.com/zh-tw/visualstudio/install/modify-visual-studio)。

然後選擇**檔案 > 新增 > 方案**，搜尋 `C++`。範本有 **C++ Console Program**（主控台程式）、**C++ Static Library**（靜態程式庫）和 **C++/CLI Class Library**（類別庫）。新專案會直接開啟原始程式檔 `main.cpp` 或 `MyClass.cpp`。

C 和 C++ 檔案的上色由增益集提供。如果還想要程式碼完成和輸入時的問題提示，請再安裝個別元件**適用於 Windows 的 C++ Clang 工具**，或者安裝 LLVM，增益集會使用其中的語言伺服器 `clangd`。安裝後請重新啟動 OpenDevelop。沒有 `clangd` 時沒有程式碼完成，錯誤要到建置之後才顯示，OpenDevelop 也不會提示原因。

## 運作方式 {#how-it-works}

`.vcxproj` 檔案會匯入一些規則檔，只有 C++ 建置工具才帶有它們。沒有這些檔案，OpenDevelop 連專案都讀不了。所以即使還沒有開始建置，專案也打不開。

| 專案 | 由什麼建置 |
|---|---|
| C++ 專案 | C++ 建置工具的 `MSBuild.exe` |
| 直接或間接參考了 C++ 專案的 .NET 專案 | 同一個 `MSBuild.exe`，因為建置時也要讀取那個 C++ 專案 |
| 其他所有 .NET 專案，包括同一方案中的 | 在**工具 > 選項 > .NET SDK** 中選擇的 .NET SDK；如果[選擇了 Visual Studio 的 MSBuild](installation.md#build-tools)，則用它 |

所以，參考了 C++ 專案的 C# 專案，不一定用選項中的 .NET SDK 建置。
基於同樣的原因，對它使用 `dotnet build` 會失敗。

OpenDevelop 透過 Visual Studio 安裝程式附帶的 `vswhere` 尋找電腦上的安裝。預設使用內容齊全的最新一個，正式版優先於預覽版。也可以在**工具 > 選項 > .NET SDK** 中指定其中一個或某個資料夾，請見 [Windows 上的建置工具](installation.md#build-tools)。使用 OpenDevelop 6.0.1 或更新版本時，此增益集會依照這項選擇。

## 找出原因 {#find-the-fault}

請依序檢查。下面的命令用於 PowerShell。

### 1. 有沒有安裝？ {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

這會列出所有安裝的資料夾。如果清單是空的，或者沒有 `vswhere.exe`，表示沒有用 Visual Studio 安裝程式安裝過。從別的電腦複製來的資料夾不會被找到。

### 2. 有沒有 C++ 建置工具？ {#check-the-tools}

把清單中的一個資料夾寫到第一行：

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

至少要有一個安裝的三行結果都是 `True`。如果沒有，請在 Visual Studio 安裝程式中新增**使用 C++ 的桌面開發**工作負載。

### 3. 有沒有 C++/CLI？ {#check-cpp-cli}

只有用 `/clr` 建置的專案需要檢查：

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

對於其他平台，請把 `x64` 換成 `x86` 或 `arm64`。路徑中有 C++ 建置工具的版本。如果裝了多個版本，建置專案所用的那個版本必須有這個檔案。

### 4. 在 OpenDevelop 之外能不能建置？ {#build-outside}

用同一個程式建置同一個專案：

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

第二行用於參考了 C++ 專案的 C# 專案。

- **在這裡也失敗：** 問題在專案或已安裝的工具中。錯誤訊息與其他工具中的相同，可以直接搜尋。
- **在這裡成功，在 OpenDevelop 中失敗：** 請[回報問題](https://github.com/lextudio/OpenDevelop/issues)，並附上**輸出**面板中的文字。

### 5. 安裝之後 {#after-an-installation}

關閉方案，再重新開啟。如果之前沒有找到這些工具，OpenDevelop 會重新尋找，不需要重新啟動。如果之前已經找到一個安裝，它會繼續使用那一個；後來又安裝了更新的 Visual Studio 時，請重新啟動 OpenDevelop，或[在選項中選取它](installation.md#build-tools)。

## 錯誤訊息 {#messages}

### 「C++ 專案需要 C++ 建置工具，但找不到」 {#build-tools-not-found}

專案沒有載入。OpenDevelop 沒有找到同時帶有 C++ 編譯器、規則檔和 `MSBuild.exe` 的安裝。

1. 用 Visual Studio 安裝程式安裝**使用 C++ 的桌面開發**工作負載。
2. 重新開啟方案。
3. 如果還有這則訊息，請做[第一項](#check-the-installation)和[第二項檢查](#check-the-tools)。

### 「專案使用 C++/CLI，但找不到對它的支援」 {#cli-support-not-found}

C++ 建置工具已經安裝，但缺少目前建置平台所需的 `/clr` 部分。

1. 在 Visual Studio 安裝程式中選擇**修改**，再選擇**個別元件**。
2. 搜尋 `C++/CLI`，選擇與 C++ 建置工具版本對應的支援。
3. 再次建置。如果還有這則訊息，請做[第三項檢查](#check-cpp-cli)，並留意路徑中的版本。

### MSB4278 {#msb4278}

這則訊息表示，某個要匯入的檔案不存在，它看起來屬於 Visual Studio 的元件。這是 .NET SDK 試圖讀取 C++ 專案造成的。對 C++ 專案，或對參考了 C++ 專案的專案使用 `dotnet build` 時，就會出現。請像[第四項檢查](#build-outside)那樣使用 `MSBuild.exe`。

如果它出現在 OpenDevelop 中，請確認版本是 6.0.0 或更新的版本。

### NETSDK1145 {#netsdk1145}

這則訊息表示缺少 .NET SDK 的某個套件。在有 C++ 專案時，原因通常是平台：沒有指定平台時，C++ 專案會被當作 Win32 專案，而 .NET SDK 沒有對應的套件。請指定平台，例如 `-p:Platform=x64`。

OpenDevelop 會自己指定平台。如果在 OpenDevelop 中看到這則訊息，或者指定平台後仍然出現，請檢查另一個原因：微軟說明，在 C++/CLI 專案中，它常常是因為 .NET SDK 比 Visual Studio 內附的更新。解決辦法請見微軟的 [NETSDK1145 說明](https://learn.microsoft.com/zh-tw/dotnet/core/tools/sdk-errors/netsdk1145)。

## 不支援的功能 {#limits}

- C++ 專案只能在 Windows 上使用。
- 不能用 F5 偵錯單獨的 C++ 程式，請用 Ctrl+F5 執行它。能偵錯的是 [C# 程式呼叫的 C++ 程式庫](debugging.md#native-code)。
- 新增 C++ 方案時，可能會開啟一個索引標籤，說它是用舊版本建立的。沒有什麼需要升級，關閉這個索引標籤即可。
- C++/CLI 只用於程式庫。.NET 不支援 C++/CLI 程式。
- 第一次建置 C++/CLI 程式庫之後，C# 編輯器才能補全其中的型別。

開發者在 Windows 上試過一個參考 C++/CLI 專案的 .NET 11 C# 專案，使用建置工具 2026 18.11 和 .NET SDK 11.0.100，沒有安裝 Visual Studio。專案可以建置和執行，用 F5 啟動後也能在 C# 程式碼的中斷點停下，C# 編輯器也能補全程式庫中的型別。沒有試過更早的版本。開發者還用偵錯和發行組態建置過主控台程式和靜態程式庫，執行過這個程式，也試過在**錯誤清單**中按兩下編譯錯誤。用 `v6.0.0-rc12` 版本的增益集，他們在沒有 `clangd` 的電腦上建置過主控台程式，上色和**錯誤清單**都正常。本頁其他內容（包括 `clangd` 本身）來自增益集的原始碼，我自己沒有試過。
