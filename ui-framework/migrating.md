# Migrating a WPF or Windows Forms program

For many programs the migration to [OpenAvalon](openavalon.md) is one line in the project file. This page does it in OpenDevelop with two small
samples. The pictures are from macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Run a WPF or Windows Forms program on every system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Before you start {#before-you-start}

- Use OpenDevelop 6.0.0 or newer.
- Commit your work, so that you can go back.
- The project file must be in the SDK style: its first line names an `Sdk`. [Convert an old project](../manual/projects.md#sdk-style) on Windows first.
- The project must target .NET 10 or .NET 11. If it targets .NET Framework or an older .NET, upgrade it on Windows first, and check that
  it still works.
- Look for the parts in [What needs more work](#what-needs-more-work).

## WPF {#wpf}

The sample is [TipCalculator](samples/TipCalculator), a window with a text box, a slider and data binding.

### 1. Open the project {#1-open-the-project}

Choose **File > Open > Project/Solution** and select `TipCalculator.csproj`. On macOS and Linux, the design view of
`MainWindow.xaml` says that it cannot show a project for Microsoft's WPF:

![The design view says that the project uses Microsoft WPF, which runs only on Windows](images/wpf-before.png)

**Build > Build Solution** fails there as well. The **Error List** pad says that a project that targets Windows cannot be
built on this operating system. On Windows, both work.

### 2. Change the SDK {#2-change-the-sdk}

Right-click the project in the **Projects** pad and choose **Edit Project File**. Change the first line and nothing else:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Save the file. OpenDevelop loads the project again.

![The project file with the new first line, and the errors of the last build below it](images/wpf-project-file.png)

The target framework stays `net10.0-windows`, and `UseWPF` stays too. The program still runs on every system.

### 3. Build and look at the window {#3-build-and-look-at-the-window}

Choose **Build > Build Solution**. The first build downloads OpenAvalon. The design view of `MainWindow.xaml` then
shows the window, and the line below it names OpenAvalon:

![The design view shows the window of the tip calculator](images/wpf-after.png)

### 4. Run it {#4-run-it}

Choose **Debug > Run without debugger**. The XAML and the C# files are still the same as before.

## Windows Forms {#windows-forms}

The sample is [Notes](samples/Notes), a form with a text box, a button and a list. The steps are the same, and it is the
same line:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` and the target framework stay as they are.

After the build, the design view shows the form:

![The design view shows the form of the notes program](images/winforms-after.png)

## Solutions with several projects {#solutions-with-several-projects}

Write the version once, in a `global.json` file in the folder of the solution:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

The projects then use `Sdk="OpenAvalon.Sdk"` without a version. If you already have a `global.json`, add the `msbuild-sdks` part
to it. Change every project that uses WPF or Windows Forms. Projects that use neither stay as they are.

## If the editor still shows errors {#if-the-editor-still-shows-errors}

Build the solution. The editor can mark the types of the new SDK, and other names, as errors until a
build has downloaded the packages and created the missing code.

## What needs more work {#what-needs-more-work}

A program that builds is not finished. These parts depend on Windows, so look at them one by one:

| Your program uses | What to expect |
|---|---|
| Windows functions through `DllImport`, window handles (`HWND`) or COM | They do not exist on macOS and Linux. Replace them, or call them on Windows only. |
| `D3DImage`, Direct3D or native controls inside a window | Not portable. Plan a replacement. |
| Printing in a WPF program | Uses CUPS on macOS and Linux. Test it with your own documents. |
| Printing in a Windows Forms program | Works only on Windows. From 12.0.0-preview.225, the print preview opens on macOS and Linux too, but its **Print** button fails there. |
| `NotifyIcon`, an icon in the notification area | The program runs on macOS and Linux, but no icon shows there. Do not make it the only way to open or close a window. |
| `RenderTargetBitmap`, for example to save a window as a picture | Worked in a small program on macOS. Test it on the other systems. |
| Screen readers and other accessibility tools | Partial on Windows and macOS, and nothing on Linux yet. |
| Libraries from other companies | Many work without a change. Test each one, above all if it calls Windows itself. |
| File paths | Use `Path.Combine`. File names are case-sensitive on most Linux systems. |

[What OpenAvalon provides](openavalon.md#what-openavalon-provides) has the state of each part.

Then test the program on every system you want to support.

If something works with Microsoft's version and not here, please [open an issue](README.md#getting-help) with a small
program that shows it.

I tried both samples in a test version of 6.0.0 on macOS with Apple silicon, through the IDE's automation: with .NET 11 they built, opened in the designer
and started. With .NET 10 they built and started. That was with 12.0.0-preview.220. With 12.0.0-preview.242 I only built them. I did not try Windows and Linux.
