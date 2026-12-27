# OpenDevelop, since 2026

## The restart

LeXtudio forked SharpDevelop on 3 July 2026. The first commit, by Lex Li on the same day, moved the first projects to .NET 11
and began to remove Windows Forms. The fork keeps the whole git history, so the work of the SharpDevelop team is still
visible in it.

The version numbers continue as well: the first release of OpenDevelop was 5.2, after SharpDevelop 5.1.

OpenDevelop continues SharpDevelop, not MonoDevelop. The MonoDevelop line goes on separately in dotdevelop; see
[MonoDevelop, a separate line](sharpdevelop.md#monodevelop-a-separate-line).

The difficulties of keeping that line alive began before the 2026 restart. Microsoft stopped updating its public MonoDevelop repository in 2020, and the community continued it as dotdevelop. Microsoft later announced the retirement of Visual Studio for Mac in 2023; support ended in 2024 ([Microsoft announcement](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Those were separate events, but they left developers who relied on that family of tools facing a shrinking path forward. Lex Li worked on dotdevelop before returning to the SharpDevelop codebase. Its [GTK modernization][gtk3] remained unfinished, and the Mono dependency also made it harder to update MSBuild. The debugger was another constraint: Microsoft restricted its vsdbg license to specified products, so in 2019 he connected Samsung’s open-source netcoredbg to MonoDevelop ([his account](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [license explanation](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop and Project Roma {#unodevelop-and-project-roma}

Two earlier experiments by LeXtudio used [Uno Platform](https://platform.uno) instead of WPF. When they began, there was no
open-source WPF for macOS and Linux:

- [Project Roma][roma] was an assembly browser and decompiler built on ILSpy and Uno Platform, for Windows and macOS. It was
  archived on 13 August 2026 and is marked as superseded by OpenDevelop. Its icon is now the icon of
  [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] was a port of SharpDevelop to Uno Platform, started in July 2026. It also used MIT-licensed code
  from MonoDevelop (T4 and the NuGet extensions) and from XAML Studio. It was archived on 30 August 2026.

Wiesław Šoltés announced LibreWPF on 4 July 2026 ([announcement][librewpf-announce]). With it, SharpDevelop's WPF user
interface could stay, so OpenDevelop moved SharpDevelop to LibreWPF, and for some weeks the two projects ran side by side.
UnoDevelop's [sync ledger][unosync] has the rule "Move UI-free services and contracts into OpenDevelop first, then link them
back into UnoDevelop". That is how the services that find and run unit tests with Microsoft.Testing.Platform came into
OpenDevelop, and other services without a user interface were shared the same way. That work stayed in OpenDevelop when
UnoDevelop ended.

## Becoming cross-platform

SharpDevelop was a Windows program, because WPF runs only there. OpenDevelop runs on macOS and Linux with
[LibreWPF](https://github.com/wieslawsoltes/LibreWPF) and [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms),
which bring WPF and Windows Forms to those systems; see [UI framework](../ui-framework/README.md).

LibreWPF and LibreWinForms are projects of Wiesław Šoltés. LibreWPF keeps the managed part of WPF, such as layout,
controls, binding and XAML, and replaces the Windows-only rendering with [ProGPU][progpu], which draws with WebGPU
([LibreWPF README][librewpf-arch]). The first versions had many faults that an IDE meets at once. In July 2026 Lex Li
reported, among others, submenus that did not open on macOS ([#1][lw1]), missing icons ([#12][lw12]), docking windows
([#26][lw26]) and window focus ([#43][lw43]). LeXtudio fixed such faults in its own branch and offered fixes upstream;
Wiesław Šoltés merged, for example, a line scaling fix in ProGPU on 12 August 2026 ([#86][pg86]) and font fallback for
Chinese, Japanese and Korean on macOS in LibreWPF on 11 October 2026 ([#262][lw262]). In August 2026 Lex Li started [OpenAvalon][openavalon] at LeXtudio. It coordinates the LibreWPF, LibreWinForms and ProGPU sources and publishes a version-aligned
OpenAvalon package set used by OpenDevelop. Changes in OpenAvalon's branch are not part of upstream LibreWPF.

Other parts were replaced by the tools that the .NET world uses today:

- Roslyn instead of NRefactory, to understand C# and Visual Basic;
- Microsoft.Testing.Platform instead of the old test runners;
- SharpDbg, through the Debug Adapter Protocol, instead of the old debugger;
- designers that run in their own processes, so that a fault in one does not stop the IDE.

MonoDevelop had also moved from NRefactory to Roslyn after Microsoft made Roslyn open source (Lex Li, *.NET 传奇*,
Lulu.com, ISBN 978-1-387-06142-6, chapter 16; in Chinese).

[SharpDbg][sharpdbg] is an open-source .NET debugger for Windows, macOS and Linux by Matt Parker, written entirely in C#. It
was started in December 2025 for his own IDE, SharpIDE, and shows variables with `DebuggerDisplay` and `DebuggerTypeProxy`.
OpenDevelop uses LeXtudio's [fork](https://github.com/lextudio/sharpdbg) with its own changes. The first change from
LeXtudio, which starts the program to debug, was merged into SharpDbg on 25 January 2026 ([#6][sd6]); Matt Parker
implemented several later ones on the main branch himself ([an example][sd65]).

SharpIDE and the original SharpDbg remain separate projects. In Lex Li's observation, SharpIDE moved more slowly, while the LeXtudio SharpDbg fork continued to add features for OpenDevelop, including mobile debugging and mixed managed/native debugging. Their maintainers choose their own priorities; the [upstream repository](https://github.com/MattParkerDev/sharpdbg) and the [fork](https://github.com/lextudio/sharpdbg) keep separate histories.

The decompiler is ILSpy's engine, the work of the ILSpy team, which started as part of the SharpDevelop team.

Some parts came from MonoDevelop, the project that had once started from SharpDevelop. The README names MonoDevelop and
Visual Studio for Mac among the projects that OpenDevelop builds on ([README][readme]), and the
[third-party notices][notices] name each package with its license. The Visual Studio editor API, which Xamarin had also brought to
Visual Studio for Mac (*.NET 传奇*, volume 1, chapter 16), is built from Microsoft's MIT-licensed sources; a
[technical note][editor-gap] lists what is still missing. The
docking windows use [AvalonDock][avalondock], which Adolfo Marinucci created, in a fork that is maintained separately.

## A broader open platform {#a-broader-open-platform}

Keeping the WPF workbench was only the start. OpenAvalon now publishes an `OpenAvalon.Sdk` and matching preview packages, and adds an opt-in XAML source generator. Its examples include a macOS ARM64 Native AOT application. The project records both the results and the features outside that AOT subset ([OpenAvalon README][openavalon]).

OpenDevelop reuses MonoDevelop work such as T4 components and builds on open Microsoft projects: Roslyn, the Visual Studio editor API, and the [.NET project system with CPS shims](https://github.com/lextudio/cps-shims). It connects debuggers using the Debug Adapter Protocol. Its optional [HTML language server](../manual/html-intellisense.md) comes from the VS Code family and is installed separately. These are distinct projects with their own authors, versions and licenses, not a claim that all of Visual Studio is open source. Together with the SharpDevelop workbench, they gave the project a much broader base than a port of the old IDE alone ([third-party notices][notices]; [editor API work][editor-gap]).

The work has moved beyond the desktop. As documented in December 2026, OpenDevelop has a [Chromium browser preview](../features/mobile-and-web.md), while builds of the IDE for iPad and Android tablets are under development. That is separate from using the desktop IDE to build and debug apps *for* iOS and Android ([mobile development](../features/mobile.md)). Development has also brought C# and XAML Hot Reload and [mixed managed/native debugging](../manual/debugging.md#native-code); the latter is documented for Windows x64 and disables Hot Reload in that mode. Developers tried mixed debugging with a debugger built from the same source, not yet with the one supplied with RC12. Hot Reload depends on the target and configuration; the browser preview does not support it. The tablet and browser paths have their own release and testing limits, recorded in the linked pages.

Lex Li also leads OpenAvalon’s evolution, maintaining the LibreWPF fork and coordinating releases alongside OpenDevelop. That makes it possible to change the IDE and its UI foundation together. For him, this is a choice about openness: developers should be able to inspect, adapt and maintain the layers on which their tools depend. In his view, that gives the OpenDevelop ecosystem more freedom and flexibility than relying on Avalonia’s commercial ecosystem. Avalonia itself is MIT-licensed, while its ecosystem includes commercial tools; individual products have their own licenses. OpenDevelop’s answer is to bring an open IDE, debugger and UI foundation together, while taking responsibility for their continuing maintenance.

The combination addresses a longstanding gap in the .NET ecosystem. Open-source components existed before OpenDevelop: Samsung's [netcoredbg](https://github.com/Samsung/netcoredbg) provided a .NET debugger, and projects such as MonoDevelop and dotdevelop carried the IDE line forward. But building and maintaining a complete, modern, cross-platform .NET IDE with an inspectable debugger and UI foundation remained difficult. Microsoft's debugger also had product-specific licensing restrictions ([licensing explanation](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)). SharpDbg and OpenDevelop build on that earlier work and help fill the gap together: one supplies a debugger that can evolve independently, the other brings it into an IDE alongside the editor, project system and designers.

Netcoredbg's pace also became a concern. In Lex Li's assessment its development had slowed; when the default-branch histories were checked in late 2026, the latest listed netcoredbg commit was dated 19 June, while SharpDbg's was dated 15 December ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Those dates describe public commits at that point, not the reasons for the difference or a declaration that either project has ended. The LeXtudio SharpDbg fork continued separately to support OpenDevelop.

That openness answers a practical need. A team that depends on an IDE needs more than a way to run it: when a platform changes or a defect blocks its work, it needs a path to understand the problem and keep the tool usable. With OpenDevelop and its open foundations, developers can inspect the code, propose a fix or maintain their own changes under the applicable licenses. The work still needs people and testing, and an upstream maintainer is not obliged to accept every contribution. But the ability to act is part of the tool's value, not an extra feature.

Visual Studio, Rider and C# Dev Kit have their own product terms; C# Dev Kit is separate from the open-source VS Code source and Microsoft's C# extension ([C# Dev Kit FAQ](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop exists because an openly maintainable .NET IDE, supported by an open debugger and UI foundation, remains a need across desktop, mobile and browser development.

## Releases

| Version | Date | Main changes |
|---|---|---|
| 5.2 | 13 August 2026 | macOS and Linux, Roslyn, the new test platform, ILSpy integration |
| 5.3 | 21 August 2026 | HTML, CSS, JavaScript and TypeScript; designers in their own processes; the Visual Studio editor API |
| 5.4 | 28 August 2026 | An SDK for add-ins; designers for MewUI and GTK 4 |
| 5.5 | 2 September 2026 | Experimental Windows builds |
| 5.6 | 17 October 2026 | Designer improvements, a better XAML parser for WPF |
| 5.7 | 30 October 2026 | An integrated terminal; Linux packages for x64 and ARM64 |
| 5.8 | 12 November 2026 | Launch profiles, debugging of Android and iOS apps, Device Manager, a new NuGet window |
| 5.9 | 15 November 2026 | Runs on .NET 11; later updates added Razor, `.editorconfig` and the OpenMono fonts |
| 6.0 | December 2026 (release candidates) | A new [extension API](../extensibility/README.md); the add-in API inherited from SharpDevelop is deprecated |

The [releases page](https://github.com/lextudio/OpenDevelop/releases) has the notes for every release.

6.0.0 RC10, on 25 December 2026, changed how OpenDevelop uses ILSpy: an assembly opens as a read-only project in the
**Projects** pad, and you can set breakpoints in the decompiled code ([release notes][rc10]). The release notes also list
its limits. It needs the .NET 11 runtime, and a .NET 10 project needs a .NET 10 SDK chosen in the options. On Linux "there
can be many issues". A project saved from a decompiled .NET Standard assembly may need changes by hand before it builds. In
RC10 the **Projects** pad lists the decompiled files directly below the assembly; namespaces, types and members came in RC11
([Read an assembly without its source](../manual/assemblies.md)). The README says that OpenDevelop "is not yet a complete replacement for Visual
Studio or Rider" ([README][readme]).

## People and tools {#people-and-tools}

Lex Li started OpenDevelop at LeXtudio, but most of what it runs on is the work of others: the SharpDevelop team, the
MonoDevelop and Visual Studio for Mac developers, the ILSpy team, Wiesław Šoltés for LibreWPF, LibreWinForms and ProGPU,
Matt Parker for SharpDbg, and the Roslyn team. Each project keeps its own license and its own maintainers.

The work uses AI coding tools. Development is supported by Anthropic through the Claude for Open Source program
([README][readme]), and some commits name Claude as a co-author, such as a ProGPU fix that made the rotated auto-hide tabs
of AvalonDock respond to clicks ([commit][pg-claude]). Such a line shows that a tool helped; it does not show who wrote each
line. The tools make it faster to read unfamiliar code and to try changes; people decide the direction, and review and test
the result.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
