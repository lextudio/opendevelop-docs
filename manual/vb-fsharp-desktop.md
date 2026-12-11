# Visual Basic and F# with WPF and Windows Forms

This page says what works when a WPF or Windows Forms project is written in Visual Basic or F#. The tests ran on macOS with
.NET SDK 11. The designer was tried in OpenDevelop 5.9.8, and the builds below with the `dotnet build` command and two builds of
LibreWPF and LibreWinForms. Projects that use Microsoft WPF or Microsoft Windows
Forms run only on Windows and were not tried.

## Templates

The .NET SDK has these templates for desktop programs:

| Template | Short name | Languages |
|---|---|---|
| WPF Application, WPF Class Library, WPF Custom Control Library, WPF User Control Library | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App, Class Library, Control Library | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

There is no F# template for either. `dotnet new wpf -lang "F#"` did not create a project.

## The designer

The WPF designer works with a Visual Basic project. A window from `dotnet new wpf -lang VB` with a `TextBlock` and a `Button`
was drawn by the LibreWPF design host, even before the first build. The steps in
[Visual designers](designers.md#edit-a-window-or-a-form) work the same way:

- A button dragged from the **Tools** pad was added to the XAML.
- A changed `Content` was written to the XAML.
- The event step added `Click="Button_Click"` to the XAML and this method to `MainWindow.xaml.vb`:

```vb
Private Sub Button_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

The Windows Forms designer was not tried with a Visual Basic form.

## Building with LibreWPF and LibreWinForms

Whether a Visual Basic or F# project builds depends on the version of the Libre SDK.

**The older build** is 0.1.0-preview.69, without a number after it. It adds only C# files to the project, such as `ProGPU.Wpf.Sdk.PortableBootstrap.cs`, and the Visual
Basic and F# compilers cannot read them. A Visual Basic project reported 102 errors such as BC30626 and BC30037, and an F#
project stopped with FS0226.

**The newer build** is 0.1.0-preview.69.143.1. It is the build the OpenDevelop source pins at the time of writing. It writes the start-up code in
the language of the project. It was tried on macOS with .NET SDK 11, with `LibreWPF.Sdk` and the target `net10.0-windows`:

| Project | Result |
|---|---|
| Visual Basic WPF with XAML | Builds, and the program kept running for twelve seconds. |
| F# WPF with the window made in code | Builds, and the program kept running for twelve seconds. |
| Visual Basic Windows Forms | Builds, and the program kept running for twelve seconds. |
| F# Windows Forms | Builds. It stopped at start with "No LibreWinForms platform backend is registered" until main called `ProGpu.Wpf.Sdk.PortableBootstrap.ensure ()` first. With that call it kept running for twelve seconds. |

The Windows Forms projects in the table use `LibreWPF.Sdk` together with `<UseWindowsForms>true</UseWindowsForms>`. I did not look at
any of the windows, because a screenshot of the screen was not possible in this test, so the table says only that the programs
built and did not stop.

F# has no way to run code when the program loads, so in builds 143.1 and 149.1 an F# Windows Forms program that uses `LibreWPF.Sdk` must start with this call:

```fsharp
[<EntryPoint; STAThread>]
let main _ =
    ProGpu.Wpf.Sdk.PortableBootstrap.ensure ()
    // create the windows here
```

The F# WPF program that makes its window in code ran without the call in 143.1. For Windows Forms, build 0.1.0-preview.69.151.1 (below) removes the need for it.

**`LibreWinForms.Sdk` alone.** In 0.1.0-preview.69.143.1 a Visual Basic project with `LibreWinForms.Sdk` (not `LibreWPF.Sdk`) failed to build
with the same BC30626 and BC30037 errors in `LibreWinForms.ApplicationBootstrap.g.cs`. The next build, 0.1.0-preview.69.149.1, fixes this. It was
tried on macOS with .NET SDK 11 and the target `net10.0`, with `LibreWinForms.Sdk` and `<UseWindowsForms>true</UseWindowsForms>`:

| Project | Result |
|---|---|
| Visual Basic Windows Forms (`Sub Main`) | Builds, and the program kept running for twelve seconds. |
| F# Windows Forms | Builds, and the program kept running for twelve seconds, with no call to `ensure ()` in main. |

**The call is no longer needed in build 151.1.** In 0.1.0-preview.69.151.1 (ProGPU 0.1.0-preview.70.151.1) an F# Windows Forms program that uses
`LibreWPF.Sdk` with `UseWindowsForms` started and kept running for twelve seconds without the call to `ensure ()`, and so did an F# WPF
program that makes its window in code. The OpenDevelop developers report that a program with both WPF and Windows Forms, and the XAML
source generator case, also work; I did not try those two. Calling `ensure ()` anyway stays harmless, they say.

Builds 149.1 and 151.1 are published to lextudio GitHub Packages. The OpenDevelop source still pins an older build, so the IDE itself does not use them yet.

Not tried: F# with XAML, Windows, Linux, and Microsoft WPF or Microsoft Windows Forms on Windows. How a reader gets builds
143.1, 149.1 and 151.1 was not checked either.
