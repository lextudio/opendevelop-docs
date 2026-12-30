# iOS apps: build and run in the Simulator

This page walks through a small iOS app, from the template to the iOS Simulator, with the command line first and then with
**Debug** in OpenDevelop. It needs a Mac: the iOS tools use Xcode.

![The template app running in the iOS Simulator](images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## What you need first {#what-you-need-first}

- A Mac with **Xcode** installed and opened once, so that it has accepted its license and installed the simulators.
- The .NET **iOS workload**: `dotnet workload install ios`. Check with `dotnet workload list`.
- OpenDevelop does not need a signing identity or an Apple account for the Simulator. A real device does: see [Debug on an iPhone or iPad](#debug-on-an-iphone-or-ipad).

## Create and build the app {#create-and-build-the-app}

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

## Run it from OpenDevelop {#run-it-from-opendevelop}

1. Choose **File > Open** and pick `IosApp.csproj`. OpenDevelop makes an `IosApp.sln` next to it.
2. Under **Debug > iOS Simulator** the choices are **Automatic** and every simulator that `xcrun simctl` lists, each with its iOS
   version. The one that is booted has a dot. Pick one, or leave **Automatic**.
3. Choose **Debug > Run** (F5). The **Debug** output shows the build, then "Installing on iPhone 17 (iOS 27.2)...", and the
   app starts in the Simulator with the debugger attached.

**Be patient the first time.** With **Automatic**, OpenDevelop picked an iPhone 17 on iOS 27.2 that had never been booted. The install
step took about five minutes before the app appeared, and the **Debug** output showed nothing new meanwhile. A simulator that
had been booted before, and a second run, were much quicker: the build alone took seven seconds. If the wait worries you, boot the
simulator once yourself (`xcrun simctl boot ...` and `xcrun simctl bootstatus ... -b`) before the first run.

## Debug on an iPhone or iPad {#debug-on-an-iphone-or-ipad}

The app is not a process of your Mac there, so the debugger cannot attach to it from outside. OpenDevelop puts a small agent
(`SharpDbg.IosAgent`) into the app. The agent runs inside the app and talks to the IDE over the USB cable, or over Wi-Fi.

**What you need.**

- Everything above, and the device paired with the Mac. Connect it with a USB cable, or have it in the same network as the Mac.
- An Apple account with which Xcode is signed in. A free one is enough to try your app: see [Sign the app](#sign-the-app).

**Steps.**

1. Under **Debug > iOS Device**, or in the drop-down beside **Run** on the toolbar, the paired devices that `devicectl` knows
   are listed beside the simulators. A dot marks one that can be reached, by cable or over Wi-Fi. Choose your device. The choice is stored with the project.
   If the app has no valid provisioning profile for the device yet, OpenDevelop asks [how to sign it](#sign-the-app) when you press F5.
2. Press F5. OpenDevelop builds the app for `ios-arm64` with the agent inside, so that the iOS SDK signs both. It starts the app
   with `devicectl` and connects to the agent. With a cable plugged in, it uses the cable. The output of the app appears in the **Debug** pad.
3. Set breakpoints, step, and look at variables. **Debug > Stop process** ends the app on the device.

**Good to know.**

- **iOS ends an app that takes about 20 seconds to start,** and time at a breakpoint counts. When I stopped in `FinishedLaunching`
  for longer than that, the app was gone and the debug session ended. After the start there is no such limit: I held the app at a
  breakpoint in a timer for 40 seconds and it went on.
- **Automatic** always means a simulator. A device that you chose and that is not connected is an error. OpenDevelop never
  picks another one for you.
- The app waits up to 15 seconds for the IDE to connect, because iOS ends an app that takes too long to start.
- Over Wi-Fi the debugger uses the encrypted tunnel that macOS keeps between the Mac and a paired device. The debug port is not open to
  others in the network.
- Attaching to an app that already runs on the device is not supported.
- If F5 right after you open the solution fails with `NETSDK1047`, press it again. It happened to me once.

**What works, and what does not.** I tried this on an iPad Pro (10.5-inch) with iOS 17.7 over USB, from a Mac with Apple silicon and
Xcode 27.2, on a development build.

| Works | Does not work on a device |
|---|---|
| Breakpoints, also one that you add while the app runs, function breakpoints, and a log message on a breakpoint | A new value in the **Local variables** window |
| Step over, into and out, and **Break** | Setting the next statement |
| Local variables, the members of an object, Autos, and values in the editor | Memory, Registers and Disassembly |
| Evaluating an expression, also one that calls a method or assigns a value, such as `count = 5` | |
| Call stack, threads, parallel stacks and loaded modules | |
| Stopping at a handled exception, with its type and message on a card | |
| The output of the app, **Run without debugger**, and starting over an app that already runs | |
| **Restart**, which builds the project and starts the app again. It took 100 seconds | |

**Over Wi-Fi** these were tested on one iPad with iOS 17.7: start, a breakpoint, local variables, a log message on a breakpoint, **Restart** and
**Stop process**.

**Not tried:** an iPhone, newer versions of iOS, the Release configuration, conditions on breakpoints, and a device that is not connected.

## Sign the app {#sign-the-app}

Apple lets an app run on a device only when a team has signed it. The teams come from the accounts in Xcode, because Apple lets only Xcode sign in to an Apple account.

**Tools > Options > Tools > iOS Signing** lists the teams of Xcode. If yours is not there, click the button **Sign In with Xcode** beside **Teams**. The window leads you
through the sign-in, and finishes when Xcode has a new team. You enter the password in Xcode; OpenDevelop does not see it. To remove a team, sign out in Xcode.

| Account | Good to know |
|---|---|
| Free | A profile is valid for 7 days, and at most 3 such apps can be on a device |
| A team of the Apple Developer Program (paid) | OpenDevelop also creates a development certificate and registers the device, when they are missing |

When you start an app that has no valid profile for the device, the window **Sign for an iOS Device** opens:

1. Choose the team.
2. Check the **Application ID**, such as `com.example.app`. It must not belong to another team.
3. Choose **Create and Continue**.

This creates the application ID and a development profile in your Apple account. **Use a Simulator** starts the app there this time instead.

- With **Renew automatically when it expires**, OpenDevelop makes a new profile at the next start after the old one has expired. To stop it from making profiles,
  choose **Only use existing ones** under **Provisioning profiles** in the options.
- OpenDevelop keeps the team and the application ID in your own settings of the project, not in the project file.
- A project that names its own `CodesignKey` or `CodesignProvision` is left as it is.
- A key of App Store Connect is not needed here. It is only for [Mac applications](publishing.md#macos).

The sign-in with Xcode was tried on a Mac. The developers also had a profile made for an app that then ran on an iPad. They did that with a command, not with
F5 and the window **Sign for an iOS Device**, which was not tried.

## What was tried {#what-was-tried}

On macOS (Apple silicon) with Xcode 27.2, the iOS workload 27.2, OpenDevelop 6.0 and the template above: the command-line build, install and
launch on an iOS 26.5 simulator; and **Debug > Run** in the IDE, which built, installed on an iOS 27.2 simulator and
reached "debugging" with the app running. **Not tried:** breakpoints in an iOS app in the Simulator, Hot Reload, release builds and the App Store, an Intel Mac, MAUI iOS apps (see [Designers](designers.md) for the MAUI designer).
