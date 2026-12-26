# Visual Basic and F# with WPF and Windows Forms

A WPF or Windows Forms program can be written in Visual Basic or F# too, and with [OpenAvalon](../ui-framework/openavalon.md) it
runs on Windows, macOS and Linux. This page says what works in each language.

## Templates

| Template | Short name | Languages |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application and the WPF libraries of the .NET SDK, for Microsoft's WPF | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App and the libraries of the .NET SDK, for Microsoft's Windows Forms | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Choose **File > New > Solution** and type `openavalon` in the search box to find the first two. The .NET SDK itself has no F# template for either.

A Visual Basic project from a template of the .NET SDK needs one change, the first line of the project file:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.220">
```

[Migrating a program](../ui-framework/migrating.md) has more about this.

## The designer

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Works, events included | Works, events included |
| F# | Works, but write the event methods yourself | Not available. Write the form in code |

In a Visual Basic window, a new button was added to the XAML, and the event step wrote `Click="okButton_Click"` there and this method in `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

In a Visual Basic form, the designer wrote the button, its text and its event to `Form1.Designer.vb`, and the empty method to `Form1.vb`.
[Visual designers](designers.md#edit-a-window-or-a-form) has the steps.

## Events in an F# window

F# has no partial classes. The build makes the whole class `MainWindow` from `MainWindow.xaml`, so the event methods go in a class that inherits from it:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Start the program with this class, not with `MainWindow`. Each element with an `x:Name` is a field of the window, so you can also attach an event
in code: `window.okButton.Click.Add(fun _ -> ...)`.

The event step of the designer writes `Click="okButton_Click"` to the XAML of an F# window, but no method. Add the method yourself. Without it the program still builds, but it
stops at start with "Method 'MainWindow.okButton_Click' not found".

## Building with OpenAvalon {#building-with-librewpf-and-librewinforms}

These projects built, started and kept running for twelve seconds on macOS with Apple silicon, .NET 11 and `OpenAvalon.Sdk` 12.0.0-preview.220:

| Project | Language |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` with the changed first line | Visual Basic |
| `winforms` with the changed first line | Visual Basic |

I tried the designer in OpenDevelop 6.0.0 RC10 through the IDE's automation. I did not try Windows, Linux, or projects that use Microsoft WPF or Microsoft Windows
Forms, which run only on Windows.
