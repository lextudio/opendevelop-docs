# OpenAvalon

[OpenAvalon](https://github.com/lextudio/openavalon) is the distribution of LibreWPF, LibreWinForms and ProGPU that
LeXtudio maintains. It continues development on the foundation laid by Wiesław Šoltés: Microsoft WPF’s upper layers driven
by ProGPU. That choice makes it possible to carry the WPF programming model across platforms, and is central to both
LibreWPF and OpenAvalon. OpenDevelop is built with OpenAvalon, and it is treated as part of OpenDevelop.

## OpenAvalon or the packages on nuget.org?

The packages on nuget.org come from the main projects. Their last release is `0.1.0-preview.69`, from October 2026.
LibreWPF and LibreWinForms have been quiet since then:

- the last changes on the default branches of [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) and
  [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) are from mid-October 2026;
- several recent pull requests to the three upstream projects remain open without a review;
- a [question about the roadmap](https://github.com/wieslawsoltes/LibreWPF/discussions/316) from 27 November has no answer.

The timing of another release on nuget.org is not known.

OpenAvalon builds on that work with significant changes to XAML compilation, trimming, NativeAOT, mobile hosts and
accessibility, described below. It also advances everyday desktop use:

- native Wayland windows on Linux, without requiring X11 in a Wayland session;
- docking windows that can be torn off and moved on X11 and Wayland;
- drag and drop out of a window on macOS, X11 and Wayland;
- the WPF Fluent theme across platforms, including the desktop, iOS and Android sample;
- input method composition in text boxes, including Chinese IME input;
- connecting WPF rich text and FlowDocument editing to the portable rendering and input paths;
- touch on Wayland.

Rich text support is still evolving: complex document layouts and platform coverage have limits. We also send fixes back to
[LibreWPF](https://github.com/wieslawsoltes/LibreWPF/pull/313),
[LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms/pull/202) and
[ProGPU](https://github.com/wieslawsoltes/ProGPU/pull/539). Some earlier contributions were merged, while these examples
remain open without a review. They reach the upstream projects when accepted.

Work on Fluent has also led to contributions to Microsoft WPF, including pull requests for
[touch scrolling](https://github.com/dotnet/wpf/pull/12211) and
[ComboBox touch layout](https://github.com/dotnet/wpf/pull/12212). These pull requests remain open.

So, for now, OpenAvalon is the better choice if you need these fixes. The packages on nuget.org are the simpler start,
because they need no GitHub token; [Your first LibreWPF program](first-program.md) uses them.

OpenAvalon is not published to nuget.org. The package names there belong to the main projects, and we do not want to
compete with them. There are no plans to publish it under other names for now, so it stays on GitHub Packages. If we find
that LibreWPF and LibreWinForms are no longer updated for a long time, we will consider publishing OpenAvalon publicly as
packages of its own.

We test our own work, such as OpenDevelop and the changes we send to libraries like AvalonDock, with OpenAvalon only. We do
not test it with older packages from nuget.org.

## How text is drawn

LibreWPF decides where each glyph goes. With the managed renderer, an application can ask the operating system to
draw the small, unrotated grayscale glyphs at those positions. OpenDevelop enables this by default on macOS
(Core Text) and Linux (FreeType, on both X11 and Wayland). Other LibreWPF applications can opt in with the
`ProGPU.Wpf.UseNativeGlyphRasterization` AppContext switch. Windows uses ClearType like WPF.

On Linux the renderer uses the system library `libfreetype.so.6`. It adjusts stroke weight and edge coverage according
to the text size in physical pixels. A font can therefore look different at 100% and 200% display scale. ProGPU
draws glyphs that the system provider cannot handle, including color glyphs. See
[Fonts, colors and themes](/manual/appearance#editor-font) to compare renderers in OpenDevelop.

## Features that are not in the main projects

These changes extend the architecture to new deployment targets and ways to use applications. They are preview work and
can still change or break.

| Feature | What it does | State |
|---|---|---|
| XAML source generator | Turns XAML into C# when you build. A wrong binding path becomes a build error if the XAML names its data type. | Works on request. The normal XAML compiler stays the default. |
| Trimming and NativeAOT | XSG reduces runtime reflection and enables a path to trimmed and native applications. NativeAOT publishes a native executable without a just-in-time compiler. | A macOS Apple silicon prototype works for a supported subset; Windows and Linux are planned. Not every WPF feature or application is ready. |
| F# | Uses the XAML source generator for F# projects. | Preview. C# expressions in XAML do not work. |
| Android and iOS | Runs the same XSG-compiled LibreWPF view on mobile, with layout, text and touch. | A sample host runs on the Android emulator and iOS simulator; it is not yet a packaged mobile window. |
| Accessibility | Connects WPF automation peers to native accessibility APIs, including macOS AppKit and mobile VoiceOver and TalkBack APIs. | The macOS bridge has an external-client audit; mobile bridges have contract checks. Real screen readers and devices are not yet qualified, and Linux is not covered. |

The OpenAvalon repository has the details:

- [README](https://github.com/lextudio/openavalon#readme): what each feature can do now;
- [samples](https://github.com/lextudio/openavalon/tree/main/samples): `XsgMixed`, `XsgNativeAot` and `XsgApp`;
- [Accessibility, NativeAOT and printing boundaries](https://github.com/lextudio/openavalon/blob/main/LibreWPF/docs/nativeaot-accessibility-printing.md): platform coverage and evidence;
- [Porting a WPF program to NativeAOT](https://github.com/lextudio/openavalon/blob/main/doc/nativeaot-wpf-app-porting.md): notes
  from a real program.

## Get the packages

The packages are on GitHub Packages, not on nuget.org, so a project needs a package source and a GitHub token first.
[Use the OpenAvalon packages](use-openavalon.md) has the steps, and also shows how to turn on the XAML source generator.

## Report a problem

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose), also when the problem has nothing
to do with the IDE. The OpenAvalon repository does not take issues. Name the package version, the operating system and its
architecture, and attach a small program that shows the problem.
