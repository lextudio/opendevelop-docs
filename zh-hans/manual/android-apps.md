# Android 应用：生成并在模拟器中运行

本页带你走一遍一个小型 Android 应用，从模板到 Android 模拟器，先用命令行，再用 OpenDevelop 中的**调试**。安装 Android SDK 和创建模拟器，参见 [Android SDK 和模拟器](android.md)。

![模板应用在 Android 模拟器中运行](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个移动应用](walkthroughs/first-mobile-app.md)。
<!-- /walkthroughs -->

## 首先需要什么 {#what-you-need-first}

- .NET **Android 工作负载**：`dotnet workload install android`。
- 包含模板目标平台的 Android SDK（参见 [Android SDK 和模拟器](android.md)），以及一个模拟器（AVD）。
- **JDK 17**。生成工具拒绝某些其他版本；这里使用的机器装有 JDK 8、11、17 和 25，使用的是 17。

## 创建并生成应用 {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**一开始这样会失败**，报 `error XA5207: Could not find android.jar for API level 37.0`。模板面向最新的 API 级别，而生成过程在 `~/Library/Developer/Xamarin/android-sdk-macosx` 中查找 SDK，而不是 Android Studio 和 OpenDevelop 的 SDK 管理器放置它的 `~/Library/Android/sdk`。IDE 自己的生成能找到那个文件夹（参见[使用哪个 Android SDK](android.md#which-android-sdk-is-used)）；在命令行上，要么安装消息中指出的平台，要么告诉生成过程 SDK 在哪里：

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

这次生成大约用了一分钟，生成了 `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`。`EmbedAssembliesIntoApk` 使 APK 可以用普通的 `adb install` 安装；没有它，Debug 生成需要 IDE 的快速部署。

启动一个模拟器（**工具 > 设备管理器...** 或 `emulator -avd NAME`；加 `-no-window` 可不显示窗口），然后：

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

活动名称包含一个生成的哈希值；`adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` 会打印出你的。应用显示了 “Hello, Android!”。

## 从 OpenDevelop 运行 {#run-it-from-opendevelop}

1. 选择**文件 > 打开**，选取 `AndroidApp.csproj`；OpenDevelop 会在它旁边生成一个 `AndroidApp.sln`。
2. 启动模拟器。项目的设备选择提供**自动**以及每个已连接的设备或模拟器（这里是 `emulator-5554`）。
3. 选择**调试 > Start Debugging**（F5）。启动约一分钟后，**调试**输出显示 “Connecting to Android debug adapter...”，然后是 “Connected to Android debug adapter”，应用在模拟器中运行起来。

## 试过的内容 {#what-was-tried}

在 macOS（Apple 芯片）上，使用 Android 工作负载 37.2、arm64 的 Android 15 模拟器和 OpenDevelop 6.0：命令行生成、安装和启动，以及**调试 > Start Debugging**，它连接了调试适配器并运行了应用。IDE 中的运行是在上述命令行生成之后进行的，所以**调试**窗格没有显示生成输出；IDE 是否会自行使用同样的 SDK 设置进行生成**没有**核实。**没有试过：** Android 应用中的断点、热重载、真机、发布版生成和签名、Windows 和 Linux、MAUI Android 应用。
