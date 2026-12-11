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

## Building with LibreWPF or LibreWinForms

Out of the box, a Visual Basic project that uses `LibreWPF.Sdk` or `LibreWinForms.Sdk` does not build. The SDK adds C# files to
the project (`ProGPU.Wpf.Sdk.PortableBootstrap.cs` for LibreWPF, `LibreWinForms.ApplicationBootstrap.g.cs` and
`LibreWinForms.ApplicationConfiguration.g.cs` for LibreWinForms), and the Visual Basic compiler cannot read them. The build
reported 102 errors, such as BC30626 and BC30037. An F# project stops with FS0226 for the same reason.

This is a bug of the SDK and is being fixed. Until it is fixed, switch the C# files off in the project file.

### WPF, Visual Basic or F#

Add `ProGpuWpfEnablePortableBootstrap` to the first `PropertyGroup`:

```xml
<Project Sdk="LibreWPF.Sdk/0.1.0-preview.69">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
    <ProGpuWpfEnablePortableBootstrap>false</ProGpuWpfEnablePortableBootstrap>
  </PropertyGroup>
</Project>
```

With this line a Visual Basic WPF project and an F# WPF project built without errors. The Visual Basic program was started and
kept running for ten seconds without an error; its window was not looked at. The F# program was built but not started.

### Windows Forms, Visual Basic

Add two properties to the first `PropertyGroup`:

```xml
<LibreWinFormsGenerateApplicationBootstrap>false</LibreWinFormsGenerateApplicationBootstrap>
<LibreWinFormsGenerateApplicationConfiguration>false</LibreWinFormsGenerateApplicationConfiguration>
```

A Visual Basic Windows Forms project built with both lines, and the program kept running for ten seconds without an error. With
only the first line the build still failed on the configuration file. An F# Windows Forms project was not tried.

The bootstrap files set up LibreWPF and LibreWinForms when the program starts. What the programs lose without them was not
checked, so test a program before you rely on it.

## Another way: a Visual Basic or F# library

If you would rather keep the Libre project in C#, put your Visual Basic or F# code in a class library that does not use the
Libre SDK, and refer to it from the C# project. This was tried with a LibreWPF program on macOS and it built and ran.

The library is an ordinary project, here with the SDK `Microsoft.NET.Sdk` and the target `net10.0`:

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
  </PropertyGroup>
</Project>
```

For F#, the project file also has `<Compile Include="Calc.fs" />` in an `ItemGroup`. The C# program refers to the library
with a project reference, as in [Several projects in one solution](several-projects.md):

```xml
<ItemGroup>
  <ProjectReference Include="../VbLib/VbLib.vbproj" />
  <ProjectReference Include="../FsLib/FsLib.fsproj" />
</ItemGroup>
```

A call such as `VbLib.Greeter.Hello("OpenDevelop")` in the C# code returned the text from the Visual Basic module, and an F#
function `FsLib.Calc.Double(21)` returned 42. The windows, the XAML and the event handlers of the program stay in C#. Only
code that does not touch the user interface can be in the other language.
