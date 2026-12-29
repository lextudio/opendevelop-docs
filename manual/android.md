# Android SDK and emulators

Two windows of OpenDevelop deal with Android tools: the **Android SDK Manager** installs and removes the parts of the Android SDK, and
the **Device Manager** lists the devices that the designers can target, including Android emulators. Both start the
command-line tools of the Android SDK (`sdkmanager`, `avdmanager`) and show what they report.

These windows were tried on macOS (Apple silicon) with an Android SDK that was already installed in `~/Library/Android/sdk`, and with
OpenDevelop 5.9.8 and a test version of 6.0.0, as noted below. Windows and Linux were not tried.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Open the windows {#open-the-windows}

Both entries are in the **Tools** menu: **Android SDK Manager...** and **Device Manager...**.

## Which Android SDK is used {#which-android-sdk-is-used}

Builds and debugging in the IDE use the same SDK. The IDE takes the first of these:

1. `AndroidSdkDirectory`, if your project sets it.
2. An environment variable `AndroidSdkDirectory` that the IDE was started with.
3. The folder that you chose in the Android SDK Manager.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. The usual folder of your system, for example `~/Library/Android/sdk` on macOS.

For the folders in items 3 to 6, a folder without `platform-tools/adb` or without `platforms` is skipped, and no message
says so. A build on the command line does not read the choice in the SDK Manager.

On macOS with Apple silicon, a new Android app built in the IDE with no SDK setting, while `dotnet build` on the command line
failed with XA5207 on the same machine. I did not try the order above, or debugging.

## Android SDK Manager {#android-sdk-manager}

![The Android SDK Manager window](images/android-sdk-manager.png)

The window is titled **Android SDKs and Tools**. From top to bottom:

- **Android SDK Location** is a box with a drop-down list and a **...** button to browse for the folder. The test SDK, in
  `~/Library/Android/sdk`, was found without any setting.
- The **Platforms** and **Tools** tabs. Each is a tree with the columns Name, Version, Size and Status. The hint above the tree says
  "Check or uncheck items to install or remove."
- A button at the bottom left that says, for example, "2 Updates Available", the counter "Install: 0", and the **Apply Changes**
  button. **Apply Changes** is dimmed in the screenshot, where nothing is checked.

The **Platforms** tab has one node for each API level, for example "API Level 36" and "Android 15.0 (API 35)", and a node for each
preview. A filled square in the check box means that some, but not all, of the packages below the node are installed.

On the test machine the tool listed 613 packages, 13 of them installed: three platforms, four Build-Tools versions, Platform-Tools, two
Command-line Tools versions, the Emulator, one system image and one NDK. Reading the list takes a few seconds.

### Install and remove packages {#install-and-remove-packages}

Check the package, or uncheck an installed one, and press **Apply Changes**. The Status column showed "To be installed" while the install
ran, and then "Installed". I did not see the text during a removal.

I tried this with the small package `sources;android-30` ("Sources for Android 30"). It showed "To be installed", then "Installed" after
about 20 seconds, and the folder `~/Library/Android/sdk/sources/android-30` existed. I removed it again the same way, and the folder
was gone. This was in a test version of 6.0.0. The OpenDevelop developers say that installing a package in 5.9.8 could fail with "Broken
pipe"; I did not try this in 5.9.8. Larger packages and system images were not tried.

Not tried: the **Tools** tab, the **...** button, choosing another SDK location, and the "Updates Available" button.

## Device Manager {#device-manager}

![The Device Manager window](images/android-device-manager.png)

The window is titled **Manage devices**. It has one list for every kind of device:

- **This computer**,
- **iOS simulators**, with their runtime and state,
- **Android emulators**, with their API level and state.

A line above the list says whether each source is ready, for example "iOS simulators: ready   Android emulators: ready". The list of
Android emulators appears a few seconds after the window opens. The window reads it by running `avdmanager list avd`. On the test
machine it showed the one virtual device that existed, `maui_preview_35`, with the runtime "Android API 35" and the state Shutdown. I
checked that `avdmanager` lists the same device.

The buttons on the right are **Start**, **Stop**, **Edit...**, **Delete...** and **Hide from pickers**, then **New iOS simulators...** and **New Android emulator...**, and **Refresh**. The first five act on the selected line, and
they are dimmed while nothing is selected. **Refresh** reads all sources again; it was tried, and the list stayed the same.

I could not select a line with the mouse in the test, so **Start**, **Stop**, **Edit...**, **Delete...** and **Hide from pickers** were
not tried.

### New Android emulator {#new-android-emulator}

![The Create Android Virtual Device window](images/android-new-emulator.png)

**New Android emulator...** opens the window **Create Android Virtual Device**:

- On the left: **Name**, **Base Device**, **Processor**, **OS** and the check boxes **Google APIs** and **Google Play Store**.
- In the middle: a table of properties with a value for each (Battery, cameras, CPU cores, GPS, GPU emulation mode, LCD density,
  Memory (RAM), SD card size and more), a button at the end of each row to remove it, and **Add Property** with an **Add** button for
  more.
- On the right: **Details**.
- **Cancel** and **Save** at the bottom.

In the test the boxes **Base Device** and **OS** were empty when the window opened, and **Processor** showed `x86_64` although the
Mac has an arm64 processor and the installed system image is for arm64. The only installed image was `arm64-v8a`; I did not check
whether the window offers it. I did not fill in the form, press **Save** or start an emulator.

## What was not tried {#what-was-not-tried}

- Creating, editing, starting, stopping and deleting a virtual device.
- The Device Manager on Windows and Linux, and the Android SDK Manager on any system other than macOS.
- Running a program on an emulator or a phone.
