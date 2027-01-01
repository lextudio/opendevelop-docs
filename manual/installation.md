---
description: Download and install OpenDevelop on Windows, macOS or Ubuntu, and choose the .NET runtime and SDK that it needs.
---

# Installing OpenDevelop

To try OpenDevelop without installing anything, open the [web version](web.md) in Chrome or Edge. It is a preview and
not as stable as the version that you install.

## What you need {#what-you-need}

- A computer with Windows, macOS or Ubuntu. See [Supported systems](#supported-systems). Versions for [Android tablets](../features/mobile-and-web.md#on-an-android-tablet) and [iPad](../features/mobile-and-web.md#on-the-ipad) are coming soon.
- The [.NET 11 runtime](https://dotnet.microsoft.com/download/dotnet/11.0), which runs OpenDevelop itself.
- A .NET SDK, which builds your projects. The SDK installer includes the matching runtime, so the .NET 11 SDK covers both.
  New projects target .NET 10 if its runtime is installed too, and otherwise the newest version that you have.
- For projects that you already have: they have to be [SDK-style](projects.md#sdk-style). Older project files are not supported.

## Supported systems {#supported-systems}

| System | Processor | Support |
|---|---|---|
| Windows | x64, ARM64 | Official |
| macOS | Apple silicon | Official |
| Ubuntu 26.04 or newer | x64, ARM64 | Official |
| Other Linux distributions | x64, ARM64 | Best effort |

**Official** means that we build and test OpenDevelop for this system, and work on the faults that occur there.

**Best effort** means that OpenDevelop may run there, but we do not test it. The distribution needs glibc 2.43 or newer. You can
report a fault, but we do not promise a repair. If the fault also occurs on Ubuntu, say so in the report.

What this manual says about the IDE on Linux applies to Ubuntu.

## Download and start {#download-and-start}

Download the file for your system from the [releases page](https://github.com/lextudio/OpenDevelop/releases), and read the
known issues in the release notes.

**Windows.** Extract `OpenDevelop-win.7z`. Windows 11 opens `.7z` files itself; older versions need 7-Zip. Run
`OpenDevelop.exe`, or `OpenDevelopARM64.exe` on an ARM64 machine.

The releases also have `OpenDevelop-setup.exe` for Windows 11. It downloads
OpenDevelop, asks for a folder and installs it there. It takes the latest release. A folder in your user profile needs no administrator rights. The setup does not install .NET: it warns
when the runtime is missing. See
[Launching OpenDevelop on Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) if the IDE does not start.

**macOS.** Open `OpenDevelop-macos.dmg` and copy OpenDevelop to the Applications folder. The first time, macOS asks
whether to open a program from the internet: choose **Open**. OpenDevelop is signed from 6.0.0 on, and Apple has checked it.

If macOS refuses to open an older version, remove the quarantine mark and start it again:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu and other Linux distributions.** Extract `OpenDevelop-linux-x64.tar.xz` or `OpenDevelop-linux-arm64.tar.xz` and run the `OpenDevelop` file inside.
If it does not start, see [Launching OpenDevelop on Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) for
the libraries it needs.

From 6.0.1, the `OpenDevelop` start script also finds a .NET SDK that is not on your `PATH`, for example in `~/.dotnet`. If it finds no
.NET 11 runtime, it says what to install.

The dialogs that open or save files and folders use `zenity` or `kdialog`. If neither is installed, no such dialog appears.
On Ubuntu, install one with `sudo apt install zenity`.

## Choose the .NET SDK {#choose-the-net-sdk}

OpenDevelop compiles, debugs and tests your projects with the SDK selected in **Tools > Options > General > .NET SDK**. The
default is the SDK that is installed for the whole system.

The page lists the SDKs that OpenDevelop finds, up to .NET SDK 11. To use another one, such as a newer SDK or one that you
extracted to a folder, choose **Add Custom Path...**.

### Build Tools on Windows {#build-tools}

On Windows, the same page has the group **Build Tools**. It says which program builds your .NET projects:

- **Build .NET projects with the .NET CLI**, the default.
- **Build .NET projects with the MSBuild of Visual Studio**. Restore, Build, Rebuild, Clean and Publish then run with that
  program, with the SDK that you chose above. Publish has not been tried with this choice.

Below that, you choose the Visual Studio or Build Tools to use: **Automatic**, which takes the newest one, one from the list,
or a folder that you select. [C++ projects](cpp-projects.md), and projects that refer to one, always need it, whatever you
chose above. If the one that you selected is no longer there, you get a message. OpenDevelop does not take another one instead.
A change applies at once, without a restart.

With MSBuild, note the following:

- F# projects need the F# compiler, which you add with the Visual Studio Installer. Without it, use the .NET CLI.
- If the Visual Studio is too old for the selected SDK, OpenDevelop takes the newest older SDK in the same folder that this
  Visual Studio can use and that is new enough for your projects. If there is none, or if `global.json` fixes the SDK, a
  message says so. This case has not been tried.
- A project that uses OpenAvalon needs the OpenAvalon version that comes with OpenDevelop 6.0.1, or a later one. Older
  versions do not build with MSBuild.
- A project with resources in a second language can stop with `MSB3086`. See [Troubleshooting](troubleshooting.md#al-exe).

## Updates {#updates}

**Help > Check for Updates** looks for a newer release. To update, download the new version and replace the old one. Your
settings are kept in a folder of your user account, not in the program folder.

::: tip If you have a release candidate of 6.0.0
**Check for Updates** offers the newest version in RC9 and later. In RC8 and older, it says that you have the latest version: download the newest one
from the [releases page](https://github.com/lextudio/OpenDevelop/releases) yourself.
:::

If you installed OpenDevelop on Windows with `OpenDevelop-setup.exe`, run it again to update. You can remove OpenDevelop in
**Settings > Apps** of Windows.

## Language of the IDE {#language-of-the-ide}

Choose the language of the menus and windows in **Tools > Options > General > UI Language**. Besides English there are 21:
Chinese (Simplified and Traditional), Czech, Dutch, Finnish, French, German, Hungarian, Italian, Japanese, Korean, Norwegian,
Polish, Portuguese (Portugal and Brazil), Romanian, Russian, Spanish (Spain and Mexico), Swedish and Turkish.

From OpenDevelop 6.0.2, you can also use the language button at the right end of the menu row, left of **Sign In** or of your
GitHub account. It lists the languages by their own names, with a check mark at the current one, and your choice applies at
once. The button is for the mouse. With the keyboard, use the option page.

Many texts are AI translations that no
native speaker has read yet. Tell us what is wrong in the
[issue of your language](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Next: [Your first project](first-project.md).
