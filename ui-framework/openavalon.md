# OpenAvalon

[OpenAvalon](/openavalon/) is an open-source distribution of WPF and Windows Forms, maintained by LeXtudio. It brings a familiar
programming model to desktop, mobile and browser targets. OpenDevelop uses OpenAvalon, and other applications can use it
without OpenDevelop. Packages are preview releases, and compatibility depends on the application and platform.

OpenAvalon brings together the code of three open-source projects by Wiesław Šoltés, LibreWPF, LibreWinForms and ProGPU, and adds
our own design work and patches. We are grateful for these projects: we take in their new work and offer our changes back to them.
The packages are named `OpenAvalon.*` and fit each other, so your program refers only to them.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Run a WPF or Windows Forms program on every system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## How text is drawn {#how-text-is-drawn}

Layout and glyph positions come from OpenAvalon's own graphics engine, so lines break at the same places in every mode. Only the pixels of the glyphs differ. They can come from
the system's rasterizer, and then look like the text of other programs there, or from OpenAvalon's own (ProGPU), and then look the same on every system.

On Windows, this is about windows that OpenAvalon's own renderer draws, which is an opt-in mode. Ordinary WPF windows use WPF's own renderer there.

| System | Mode | Good for | Limits | How to get it |
|---|---|---|---|---|
| Windows | **ClearType**, by DirectWrite: red, green and blue are covered separately | The sharpest text on ordinary LCD screens at 100 %, and what WPF programs normally show | Needs an opaque window. Colored edges show when the text is enlarged, also in screenshots | Default if ClearType is on in Windows; `UseClearType` = `true` |
| Windows | **Grayscale**, by DirectWrite: one coverage for each pixel | No colored edges. Also right on transparent windows and in cached layers. The look of WinUI | A little softer than ClearType at 100 % | Default if ClearType is off in Windows; `UseClearType` = `false` |
| macOS | **Core Text**, with font smoothing: one coverage for each pixel | Close to native Mac programs, with somewhat heavier stems. No colored edges. Handles variable fonts | Looks different from the same program on other systems | `UseNativeGlyphRasterization` = `true` |
| Linux, 64-bit | **FreeType**, without hinting, stems slightly strengthened | Close to other Linux programs | Needs `libfreetype.so.6`. Variable fonts are drawn by OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| All | **OpenAvalon's own** | The same look on every system | Looks different from the other programs of the system | Default on macOS and Linux; on Windows `UseNativeGlyphRasterization` = `false`. The only mode so far on iPad, Android and in the browser |

Which one to choose:

- **Set nothing on Windows** for a normal desktop program. **Choose grayscale** there for transparent windows, or when you make pictures of your program.
- **Turn the system's rasterizer on** for macOS and Linux when your program should look like the others there. OpenDevelop does so on both; on macOS, **Draw text the macOS way** in its options turns it off.
- **Choose OpenAvalon's own** when it has to look the same everywhere.

### Set the mode {#set-the-text-mode}

In the project file:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Or in code, with the class `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` is set in the same two ways. A change shows when the window is next drawn.

### When another mode takes over {#when-another-mode-takes-over}

- Where ClearType cannot work, the text is drawn in grayscale. `UseClearType` changes nothing outside Windows, and text that asks for ClearType there is drawn by OpenAvalon itself.
- OpenAvalon draws the glyphs that the system's rasterizer does not: rotated text on Windows, and on macOS and Linux color glyphs and sizes below 6 or above 48 physical pixels.
- `TextOptions.TextRenderingMode` on an element wins over the settings.
- The environment variable `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` turns the system's rasterizer off on every system. Use it to compare.

On Windows, the developers compared the modes with DirectWrite, with the font Inter at 12 to 24 pixels, on a scale from 0 to 255: ClearType differs by at most 4, grayscale by at
most 2, and OpenAvalon's own drawing by 13 to 36 on average.

This section describes OpenAvalon 12.0.0-preview.227. I built a program with both settings on macOS, but did not compare the modes on each system. Font availability and input methods vary by platform.
See [Fonts, colors and themes](/manual/appearance#editor-font) for OpenDevelop's text settings.

## WPF and Windows Forms in one program {#wpf-and-windows-forms-in-one-program}

A program can use both frameworks, and the repository has a sample of that (`WpfWinFormsHello`). They share some of the stack below
them and not yet all of it:

| Layer | State |
|---|---|
| Text and rendering | Shared: both frameworks draw through `OpenAvalon.Rendering` and `OpenAvalon.Text` (fonts, shaping, glyph rasterization, rich text) |
| Input method and file dialogs | Shared: one copy of the code serves WPF and Windows Forms |
| WebView2 | Shared: the WPF and Windows Forms controls sit on the same WebView2 core |
| Accessibility on macOS | Shared: one bridge to the native accessibility APIs serves both |
| Runtime assemblies | Shared: one copy of `System.Private.Windows.Core` and Accessibility |
| Clipboard, and drag and drop with other programs | Shared from 12.0.0-preview.225. On Windows, WPF keeps its own clipboard code |
| Windows and popups, monitors, message, color and font dialogs | Not shared yet: each framework has its own |
| `WindowsFormsHost` (Windows Forms inside WPF) | Works on macOS and Linux (arm64, Wayland and X11). On Windows the hosted form shows in the WPF window; input, focus and resizing inside it were not checked |

I read this from the repository's support matrix, and I did not run the samples for this page. "Rich text is shared" is the
design of the text stack; I did not check it separately.

## Used every day by a large program {#used-every-day-by-a-large-program}

OpenDevelop is a large WPF program: an IDE with docking, a code editor, designers, a terminal, a debugger and many tool windows.
It runs on OpenAvalon on Windows, macOS and Linux, and its own tests start the real IDE and drive it: they run on Windows and
Linux in continuous integration, and on macOS on the developer's own Mac. A problem in layout, input, text, popups or windows therefore shows up in OpenDevelop first, and
it is fixed in OpenAvalon. That is more use than a framework's own samples get. It does not replace testing your own program
on each target.

## What OpenAvalon provides {#what-openavalon-provides}

Besides running WPF and Windows Forms programs on the desktop, OpenAvalon provides:

| Feature | What it gives you | State |
|---|---|---|
| XAML source generator | Compiles XAML to code, with typed binding paths where a data type is supplied | Run on Windows, macOS, Linux, iOS and Android |
| C#, Visual Basic and F# alike | The SDK gives all three the startup code. The XAML source generator supports Visual Basic with the same generator, which writes Visual Basic, and F# with an MSBuild tool. The F# route has no C# expressions and no hot reload | Samples for F#, and for Visual Basic with the generator and with compiled XAML (BAML), open their window on macOS, Windows and Linux (x64 and ARM64). That they draw correctly was checked on macOS only |
| NativeAOT | Compiled XAML with native publishing for supported application paths | A prototype on macOS with Apple silicon; on iOS, an app was compiled ahead of time and run on the simulator and one iPad; planned elsewhere. Not every WPF feature works with trimming or AOT |
| Mobile | iOS and Android heads that run a shared application | Runs were on the iOS simulator and the Android emulator, so phones are a preview. Frame pacing on an Android device and a signed store build were not tried |
| Browser | A browser head: the same WPF view on a WebGPU canvas in WebAssembly, on .NET 11, with Mono AOT for publishing. Input, the clipboard, touch, the mouse cursor and input methods (through TextCore) are forwarded from the page | A preview. The head has no accessibility, web view, printing, file dialogs or Windows Forms. Tried in Chromium and Safari on macOS and in Safari on an iPhone (first frame after about 12 seconds with Mono AOT and Brotli). Needs the `wasm-tools` workload and a browser with WebGPU and WebAssembly exnref (Chrome 137 or later). Not tried: Firefox, a real Android phone, and a Linux desktop with a GPU. A browser has no system fonts, so an application for Chinese, Japanese or Korean serves its own font |
| Web content | The `WebBrowser` control, with the system's web view | Works on macOS, iOS and Android; not on Linux. It has no `Document`, and its page lies above everything else that WPF draws in the window |
| WebView2 | The WebView2 API in Microsoft's namespaces, as `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) over the system's web view. It is a subset of Microsoft's API (37 of 127 types of the core), so code compiles unchanged only when it uses that subset. The WPF and Windows Forms `WebBrowser` run on it | From preview.199 on: macOS, the iOS simulator, the Android emulator and Windows (x64 and ARM64), with cookies, host objects, permissions, downloads and new windows. On Windows the WPF sample passed 40 of 42 checks; the two that failed are about downloads, which are included but not fully checked. The Windows Forms control was not tried on Windows. There is no backend for Linux or the browser |
| Clipboard and drag and drop | Text, HTML, RTF, images, files and formats of your own, exchanged with other programs, for WPF and Windows Forms | From 12.0.0-preview.225, on Windows, macOS and Linux. Drags to and from other programs do not work on phones and in the browser. The [OpenAvalon notes](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) list the limits. Tried on Windows, with a WPF and a Windows Forms program: pasting an image from the Snipping Tool, and dropping a file from File Explorer. The other formats, dragging out of a program, macOS and Linux were not tried |
| Printing in WPF | CUPS on macOS and Linux, the system's print screen on iOS and Android | Run on those systems. Windows Forms prints only on Windows |
| Accessibility | Platform bridges from WPF automation peers to the native accessibility APIs | Partial on Windows, macOS, iOS and Android, and absent on Linux and in the browser. No screen reader has qualified it yet. Test with the assistive technology you support |
| `WindowsFormsHost` | Hosting Windows Forms inside WPF | Works on macOS and Linux (arm64). On Windows the hosted form shows; input, focus and resizing were not checked |

For current samples and their tested configurations, see the
[OpenAvalon repository](https://github.com/lextudio/openavalon/tree/main/samples).

## Get the packages {#get-the-packages}

[Use the OpenAvalon packages](use-openavalon.md) explains the package source, SDK version and XAML source generator.

## Report a problem {#report-a-problem}

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Include the package version,
operating system and architecture, and a small program that reproduces the problem.
