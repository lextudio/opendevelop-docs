# OpenAvalon

[OpenAvalon](/openavalon/) is an open-source .NET UI framework developed by LeXtudio. It brings a familiar WPF
programming model to desktop, mobile and browser targets. OpenDevelop uses OpenAvalon, and other applications can use it
independently. Packages are preview releases, and compatibility depends on the application and platform.

OpenAvalon is built on the code of three experimental projects by Wiesław Šoltés, and we are grateful for them. LeXtudio has
developed it on its own since then. It is a separate framework with its own packages, named `OpenAvalon.*`, and a program that
uses it does not refer to those projects.

## How text is drawn

Layout and glyph positions come from OpenAvalon's own graphics engine, so text lays out the same on every system. For the glyph
pixels it can use the operating system's own rasterizer:

| System | Glyph rasterizer |
|---|---|
| macOS | Core Text, with font smoothing |
| Linux | FreeType, on 64-bit systems where the library is present |
| Windows | Windows' own text engine (DirectWrite), as in Microsoft's WPF. OpenAvalon's own renderer is an opt-in mode there, and it draws grayscale text without ClearType |

The native glyph rasterizer on macOS and Linux is the program's choice: it is off until the program turns it on with the
`ProGPU.Wpf.UseNativeGlyphRasterization` setting. OpenDevelop offers it as an option on macOS. Without it, or where the library is missing, OpenAvalon uses its own
rasterizer. I did not compare the three on every system for this page. Font availability and input methods vary by platform.
See [Fonts, colors and themes](/manual/appearance#editor-font) for OpenDevelop's text settings.

## WPF and Windows Forms in one program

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

## Used every day by a large program

OpenDevelop is a large WPF program: an IDE with docking, a code editor, designers, a terminal, a debugger and many tool windows.
It runs on OpenAvalon on Windows, macOS and Linux, and its own tests start the real IDE and drive it: they run on Windows and
Linux in continuous integration, and on macOS on the developer's own Mac. A problem in layout, input, text, popups or windows therefore shows up in OpenDevelop first, and
it is fixed in OpenAvalon. That is more use than a framework's own samples get. It does not replace testing your own program
on each target.

## What OpenAvalon provides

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

## Get the packages

[Use the OpenAvalon packages](use-openavalon.md) explains the package source, SDK version and XAML source generator.

## Report a problem

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Include the package version,
operating system and architecture, and a small program that reproduces the problem.
