# 用 Visual Basic 和 F# 開發 WPF 與 Windows Forms

本頁說明以 Visual Basic 或 F# 撰寫 WPF 或 Windows Forms 專案時，哪些功能可用。測試是在 macOS 上以 .NET SDK 11 進行的。設計工具在 OpenDevelop 5.9.8 中試過，下面的建置則使用 `dotnet build` 指令以及兩個 LibreWPF 和 LibreWinForms 組建。使用微軟 WPF 或微軟 Windows Forms 的專案只能在 Windows 上執行，沒有試過。

## 範本 {#templates}

.NET SDK 為桌面程式提供以下範本：

| 範本 | 簡短名稱 | 語言 |
|---|---|---|
| WPF Application、WPF Class Library、WPF Custom Control Library、WPF User Control Library | `wpf`、`wpflib`、`wpfcustomcontrollib`、`wpfusercontrollib` | C#、Visual Basic |
| Windows Forms App、Class Library、Control Library | `winforms`、`winformslib`、`winformscontrollib` | C#、Visual Basic |

兩者都沒有 F# 範本。`dotnet new wpf -lang "F#"` 沒有建立專案。

## 設計工具 {#the-designer}

WPF 設計工具可用於 Visual Basic 專案。用 `dotnet new wpf -lang VB` 建立、含一個 `TextBlock` 和一個 `Button` 的視窗，由 LibreWPF 設計主機繪製出來，甚至在第一次建置之前就可以。[視覺化設計工具](designers.md#edit-a-window-or-a-form)中的步驟同樣適用：

- 從**工具箱**面板拖曳出來的按鈕加入了 XAML。
- 修改過的 `Content` 寫入了 XAML。
- 事件步驟在 XAML 中加入 `Click="Button_Click"`，並在 `MainWindow.xaml.vb` 中加入這個方法：

```vb
Private Sub Button_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Windows Forms 設計工具沒有用 Visual Basic 表單試過。

## 使用 LibreWPF 和 LibreWinForms 建置 {#building-with-librewpf-and-librewinforms}

Visual Basic 或 F# 專案能否建置，取決於 Libre SDK 的版本。

**舊組建**是 0.1.0-preview.69（後面沒有數字）。它只向專案加入 C# 檔案，例如 `ProGPU.Wpf.Sdk.PortableBootstrap.cs`，而 Visual Basic 和 F# 編譯器無法讀取。Visual Basic 專案回報了 102 個錯誤，例如 BC30626 和 BC30037；F# 專案以 FS0226 停止。

**新組建**是 0.1.0-preview.69.143.1。它是撰寫本文時 OpenDevelop 原始碼固定使用的組建。它以專案所用的語言撰寫啟動程式碼。在 macOS 上以 .NET SDK 11、`LibreWPF.Sdk` 和目標 `net10.0-windows` 試過：

| 專案 | 結果 |
|---|---|
| 使用 XAML 的 Visual Basic WPF | 建置成功，程式持續執行了十二秒。 |
| 視窗以程式碼建立的 F# WPF | 建置成功，程式持續執行了十二秒。 |
| Visual Basic Windows Forms | 建置成功，程式持續執行了十二秒。 |
| F# Windows Forms | 建置成功。啟動時以「No LibreWinForms platform backend is registered」停止，直到 main 先呼叫 `ProGpu.Wpf.Sdk.PortableBootstrap.ensure ()`。加上這個呼叫後持續執行了十二秒。 |

表中的 Windows Forms 專案使用 `LibreWPF.Sdk` 搭配 `<UseWindowsForms>true</UseWindowsForms>`。這次測試中無法擷取螢幕畫面，我沒有看過任何一個視窗，所以表格只表示程式建置成功且沒有停止。

F# 沒有辦法在程式載入時執行程式碼，所以在組建 143.1 和 149.1 中，使用 `LibreWPF.Sdk` 的 F# Windows Forms 程式必須先做這個呼叫：

```fsharp
[<EntryPoint; STAThread>]
let main _ =
    ProGpu.Wpf.Sdk.PortableBootstrap.ensure ()
    // create the windows here
```

以程式碼建立視窗的 F# WPF 程式在 143.1 中不需要這個呼叫就能執行。對 Windows Forms 而言，組建 0.1.0-preview.69.151.1（見下文）讓它不再需要。

**單獨使用 `LibreWinForms.Sdk`。** 在 0.1.0-preview.69.143.1 中，使用 `LibreWinForms.Sdk`（而非 `LibreWPF.Sdk`）的 Visual Basic 專案建置失敗，`LibreWinForms.ApplicationBootstrap.g.cs` 中出現同樣的 BC30626 和 BC30037 錯誤。下一個組建 0.1.0-preview.69.149.1 修正了這個問題。在 macOS 上以 .NET SDK 11、目標 `net10.0`、`LibreWinForms.Sdk` 和 `<UseWindowsForms>true</UseWindowsForms>` 試過：

| 專案 | 結果 |
|---|---|
| Visual Basic Windows Forms（`Sub Main`） | 建置成功，程式持續執行了十二秒。 |
| F# Windows Forms | 建置成功，main 中沒有呼叫 `ensure ()`，程式持續執行了十二秒。 |

**組建 151.1 起不再需要這個呼叫。** 在 0.1.0-preview.69.151.1（ProGPU 0.1.0-preview.70.151.1）中，使用 `LibreWPF.Sdk` 和 `UseWindowsForms` 的 F# Windows Forms 程式不呼叫 `ensure ()` 就能啟動並持續執行十二秒，以程式碼建立視窗的 F# WPF 程式也一樣。OpenDevelop 開發者回報，同時使用 WPF 和 Windows Forms 的程式以及 XAML 原始碼產生器的情況也能運作；這兩種我沒有試。他們說，即使仍呼叫 `ensure ()` 也沒有壞處。

組建 149.1 和 151.1 已發佈到 lextudio GitHub Packages。OpenDevelop 原始碼仍固定使用較舊的組建，所以 IDE 本身還沒有用到它們。

沒有試過：使用 XAML 的 F#、Windows、Linux，以及 Windows 上的微軟 WPF 或微軟 Windows Forms。讀者要如何取得組建 143.1、149.1 和 151.1 也沒有查過。
