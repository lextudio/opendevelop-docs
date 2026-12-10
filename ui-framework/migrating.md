# Migrating a WPF or Windows Forms program

For many programs the migration is one or two lines in the project file. This page does it in OpenDevelop with two small
samples. The pictures are from macOS.

## Before you start

- Commit your work, so that you can go back.
- The project file must be in the SDK style: its first line names an `Sdk`. Convert an old project on Windows first.
- The project must target .NET 10. If it targets .NET Framework or an older .NET, upgrade it on Windows first, and check that
  it still works.
- Look for the parts in [What needs more work](#what-needs-more-work).

## WPF

The sample is [TipCalculator](samples/TipCalculator), a window with a text box, a slider and data binding.

### 1. Open the project

Choose **File > Open > Project/Solution** and select `TipCalculator.csproj`. On macOS and Linux, the design view of
`MainWindow.xaml` says that it cannot show a project for Microsoft's WPF:

![The design view says that the project uses Microsoft WPF, which runs only on Windows](images/wpf-before.png)

**Build > Build Solution** fails there as well. The **Error List** pad says that a project that targets Windows cannot be
built on this operating system. On Windows, both work.

### 2. Change the SDK

Right-click the project in the **Projects** pad and choose **Edit Project File**. Change the first line and nothing else:

```xml
<Project Sdk="LibreWPF.Sdk/0.1.0-preview.69">
```

![The project file with the new first line, and the errors of the last build below it](images/wpf-project-file.png)

Save the file. OpenDevelop loads the project again. The target framework stays `net10.0-windows`, and `UseWPF` stays too.

### 3. Build and look at the window

Choose **Build > Build Solution**. The first build downloads LibreWPF. The design view of `MainWindow.xaml` now shows the
window, and the line below it names LibreWPF:

![The design view shows the window of the tip calculator](images/wpf-after.png)

### 4. Run it

Choose **Debug > Run without debugger**. The XAML and the C# files are still the same as before.

## Windows Forms

The sample is [Notes](samples/Notes), a form with a text box, a button and a list. The steps are the same, but two lines
change:

```xml
<Project Sdk="LibreWinForms.Sdk/0.1.0-preview.69">
```

```xml
<TargetFramework>net10.0</TargetFramework>
```

The target framework loses `-windows`. If you forget that, the build stops with the error `LWFTFM001`.

After the build, the design view shows the form:

![The design view shows the form of the notes program](images/winforms-after.png)

## Solutions with several projects

Write the version once, in a `global.json` file in the folder of the solution:

```json
{
  "msbuild-sdks": {
    "LibreWPF.Sdk": "0.1.0-preview.69",
    "LibreWinForms.Sdk": "0.1.0-preview.69"
  }
}
```

The projects then use `Sdk="LibreWPF.Sdk"` without a version. If you already have a `global.json`, add the `msbuild-sdks` part
to it. Change every project that uses WPF or Windows Forms. Projects that use neither stay as they are.

## If the editor still shows errors

The editor can keep the errors from before the change although the build succeeds. Restart OpenDevelop to remove them. An
error for `InitializeComponent` can remain in WPF projects; ignore it. Both are known problems:
[#49](https://github.com/lextudio/OpenDevelop/issues/49) and [#50](https://github.com/lextudio/OpenDevelop/issues/50).

## What needs more work

A program that builds is not finished. These parts depend on Windows, so look at them one by one:

| Your program uses | What to expect |
|---|---|
| Windows functions through `DllImport`, window handles (`HWND`) or COM | They do not exist on macOS and Linux. Replace them, or call them on Windows only. |
| `D3DImage`, Direct3D or native controls inside a window | Not portable. Plan a replacement. |
| Printing | Not finished. Outside Windows, the print dialog returns without printing. |
| `RenderTargetBitmap`, for example to save a window as a picture | Fails on macOS in version `0.1.0-preview.69`. |
| Screen readers and other accessibility tools | Not finished. |
| Libraries from other companies | Many work without a change. Test each one, above all if it calls Windows itself. |
| File paths | Use `Path.Combine`. File names are case-sensitive on most Linux systems. |

LibreWPF describes the [limits of printing, accessibility and NativeAOT](https://github.com/wieslawsoltes/LibreWPF/blob/progpu-rendering-port/docs/nativeaot-accessibility-printing.md)
in more detail.

Then test the program on every system you want to support. On Linux, LibreWPF uses X11, also in a Wayland session; its
[README](https://github.com/wieslawsoltes/LibreWPF#linux-windowing-behavior) explains why and how to change it.

If something works with Microsoft's version and not here, please [open an issue](README.md#getting-help) with a small
program that shows it.
