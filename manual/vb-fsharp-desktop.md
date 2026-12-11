# Visual Basic and F# with WPF and Windows Forms

This page says what works when a WPF or Windows Forms project is written in Visual Basic or F#. The tests ran on macOS with
LibreWPF and LibreWinForms, version 0.1.0-preview.69, and .NET SDK 11. Projects that use Microsoft WPF or Microsoft Windows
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

## Building with LibreWPF or LibreWinForms does not work yet

A Visual Basic project that uses `LibreWPF.Sdk` or `LibreWinForms.Sdk` does not build. The SDK adds a C# file to the project
(`ProGPU.Wpf.Sdk.PortableBootstrap.cs` for LibreWPF, `LibreWinForms.ApplicationBootstrap.g.cs` for LibreWinForms), and the Visual
Basic compiler cannot read it. The build reported 102 errors in the first file, such as BC30626 and BC30037.

An F# project fails in the same way. The compiler stops with FS0226, because the file does not end in `.fs`.

So on macOS and Linux, use C# for programs that use LibreWPF or LibreWinForms. See
[Migrating a WPF or Windows Forms program](../ui-framework/migrating.md) to change a project.
