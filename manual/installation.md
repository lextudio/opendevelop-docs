---
description: Download and install OpenDevelop on Windows, macOS or Linux, and choose the .NET runtime and SDK that it needs.
---

# Installing OpenDevelop

To try OpenDevelop without installing anything, open the [web version](web.md) in Chrome or Edge. It is a preview and
not as stable as the version that you install.

## What you need

- Windows on x64 or ARM64, macOS on Apple silicon, or Linux on x64 or ARM64. The Linux builds need glibc 2.43 or newer, as in
  Ubuntu 26.04. Versions for [Android tablets](../features/mobile-and-web.md#on-an-android-tablet) and [iPad](../features/mobile-and-web.md#on-the-ipad) are coming soon.
- The [.NET 11 runtime](https://dotnet.microsoft.com/download/dotnet/11.0), which runs OpenDevelop itself.
- A .NET SDK, which builds your projects. The SDK installer includes the matching runtime, so the .NET 11 SDK covers both.
  New projects target .NET 10 if its runtime is installed too, and otherwise the newest version that you have. Up to 6.0.0 RC8, they
  can target .NET 10 without its runtime, and then do not start.
- For projects that you already have: they have to be [SDK-style](projects.md#sdk-style). Older project files are not supported.

## Download and start

Download the file for your system from the [releases page](https://github.com/lextudio/OpenDevelop/releases), and read the
known issues in the release notes.

**Windows.** Extract `OpenDevelop-win.7z`. Windows 11 opens `.7z` files itself; older versions need 7-Zip. Run
`OpenDevelop.exe`, or `OpenDevelopARM64.exe` on an ARM64 machine.

From 6.0.0 RC5, the releases also have `OpenDevelop-setup.exe` for Windows 11. It downloads
OpenDevelop, asks for a folder and installs it there. It takes the latest release. From RC8 this can be a release candidate, so you
do not need the box for pre-releases. A folder in your user profile needs no administrator rights. The setup does not install .NET: it warns
when the runtime is missing. See
[Launching OpenDevelop on Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) if the IDE does not start.

**macOS.** Open `OpenDevelop-macos.dmg` and copy OpenDevelop to the Applications folder. If macOS refuses to open it, remove
the quarantine mark and start it again:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Linux.** Extract `OpenDevelop-linux-x64.tar.xz` or `OpenDevelop-linux-arm64.tar.xz` and run the `OpenDevelop` file inside.
If it does not start, see [Launching OpenDevelop on Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) for
the libraries it needs.

The dialogs that open or save files and folders use `zenity` or `kdialog`. If neither is installed, no such dialog appears.
On Ubuntu, install one with `sudo apt install zenity`.

## Choose the .NET SDK

OpenDevelop compiles, debugs and tests your projects with the SDK selected in **Tools > Options > General > .NET SDK**. The
default is the SDK that is installed for the whole system.

The page lists the SDKs that OpenDevelop finds, up to .NET SDK 11. To use another one, such as a newer SDK or one that you
extracted to a folder, choose **Add Custom Path...**.

## Updates

**Help > Check for Updates** looks for a newer release. To update, download the new version and replace the old one. Your
settings are kept in a folder of your user account, not in the program folder.

::: warning RC8 and older do not tell you about RC9
Up to 6.0.0 RC8, the check ignores the "rc" part of a version, so a release candidate says that you have the latest version. Download the new version
from the [releases page](https://github.com/lextudio/OpenDevelop/releases) once. From RC9, the check knows the next release candidate and the final 6.0.0.
:::

If you installed OpenDevelop on Windows with `OpenDevelop-setup.exe`, run it again to update. You can remove OpenDevelop in
**Settings > Apps** of Windows.

## Language of the IDE

Choose the language of the menus and windows in **Tools > Options > General > UI Language**. Besides English there are 20:
Chinese (Simplified and Traditional), Czech, Dutch, Finnish, French, German, Hungarian, Italian, Japanese, Korean, Norwegian,
Polish, Portuguese (Portugal and Brazil), Russian, Spanish (Spain and Mexico), Swedish and Turkish.

In 6.0.0 RC5 all of them are complete; older versions show part of the texts in English. Many texts are AI translations that no
native speaker has read yet. Tell us what is wrong in the
[issue of your language](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Next: [Your first project](first-project.md).
