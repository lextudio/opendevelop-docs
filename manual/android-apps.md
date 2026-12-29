# Android apps: build and run in the emulator

This page walks through a small Android app, from the template to an Android emulator, with the command line first and then with
**Debug** in OpenDevelop. For installing the Android SDK and creating emulators, see [Android SDK and emulators](android.md).

![The template app running in the Android emulator](images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## What you need first {#what-you-need-first}

- The .NET **Android workload**: `dotnet workload install android`.
- The Android SDK (see [Android SDK and emulators](android.md)) with the platform the template targets, and an emulator (AVD).
- A **JDK 17**. The build tools reject some other versions; the machine used here had JDK 8, 11, 17 and 25 installed, and 17 was used.

## Create and build the app {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**This failed at first** with `error XA5207: Could not find android.jar for API level 37.0`. The template targets the newest API level, and
the build looked for the SDK in `~/Library/Developer/Xamarin/android-sdk-macosx`, not in `~/Library/Android/sdk` where Android Studio
and OpenDevelop's SDK Manager put it. The IDE's own builds find that folder (see
[Which Android SDK is used](android.md#which-android-sdk-is-used)); on the command line, either install the platform the
message names, or tell the build where the SDK is:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

That build took about a minute and made `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` makes the APK
installable with plain `adb install`; without it a Debug build expects the IDE's fast deployment.

Start an emulator (**Tools > Device Manager...** or `emulator -avd NAME`; add `-no-window` for one without a window), then:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

The activity name has a generated hash; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` prints yours. The app
showed "Hello, Android!".

## Run it from OpenDevelop {#run-it-from-opendevelop}

1. Choose **File > Open** and pick `AndroidApp.csproj`; OpenDevelop makes an `AndroidApp.sln` next to it.
2. Start the emulator. The device choice for the project offers **Automatic** and each connected device or emulator (here `emulator-5554`).
3. Choose **Debug > Start Debugging** (F5). The **Debug** output said "Connecting to Android debug adapter..." and then "Connected to Android debug
   adapter", about a minute after the start, and the app was running in the emulator.

## What was tried {#what-was-tried}

On macOS (Apple silicon) with the Android workload 37.2, an arm64 Android 15 emulator and OpenDevelop 6.0: the command-line build, install and
launch, and **Debug > Start Debugging**, which connected the debug adapter and ran the app. The IDE run happened after the command-line
build above, so the **Debug** pane showed no build output; whether the IDE builds with the same SDK setting by itself was **not** checked.
**Not tried:** breakpoints in an Android app, Hot Reload, real devices, release builds and signing, Windows and Linux, MAUI Android apps.
