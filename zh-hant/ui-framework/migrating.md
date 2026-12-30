# 移轉 WPF 或 Windows Forms 程式

對許多程式來說，移轉到 [OpenAvalon](openavalon.md) 只需要改專案檔中的一行。本頁用兩個小範例在 OpenDevelop 中示範。圖片是在 macOS 上擷取的。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[讓 WPF 或 Windows Forms 程式在各個系統上執行](../manual/walkthroughs/move-to-openavalon.md)。
<!-- /walkthroughs -->

## 開始之前 {#before-you-start}

- 使用 OpenDevelop 6.0.0 或更新版本。
- 先提交你的工作，以便可以退回。
- 專案檔必須是 SDK 樣式：第一行指定一個 `Sdk`。舊專案請先在 Windows 上[轉換](../manual/projects.md#sdk-style)。
- 專案必須以 .NET 10 或 .NET 11 為目標。如果目標是 .NET Framework 或更舊的 .NET，請先在 Windows 上升級，並確認它仍能運作。
- 查看[需要額外處理的部分](#what-needs-more-work)。

## WPF {#wpf}

範例是 [TipCalculator](../../ui-framework/samples/TipCalculator)，一個有文字方塊、滑桿和資料繫結的視窗。

### 1. 開啟專案 {#1-open-the-project}

選擇**檔案 > 開啟 > 專案/方案**，選取 `TipCalculator.csproj`。在 macOS 和 Linux 上，`MainWindow.xaml` 的設計檢視會表示無法顯示使用微軟 WPF 的專案：

![設計檢視表示專案使用只能在 Windows 上執行的微軟 WPF](images/wpf-before.png)

在那裡**建置 > 建置方案**也會失敗。**錯誤清單**面板表示，以 Windows 為目標的專案無法在此作業系統上建置。在 Windows 上兩者都能運作。

### 2. 變更 SDK {#2-change-the-sdk}

在**專案**面板中以滑鼠右鍵按一下專案，選擇**編輯專案檔**。只改第一行，其他都不動：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

儲存檔案。OpenDevelop 會重新載入專案。

![第一行已更新的專案檔，下方是上次建置的錯誤](images/wpf-project-file.png)

目標架構保持 `net10.0-windows`，`UseWPF` 也保留。程式仍可在所有系統上執行。

### 3. 建置並查看視窗 {#3-build-and-look-at-the-window}

選擇**建置 > 建置方案**。第一次建置會下載 OpenAvalon。之後 `MainWindow.xaml` 的設計檢視會顯示視窗，下方的那一行寫著 OpenAvalon：

![設計檢視顯示小費計算機的視窗](images/wpf-after.png)

### 4. 執行 {#4-run-it}

選擇**偵錯 > 執行（不偵錯）**。XAML 和 C# 檔案仍與之前相同。

## Windows Forms {#windows-forms}

範例是 [Notes](../../ui-framework/samples/Notes)，一個有文字方塊、按鈕和清單的表單。步驟相同，改的也是同一行：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` 和目標架構保持不變。

建置之後，設計檢視會顯示表單：

![設計檢視顯示筆記程式的表單](images/winforms-after.png)

## 包含多個專案的方案 {#solutions-with-several-projects}

在方案資料夾中的 `global.json` 檔案裡只寫一次版本：

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

專案就可以用不帶版本的 `Sdk="OpenAvalon.Sdk"`。如果你已經有 `global.json`，把 `msbuild-sdks` 部分加進去即可。修改每個使用 WPF 或 Windows Forms 的專案。兩者都不用的專案保持原樣。

## 如果編輯器仍顯示錯誤 {#if-the-editor-still-shows-errors}

建置方案。在建置下載套件並產生缺少的程式碼之前，編輯器可能會把新 SDK 的型別和其他名稱標示為錯誤。

## 需要額外處理的部分 {#what-needs-more-work}

能建置成功的程式不代表移轉完成。下列部分依賴 Windows，請逐一檢查：

| 你的程式使用 | 會遇到什麼 |
|---|---|
| 透過 `DllImport` 呼叫的 Windows 函式、視窗控制代碼（`HWND`）或 COM | 在 macOS 和 Linux 上不存在。請替換它們，或只在 Windows 上呼叫。 |
| `D3DImage`、Direct3D 或視窗內的原生控制項 | 無法移植。請規劃替代方案。 |
| WPF 程式的列印 | 在 macOS 和 Linux 上使用 CUPS。請用你自己的文件測試。 |
| Windows Forms 程式的列印 | 只能在 Windows 上使用。從 12.0.0-preview.225 起，預覽列印在 macOS 和 Linux 上也能開啟，但其中的**列印**按鈕在那裡會失敗。 |
| `NotifyIcon`，通知區域中的圖示 | 程式可以在 macOS 和 Linux 上執行，但那裡不會顯示圖示。不要讓它成為開啟或關閉視窗的唯一方法。 |
| `RenderTargetBitmap`，例如把視窗儲存成圖片 | 在 macOS 上用一個小程式試過，可以使用。請在其他系統上測試。 |
| 螢幕助讀程式和其他協助工具 | Windows 和 macOS 上部分支援，Linux 上還沒有。 |
| 其他公司的程式庫 | 許多不需修改即可使用。請逐一測試，尤其是它自己會呼叫 Windows 的程式庫。 |
| 檔案路徑 | 使用 `Path.Combine`。多數 Linux 系統的檔案名稱區分大小寫。 |

各部分的狀態請見 [OpenAvalon 提供什麼](openavalon.md#what-openavalon-provides)。

接著在你想支援的每個系統上測試程式。

如果某項功能在微軟版本中可以運作、在這裡不行，請[開一個 issue](README.md#getting-help)，附上能重現問題的小程式。

我在搭載 Apple 晶片的 macOS 上，用 OpenDevelop 6.0.0 的測試版，透過 IDE 的自動化功能試過兩個範例：使用 .NET 11 時，可以建置、在設計工具中開啟並啟動；使用 .NET 10 時，可以建置和啟動。當時使用的是 12.0.0-preview.220；使用 12.0.0-preview.242 時，我只建置過它們。沒有試過 Windows 和 Linux。
