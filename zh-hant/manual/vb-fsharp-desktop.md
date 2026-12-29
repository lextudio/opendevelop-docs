# 用 Visual Basic 和 F# 開發 WPF 與 Windows Forms

WPF 和 Windows Forms 程式也可以用 Visual Basic 或 F# 撰寫。使用 [OpenAvalon](../ui-framework/openavalon.md) 時，程式可以在 Windows、macOS 和 Linux 上執行。本頁說明每種語言有哪些功能可用。F# 的其他內容見 [F# 專案](fsharp.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[您的第一個 WPF 程式](walkthroughs/first-wpf-program.md)、[您的第一個 Windows Forms 程式](walkthroughs/first-windows-forms-program.md)、[學習 Visual Basic](walkthroughs/learn-visual-basic.md)。
<!-- /walkthroughs -->

## 範本 {#templates}

| 範本 | 簡短名稱 | 語言 |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#、F#、Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#、F#、Visual Basic |
| .NET SDK 的 WPF 應用程式和 WPF 程式庫，用於微軟 WPF | `wpf`、`wpflib`、`wpfcustomcontrollib`、`wpfusercontrollib` | C#、Visual Basic |
| .NET SDK 的 Windows Forms 應用程式和程式庫，用於微軟 Windows Forms | `winforms`、`winformslib`、`winformscontrollib` | C#、Visual Basic |

選擇**檔案 > 新增 > 方案**，在搜尋方塊中輸入 `openavalon`，就能找到前兩個。.NET SDK 內建的範本都沒有 F# 版。

用 .NET SDK 範本建立的 Visual Basic 專案只需要改一處，也就是專案檔的第一行：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.227">
```

更多說明請見[移轉程式](../ui-framework/migrating.md)。

## 設計工具 {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | 可用，包括事件 | 可用，包括事件 |
| F# | 可用，包括事件 | 無法使用，請用程式碼撰寫表單 |

在 Visual Basic 視窗中，新按鈕寫入了 XAML；事件步驟在那裡寫入 `Click="okButton_Click"`，並在 `MainWindow.xaml.vb` 中寫入這個方法：

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

在 Visual Basic 表單中，設計工具把按鈕、它的文字和事件寫入 `Form1.Designer.vb`，把空方法寫入 `Form1.vb`。操作步驟請見[視覺化設計工具](designers.md#edit-a-window-or-a-form)。

## F# 視窗中的事件 {#events-in-an-f-window}

F# 沒有部分類別。建置過程會依 `MainWindow.xaml` 建立整個 `MainWindow` 類別，所以事件方法要寫在繼承它的類別中：

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

啟動程式時要用這個類別，而不是 `MainWindow`。每個有 `x:Name` 的元素都是視窗的欄位，所以也可以在程式碼中附加事件：`window.okButton.Click.Add(fun _ -> ...)`。

設計工具的事件步驟會在繼承視窗的類別中加入方法，並在 XAML 中寫入 `Click="okButton_Click"`。一次**復原**會同時取消這兩處修改。新方法暫時什麼都不做：

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

**OpenAvalon WPF Application** 範本帶有這樣的類別，即 `MainWindow.fs` 中的 `MainWindowCode`，`Program.fs` 用它啟動程式。以前建立的專案沒有這樣的類別，這時設計工具不會變更 XAML，並會顯示要加入哪一行。寫好這個類別，改用它啟動程式，然後重新選擇事件。

也可以在事件清單中[自己輸入方法的名稱](designers.md#event-names)，設計工具會用同樣的方式加入這個名稱的方法。

沒有這個方法時，程式仍能建置，但啟動時會停止，並顯示「Method 'MainWindow.okButton_Click' not found」。從 OpenAvalon 12.0.0-preview.225 起，建置時會出現警告 `LWXSG1004`，指出 XAML 中的行、方法的名稱和需要它的類別。我在用新範本建立的專案中看到了這個警告，加入方法後它就消失了。在 macOS 上的 6.0.0 測試版中，設計工具也能把方法加入 `MainWindowCode`，程式可以建置並啟動。

## 使用 OpenAvalon 建置 {#building-with-librewpf-and-librewinforms}

在搭載 Apple 晶片的 macOS 上，使用 .NET 11 和 `OpenAvalon.Sdk` 12.0.0-preview.227，這些專案都能建置。使用 12.0.0-preview.220 時，我還啟動過它們，並持續執行了十二秒：

| 專案 | 語言 |
|---|---|
| `openavalon.wpf` | Visual Basic、F# |
| `openavalon.winforms` | Visual Basic、F# |
| 改過第一行的 `wpf` | Visual Basic |
| 改過第一行的 `winforms` | Visual Basic |

設計工具和 F# 視窗的事件是用 6.0.0 的測試版，透過 IDE 的自動化功能試的。沒有試過 Windows 和 Linux，也沒有試過只能在 Windows 上執行的微軟 WPF 或微軟 Windows Forms 專案。
