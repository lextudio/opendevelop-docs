# 疑難排解

找到你遇到的症狀，然後點選連結。每一項描述的是目前版本的 OpenDevelop 中會發生的情況。

## 建置沒有開始，或一開始就失敗 {#the-build-does-not-start-or-it-fails-at-once}

- **方案處於受限模式。** OpenDevelop 不信任的方案可以閱讀和編輯，但不能建置、執行、偵錯或測試。選擇**工具 > 工作區信任**來信任它的資料夾。請見[第一個專案](first-project.md#open-a-project-you-already-have)。
- **專案需要更新的 .NET。** 建置使用**工具 > 選項 > 一般 > .NET SDK** 中選定的 SDK。如果專案的目標是這個 SDK 不支援的 .NET 版本，請選擇其他 SDK，或選擇**新增自訂路徑**指定某個資料夾中的 SDK。請見[安裝 OpenDevelop](installation.md#choose-the-net-sdk) 和[建置](building.md)。
- **專案檔是舊格式。** OpenDevelop 只支援 SDK 樣式的專案。請見[如何辨識和轉換舊專案](projects.md#sdk-style)。

## 建置因 MSB3086 和 al.exe 停止 {#al-exe}

在 Windows 上使用 [Visual Studio 的 MSBuild](installation.md#build-tools) 時，帶有第二種語言資源（如 `Strings.de.resx`）的專案可能停止並回報 `MSB3086: Task could not find al.exe`。`al.exe` 屬於 .NET Framework SDK 工具。在 OpenDevelop 之外用 MSBuild 也一樣。任選一種方法：

- 用 Visual Studio 安裝程式安裝 .NET Framework SDK 工具。
- 在專案檔中加入下面的內容。這樣 .NET SDK 會自己寫出這些檔案，不需要 `al.exe`：

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## 第一次建置要花很久 {#the-first-build-takes-a-long-time}

專案的第一次建置會下載它的 NuGet 套件，可能要幾分鐘。使用 OpenAvalon 的專案也會下載它的套件。之後的建置就很快。請見[建置](building.md#packages)。

## 編輯器標出建置時並不存在的錯誤 {#the-editor-marks-errors-that-the-build-does-not-have}

第一次建置之前，編輯器可能會標出它還找不到的型別和其他名稱。建置會下載套件並產生缺少的程式碼，之後這些標記就會消失。請建置方案。請見[第一個 OpenAvalon 程式](../ui-framework/first-program.md)。

## 設計檢視是空白的，或顯示無法繪製 {#the-design-view-is-empty-or-says-it-cannot-draw}

- **從未建置過的程式沒有東西可以顯示。** 請先建置方案。請見[視覺化設計工具](designers.md)。
- **在 macOS 和 Linux 上，使用微軟 WPF 的程式無法繪製。** 設計檢視會說明這一點。請把專案改用 OpenAvalon。請見[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md)。
- **專案使用的 OpenAvalon 比 IDE 的新。** 這時設計檢視會請你更新 OpenDevelop。程式仍然可以建置和執行。請見[更新](installation.md#updates)。
- **Windows 表單只顯示方框，不顯示控制項。** 在較慢的電腦上，對於使用 OpenAvalon 的專案，啟動 IDE 後開啟的第一個表單可能一直顯示為線框。程式碼不受影響。畫面準備好後，表單會自動繪製出來。

## 在 Linux 上，訊息方塊留在螢幕上 {#message-box-stays}

使用 X11 時，對話方塊上方的訊息方塊在你選擇**確定**之後可能仍然顯示，直到開啟下一個視窗。它已經沒有作用，也不會遺失任何內容。這是 OpenDevelop 6.0.1 的已知限制。

## 在使用 Wayland 的 Linux 上視窗閃爍或持續全黑 {#wayland}

從 6.0.1 起，在 Wayland 上視窗以新的方式顯示，僅在使用 Mesa 驅動程式的 GNOME 上測試過。如果視窗閃爍、持續全黑或停止更新，請照以下方式啟動 OpenDevelop，並[告訴我們](https://github.com/lextudio/OpenDevelop/issues)你的驅動程式和桌面環境：

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

在 Wayland 上，熱重載徽章中的 **即時視覺化樹狀結構** 按鈕不會把 OpenDevelop 帶到前景。請自行切換到它的視窗。

## 在 GNOME 上某個功能表或按鍵行為異常 {#gnome}

- 在桌面上按一下後，開啟的功能表仍保持開啟。按 Esc 鍵關閉它。
- GNOME 本身佔用了 Ctrl+Alt+F10。若要使用**強制執行至游標處**，請在**工具 > 選項 > 一般 > 鍵盤**中另選按鍵。

## 「單元測試」面板沒有顯示測試，或無法執行測試 {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

該面板只透過 Microsoft.Testing.Platform 執行測試。用 .NET 10 的 xUnit、MSTest 或 NUnit 範本建立的專案使用較舊的 VSTest 執行器。請見[使用 Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)。

## 中斷點永遠不會命中 {#a-breakpoint-is-never-hit}

請建置 Debug 組態；如果程式碼在上次建置後有變更，請重新建置。請見[偵錯](debugging.md#if-a-breakpoint-is-not-hit)。

## 檔案中沒有建議，或沒有顏色 {#no-suggestions-or-no-colors-in-a-file}

檔案的語言是依副檔名辨識的，請先檢查這一點。受限模式中的方案只有基本著色。請見[字型、色彩與主題](appearance.md)和 [HTML IntelliSense](html-intellisense.md)。

<a id="known-problems-in-60-rc2"></a>

## 仍然無法解決 {#still-stuck}

請在 [GitHub](https://github.com/lextudio/OpenDevelop/issues) 上開立 issue。說明你使用的版本（從**說明 > 關於**取得）、作業系統，以及你做了什麼。也歡迎在那裡提問和提出想法。
