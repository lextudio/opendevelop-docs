# iOS apps: build and run in the Simulator

This page walks through a small iOS app, from the template to the iOS Simulator, with the command line first and then with
**Debug** in OpenDevelop. It needs a Mac: the iOS tools use Xcode.

![The template app running in the iOS Simulator](images/ios-hello.png)

## What you need first

- A Mac with **Xcode** installed and opened once, so that it has accepted its license and installed the simulators.
- The .NET **iOS workload**: `dotnet workload install ios`. Check with `dotnet workload list`.
- OpenDevelop does not need a signing identity or an Apple account for the Simulator. A real device does: see [Debug on an iPhone or iPad](#debug-on-an-iphone-or-ipad).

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

## Debug on an iPhone or iPad {#debug-on-an-iphone-or-ipad}

::: warning Not in a release yet
This is in the development version of OpenDevelop, after 6.0.0 RC8. The debugger's agent for devices is published, but the
version that OpenDevelop takes was still empty on 22 December 2026. Until it is set, a build ships without the agent, and on a
device only **Debug > Run without debugger** works. I tested with that version set on my own copy, as the last paragraph of this
section says.
:::

The app is not a process of your Mac there, so the debugger cannot attach to it from outside. OpenDevelop puts a small agent
(`SharpDbg.IosAgent`) into the app. The agent runs inside the app and talks to the IDE over the USB cable.

**What you need.**

- Everything above, and the device paired with the Mac, connected with a USB cable.
- A working signing setup in the project: a developer identity and a provisioning profile that covers the app's bundle ID. If the
  device never ran an app of yours, run it once from Xcode, which makes the profile. OpenDevelop handles no certificate.

**Steps.**

1. Under **Debug > iOS Device**, or in the launch-target list on the toolbar if the project has several target frameworks, the paired devices that `devicectl` knows are listed
   beside the simulators. A dot marks a connected one. Choose your device. The choice is stored with the project.
2. Press F5. OpenDevelop builds the app for `ios-arm64` with the agent inside, so that the iOS SDK signs both. It starts the app
   with `devicectl` and connects to the agent over USB. The output of the app appears in the **Debug** pad.
3. Set breakpoints, step, and look at variables. **Debug > Stop process** ends the app on the device.

**Good to know.**

- **iOS ends an app that takes about 20 seconds to start,** and time at a breakpoint counts. When I stopped in `FinishedLaunching`
  for longer than that, the app was gone and the debug session ended. After the start there is no such limit: I held the app at a
  breakpoint in a timer for 40 seconds and it went on.
- **Automatic** always means a simulator. A device that you chose and that is not connected is an error. OpenDevelop never
  picks another one for you.
- The app waits up to 15 seconds for the IDE to connect, because iOS ends an app that takes too long to start.
- A connection over Wi-Fi is not supported. F5 tells you before it builds. Starting without debugging works.
- Attaching to an app that already runs on the device is not supported.
- If F5 right after you open the solution fails with `NETSDK1047`, press it again. It happened to me once.
- **The editor can show errors that are not real,** such as `UIApplication` not found, in a project that builds and runs. It does not
  see the implicit usings of iOS. An explicit `using UIKit;` or `using Foundation;` in the file removes them.

**What works, and what does not.** I tried this on an iPad Pro (10.5-inch) with iOS 17.7 over USB, from a Mac with Apple silicon and
Xcode 27.2, on a development build with the agent version set locally.

| Works | Does not work on a device |
|---|---|
| Breakpoints, also one that you add while the app runs, and function breakpoints | A log message on a breakpoint: the app stops there instead |
| Step over, into and out, and **Break** | **Restart** does nothing. Stop, and press F5 |
| Local variables, the members of an object, Autos, and values in the editor | A new value in the **Local variables** window |
| Evaluating an expression, also one that calls a method or assigns a value, such as `count = 5` | Setting the next statement |
| Call stack, threads, parallel stacks and loaded modules | Memory, Registers and Disassembly |
| Stopping at a handled exception | The type and message on the exception card. `$exception` in the **Local variables** window has them |
| The output of the app, **Run without debugger**, and starting over an app that already runs | |

**Not tried:** an iPhone, newer versions of iOS, the Release configuration, conditions on breakpoints, Wi-Fi, and a device that is not connected.

## What was tried

On macOS (Apple silicon) with Xcode 27.2, the iOS workload 27.2, OpenDevelop 6.0 and the template above: the command-line build, install and
launch on an iOS 26.5 simulator; and **Debug > Start Debugging** in the IDE, which built, installed on an iOS 27.2 simulator and
reached "debugging" with the app running. **Not tried:** breakpoints in an iOS app in the Simulator, Hot Reload, making a signing identity or profile, release builds and the App Store, an Intel Mac, MAUI iOS apps (see [Designers](designers.md) for the MAUI designer).
