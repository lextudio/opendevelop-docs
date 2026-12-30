# Visual Basic and F# with WPF and Windows Forms

A WPF or Windows Forms program can be written in Visual Basic or F# too, and with [OpenAvalon](../ui-framework/openavalon.md) it
runs on Windows, macOS and Linux. This page says what works in each language. For everything else about F#, see [F# projects](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](walkthroughs/first-wpf-program.md), [Your first Windows Forms program](walkthroughs/first-windows-forms-program.md), [Learn Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Templates {#templates}

| Template | Short name | Languages |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application and the WPF libraries of the .NET SDK, for Microsoft's WPF | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App and the libraries of the .NET SDK, for Microsoft's Windows Forms | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Choose **File > New > Solution** and type `openavalon` in the search box to find the first two. The .NET SDK itself has no F# template for either.

A Visual Basic project from a template of the .NET SDK needs one change, the first line of the project file:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrating a program](../ui-framework/migrating.md) has more about this.

## The designer {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Works, events included | Works, events included |
| F# | Works, events included | Not available. Write the form in code |

In a Visual Basic window, a new button was added to the XAML, and the event step wrote `Click="okButton_Click"` there and this method in `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

In a Visual Basic form, the designer wrote the button, its text and its event to `Form1.Designer.vb`, and the empty method to `Form1.vb`.
[Visual designers](designers.md#edit-a-window-or-a-form) has the steps.

## Events in an F# window {#events-in-an-f-window}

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

The event step of the designer adds the method to the class that inherits from the window, and writes `Click="okButton_Click"` to the XAML. One
**Undo** takes back both. The new method does nothing yet:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

The template **OpenAvalon WPF Application** has this class. It is `MainWindowCode` in `MainWindow.fs`, and `Program.fs` starts the program with it. A project that you
made earlier has no such class. The designer then leaves the XAML as it is, and a message shows the line to add. Write the class, start the program with it, and choose the
event again.

You can also [type the name of the method](designers.md#event-names) into the list of events. The designer then adds a method with that name in the same way.

Without the method the program still builds, but it stops at start with "Method 'MainWindow.okButton_Click' not found". From OpenAvalon 12.0.0-preview.225, the build warns you. The warning
`LWXSG1004` names the line in the XAML, the method and the class that needs it. I saw it in a project from the new template, and it went away when I added the method. In a test version of 6.0.0 on macOS, the designer also added the method
to `MainWindowCode`, and the program built and started.

## Building with OpenAvalon {#building-with-librewpf-and-librewinforms}

These projects build on macOS with Apple silicon, .NET 11 and `OpenAvalon.Sdk` 12.0.0-preview.242. With 12.0.0-preview.220 I also started them, and they kept running for twelve seconds:

| Project | Language |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` with the changed first line | Visual Basic |
| `winforms` with the changed first line | Visual Basic |

I tried the designer and the events of an F# window in test versions of 6.0.0, through the IDE's automation. I did not try Windows, Linux, or projects that use Microsoft WPF or Microsoft Windows
Forms, which run only on Windows.
