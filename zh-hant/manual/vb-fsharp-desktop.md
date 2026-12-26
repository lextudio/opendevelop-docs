# 用 Visual Basic 和 F# 開發 WPF 與 Windows Forms

WPF 和 Windows Forms 程式也可以用 Visual Basic 或 F# 撰寫。使用 [OpenAvalon](../ui-framework/openavalon.md) 時，程式可以在 Windows、macOS 和 Linux 上執行。本頁說明每種語言有哪些功能可用。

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
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.220">
```

更多說明請見[移轉程式](../ui-framework/migrating.md)。

## 設計工具 {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | 可用，包括事件 | 可用，包括事件 |
| F# | 可用，但事件方法要自己寫 | 無法使用，請用程式碼撰寫表單 |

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

對 F# 視窗，設計工具的事件步驟會在 XAML 中寫入 `Click="okButton_Click"`，但不會建立方法，請自己加入。沒有這個方法時，程式仍能建置，但啟動時會停止，並顯示「Method 'MainWindow.okButton_Click' not found」。

## 使用 OpenAvalon 建置 {#building-with-librewpf-and-librewinforms}

在搭載 Apple 晶片的 macOS 上，使用 .NET 11 和 `OpenAvalon.Sdk` 12.0.0-preview.220，這些專案都能建置、啟動，並持續執行了十二秒：

| 專案 | 語言 |
|---|---|
| `openavalon.wpf` | Visual Basic、F# |
| `openavalon.winforms` | Visual Basic、F# |
| 改過第一行的 `wpf` | Visual Basic |
| 改過第一行的 `winforms` | Visual Basic |

設計工具是在 OpenDevelop 6.0.0 RC10 中透過 IDE 的自動化功能試的。沒有試過 Windows 和 Linux，也沒有試過只能在 Windows 上執行的微軟 WPF 或微軟 Windows Forms 專案。
