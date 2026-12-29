<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Your first mobile app

Set up the tools for Android or iOS, then build, run and debug an app.

This is the walkthrough **Your first mobile app** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Install the .NET workload {#workload}

Open the Terminal pad and run this line for Android:

```bash
dotnet workload install android
```

For iOS you need a Mac and this line:

```bash
dotnet workload install ios
```

If the command asks for administrator rights, put sudo before it on macOS and Linux, or run it as an administrator on Windows.

## 2. Install the tools of the platform {#tools}

Android: install a JDK 17. Then choose Tools > Android SDK Manager, check the newest platform, and Platform-Tools, Build-Tools and Emulator on the Tools tab, and press Apply Changes.

iOS: install Xcode from the App Store and open it once.

## 3. Prepare a device {#device}

Open the Device Manager, create an Android emulator or an iOS simulator and start it. The first start takes a few minutes.

Button in the IDE: **Device Manager**

## 4. Create the app {#create}

Choose File > New > Solution, then Android Application or iOS Application. Enter a name and create the solution.

## 5. Choose where it runs {#target}

The list beside the Run button on the toolbar has the devices, emulators and simulators. Automatic takes one that is ready.

## 6. Run the app {#run}

Press F5. OpenDevelop builds the app, installs it on the device and starts it. The first time takes a few minutes; the Output pad shows how far it is.

## 7. Stop at a breakpoint {#breakpoint}

Set a breakpoint in MainActivity.cs, in the method OnCreate, or for iOS in AppDelegate.cs, in the method FinishedLaunching. Press F5 again. The debugger works as with a program on this computer.

## 8. Change the app {#change}

Search the project for "Hello, Android!" or "Hello, iOS!", write a text of your own and press F5.

## 9. Run it on your own phone {#phone}

Android: turn on USB debugging in the developer options of the phone and connect it.

iOS: pair the iPhone or iPad with the Mac. The project also needs a signing identity and a provisioning profile.

The phone then appears in the list beside the Run button.

[More about iOS devices](../ios-apps.md)

## Read more {#read-more}

- [Android apps: build and run in the emulator](../android-apps.md)
- [Android SDK and emulators](../android.md)
