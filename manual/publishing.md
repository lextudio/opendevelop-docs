# Publish a program

When your program is ready for others, OpenDevelop can make what they install: a disk image for macOS, a package for Windows or Linux, an Android app, or a
folder for a web server.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an OpenAvalon app](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## What you can make {#formats}

| Result | For | Made on |
|---|---|---|
| Disk image (`.dmg`) or application (`.app`, also as `.zip`) | macOS | macOS |
| Package (`.msix`) | Windows, and the Microsoft Store | Windows |
| Package (`.deb`) | Debian and Ubuntu | Linux or macOS |
| Bundle (`.aab`) or file for direct installation (`.apk`) | Android, and Google Play | Any system |
| Folder for a web server | Browsers | Any system |

The command is there for programs that use OpenAvalon, for Uno Platform programs for desktops, and for Android and browser projects. The packages for Windows and
Linux need `OpenAvalon.Sdk` 12.0.0-preview.236 or newer.

Other programs with windows get only the formats for macOS, and only if they target a plain framework such as `net10.0`. A project for Microsoft's WPF or Windows
Forms, with a target such as `net10.0-windows`, does not have the command: use `dotnet publish` in the [Terminal](terminal.md). An ASP.NET Core project has
[**Publish to Folder...**](web-projects.md#publish).

## Publish {#publish}

1. In the **Projects** pad, right-click the project and choose **Publish…**.
2. **What to make:** choose the result. What cannot be made on your computer is grey, with the reason.
3. **About the application:** enter the name, the application ID, such as `com.example.notes`, and the version. For a `.deb`, also enter the
   **Maintainer**, as `Name <name@example.com>`. Everybody who gets the package can read it. These values are saved in the project file.
4. **Options:** choose the processor and [the signature](#signing). These choices are yours and do not change the project.
5. Choose the **Folder for the result**, and start. An older result in that folder is kept.
6. The last page lists the steps, with a tick and the time of each. When it is done, **Show in Folder** opens the folder.

If it fails, the **Output** pad shows why.

The last page also shows the command: it is one `dotnet publish` with properties. Copy it to do the same in a script or in CI. Passwords are not in it.

On macOS, **Customize…** makes files in the project, such as `Platforms/macOS/Info.plist`, in which you can add more information. They are used from then on.

## Do you need a signature? {#signing}

A signature tells the system who made the program. For a first test, you can do without one of your own:

| For | Without your own signature | With it |
|---|---|---|
| macOS | macOS blocks the download at first. Users allow it in **System Settings > Privacy & Security** | It opens normally, after Apple has checked it |
| Windows | The Microsoft Store takes the package and signs it itself. Outside the Store, Windows does not install it | Windows installs it where the certificate is trusted |
| Linux | A `.deb` is not signed | |
| Android | A key for tests, for trials only | Google Play takes it |

Keys and certificates belong to you and not to the project. They are in **Tools > Options > Tools**, on a page for each kind. Passwords are kept in the store for
secrets of your system. A Linux computer without such a store asks for the password each time.

### macOS {#macos}

You need a paid membership in the Apple Developer Program and a key of App Store Connect. Choose **Add Team** beside **Signature**, and follow the steps. The key needs
the access **Admin**, and Apple offers its file only once, so keep it in a safe place. OpenDevelop keeps it in the keychain of the Mac. This is not the sign-in with Xcode
that [iOS apps](ios-apps.md#sign-the-app) use.

If your Mac has no certificate **Developer ID Application** yet, OpenDevelop leads you through the request. Then it signs the program, sends it to Apple for the
check, and attaches the answer to the result.

The steps on the last page are signing, making the disk image, sending it to Apple, waiting for Apple's check, and attaching the answer. While it signs, it counts
the files, such as "60 / 87". Apple's check usually takes a few minutes, sometimes longer.

- If macOS asks for the password of your keychain, select **Always Allow**. Otherwise it asks again for each file.
- macOS cannot sign an application that has a folder with a dot in its name beside the program, in `Contents/MacOS`. OpenDevelop says so at the start. Such folders belong in
  `Contents/Resources`.

For an application that you have already built, use **Tools > Sign Mac Application…**. It works on a copy and does not change the application itself.

### Windows {#windows}

**Windows Signing** lists your certificates for code signing. If the key is on a signing token, a window of the token may ask for its PIN.

**Create Certificate for Tests…** makes a certificate that is valid for one year. OpenDevelop keeps it in a file, not in the certificate store of Windows. Windows
installs a package signed with it only on computers where the certificate is trusted: choose **Save Certificate…**, take the file there and trust it yourself.
OpenDevelop does not do that.

For the Microsoft Store, choose **Not signed, for the Microsoft Store**, and enter the **Publisher** that Partner Center shows.

### Android {#android}

**Android Signing** has your keys. **Add Android Key…** makes a new one or takes one from a file.

::: warning Keep a copy of the key
Every update of an app needs the same key as before. If you lose the key or its password, you may not be able to update the app. Use **Save a Copy…**.
:::

Removing a key from the list does not delete its file.

## What was tried {#what-was-tried}

The developers tried these before the release of 6.0.0:

| Result | What was tried |
|---|---|
| `.msix` | Made with the wizard on Windows x64, not signed. The program in it starts; the package was not installed |
| `.deb` | Made with the wizard on Ubuntu 26.04 on ARM64, and its content checked. The program starts. Installing it with `apt` was not tried |
| `.app` and `.zip` | Made on macOS with the same command, without a certificate. The program was not started |
| `.apk` | Signed with a key that OpenDevelop made, and checked with Google's `apksigner`. Not installed |
| `.dmg`, `.aab`, folder for a web server | Not tried |
| Pages for Android and Windows keys | Adding, saving and removing an Android key, on Windows and Ubuntu |

Signing with a real certificate of Apple's was tried once in **Sign Mac Application**. The certificate worked, but macOS refused the application, because it had a folder
with a dot in its name beside the program. Apple's check was not tried from this window or from **Publish…**.
