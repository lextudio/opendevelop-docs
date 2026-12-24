# OpenDevelop, since 2026

## The restart

LeXtudio forked SharpDevelop on 3 July 2026. The first commit, by Lex Li on the same day, moved the first projects to .NET 11
and began to remove Windows Forms. The fork keeps the whole git history, so the work of the SharpDevelop team is still
visible in it.

The version numbers continue as well: the first release of OpenDevelop was 5.2, after SharpDevelop 5.1.

## Becoming cross-platform

SharpDevelop was a Windows program, because WPF runs only there. OpenDevelop runs on macOS and Linux with
[LibreWPF](https://github.com/wieslawsoltes/LibreWPF) and [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms),
which bring WPF and Windows Forms to those systems; see [UI framework](../ui-framework/README.md).

Other parts were replaced by the tools that the .NET world uses today:

- Roslyn instead of NRefactory, to understand C# and Visual Basic;
- Microsoft.Testing.Platform instead of the old test runners;
- SharpDbg, through the Debug Adapter Protocol, instead of the old debugger;
- designers that run in their own processes, so that a fault in one does not stop the IDE.

Some parts came from MonoDevelop, the project that had once started from SharpDevelop.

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
