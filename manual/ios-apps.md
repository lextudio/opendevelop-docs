# iOS apps: build and run in the Simulator

This page walks through a small iOS app, from the template to the iOS Simulator, with the command line first and then with
**Debug** in OpenDevelop. It needs a Mac: the iOS tools use Xcode.

![The template app running in the iOS Simulator](images/ios-hello.png)

## What you need first

- A Mac with **Xcode** installed and opened once, so that it has accepted its license and installed the simulators.
- The .NET **iOS workload**: `dotnet workload install ios`. Check with `dotnet workload list`.
- OpenDevelop does not need a signing identity or an Apple account for the Simulator. A real device does, and is not covered here.

## Create and build the app

In a terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

The first build took about a minute. It printed one warning, that the Xamarin settings file `Settings.plist` is deprecated; the build
still succeeded. The app is in `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. On an Intel Mac use `iossimulator-x64`.

To put it on a Simulator by hand:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

The app showed "Hello, iOS!".

## Run it from OpenDevelop

1. Choose **File > Open** and pick `IosApp.csproj`. OpenDevelop makes an `IosApp.sln` next to it.
2. Under **Debug > iOS Simulator** the choices are **Automatic** and every simulator that `xcrun simctl` lists, each with its iOS
   version. The one that is booted has a dot. Pick one, or leave **Automatic**.
3. Choose **Debug > Start Debugging** (F5). The **Debug** output shows the build, then "Installing on iPhone 17 (iOS 27.2)...", and the
   app starts in the Simulator with the debugger attached.

**Be patient the first time.** With **Automatic**, OpenDevelop picked an iPhone 17 on iOS 27.2 that had never been booted. The install
step took about five minutes before the app appeared, and the **Debug** output showed nothing new meanwhile. A simulator that
had been booted before, and a second run, were much quicker: the build alone took seven seconds. If the wait worries you, boot the
simulator once yourself (`xcrun simctl boot ...` and `xcrun simctl bootstatus ... -b`) before the first run.

## What was tried

On macOS (Apple silicon) with Xcode 27.2, the iOS workload 27.2, OpenDevelop 6.0 and the template above: the command-line build, install and
launch on an iOS 26.5 simulator; and **Debug > Start Debugging** in the IDE, which built, installed on an iOS 27.2 simulator and
reached "debugging" with the app running. **Not tried:** breakpoints in an iOS app, Hot Reload, real devices, signing and
provisioning, release builds and the App Store, an Intel Mac, MAUI iOS apps (see [Designers](designers.md) for the MAUI designer).
