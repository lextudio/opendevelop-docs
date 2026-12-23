# iOS 应用：生成并在模拟器中运行

本页带你走一遍一个小型 iOS 应用，从模板到 iOS 模拟器，先用命令行，再用 OpenDevelop 中的**调试**。需要一台 Mac：iOS 工具使用 Xcode。

![模板应用在 iOS 模拟器中运行](../../manual/images/ios-hello.png)

## 首先需要什么 {#what-you-need-first}

- 一台装有 **Xcode** 的 Mac，并且打开过一次，使它已接受许可协议并安装了模拟器。
- .NET **iOS 工作负载**：`dotnet workload install ios`。用 `dotnet workload list` 检查。
- 模拟器不需要 OpenDevelop 使用签名标识或 Apple 账户。真机需要：见[在 iPhone 或 iPad 上调试](#debug-on-an-iphone-or-ipad)。

## 创建并生成应用 {#create-and-build-the-app}

在终端中：

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

第一次生成大约用了一分钟。它打印了一条警告，说 Xamarin 设置文件 `Settings.plist` 已弃用；生成仍然成功。应用位于 `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`。在 Intel Mac 上使用 `iossimulator-x64`。

手动把它放到模拟器上：

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

应用显示了 “Hello, iOS!”。

## 从 OpenDevelop 运行 {#run-it-from-opendevelop}

1. 选择**文件 > 打开**，选取 `IosApp.csproj`。OpenDevelop 会在它旁边生成一个 `IosApp.sln`。
2. 在**调试 > iOS 模拟器**下，选项有**自动**和 `xcrun simctl` 列出的每个模拟器，各带其 iOS 版本。已启动的那个有一个圆点。选一个，或保留**自动**。
3. 选择**调试 > Start Debugging**（F5）。**调试**输出先显示生成过程，然后是 “Installing on iPhone 17 (iOS 27.2)...”，应用在模拟器中启动并已附加调试器。

**第一次请耐心等待。** 使用**自动**时，OpenDevelop 选了一个从未启动过的 iOS 27.2 上的 iPhone 17。安装步骤在应用出现前用了大约五分钟，期间**调试**输出没有任何新内容。之前启动过的模拟器和第二次运行快得多：仅生成用了七秒。如果你担心等待时间，可以在第一次运行前自己启动一次模拟器（`xcrun simctl boot ...` 和 `xcrun simctl bootstatus ... -b`）。

## 在 iPhone 或 iPad 上调试 {#debug-on-an-iphone-or-ipad}

::: warning 还没有发布
这在 OpenDevelop 的开发版中，位于 6.0.0 RC8 之后。设备用的调试器代理已经发布，但 2026 年 12 月 22 日 OpenDevelop 采用的版本仍是空的。在设置之前，生成的版本不带代理，在设备上只有**不调试直接运行**可用。我是在自己的副本里设置了该版本后测试的，见本节最后一段。
:::

在设备上，应用不是你 Mac 的进程，所以调试器无法从外部附加。OpenDevelop 把一个小代理（`SharpDbg.IosAgent`）放进应用。代理在应用内部运行，通过 USB 线与 IDE 通信。

**需要什么。**

- 上面说的一切，以及与 Mac 配对并用 USB 线连接的设备。
- 项目里可用的签名设置：开发者标识，以及涵盖应用 bundle ID 的预配描述文件。如果设备从没运行过你的应用，请先在 Xcode 中运行一次，它会生成描述文件。OpenDevelop 不处理任何证书。

**步骤。**

1. 在**调试 > iOS 设备**或工具栏的启动目标列表中，`devicectl` 所知的已配对设备会与模拟器并列显示。圆点表示已连接的设备。选择你的设备。这个选择与项目一起保存。
2. 按 F5。OpenDevelop 为 `ios-arm64` 生成应用，并把代理放进去，让 iOS SDK 为两者签名。它用 `devicectl` 启动应用，并通过 USB 连接到代理。应用的输出显示在**调试**面板中。
3. 断点、变量窗口和单步执行与其他 .NET 程序一样。**停止**会结束设备上的应用。

**值得知道的。**

- **自动**始终指模拟器。你选择的设备如果没有连接，就是错误。OpenDevelop 从不替你选别的设备。
- 应用最多等 15 秒让 IDE 连接，因为 iOS 会结束启动过久的应用。
- 不支持通过 Wi-Fi 连接。F5 会在生成之前告诉你。不调试直接运行可以。
- 不支持附加到设备上已经在运行的应用。

**试过的内容。**我在本地设置了代理版本的开发版上，运行了 OpenDevelop 自带的这项测试，设备是一台 iOS 17.7 的 iPad Pro（10.5 英寸），通过 USB 连接，Mac 是 Apple 芯片。测试先不调试直接启动应用，再在应用已运行的情况下用调试器启动。它在 `AppDelegate.cs` 的断点处停下，显示了局部变量，**停止**结束了 iPad 上的应用。第一次包括生成在内约五分钟。编写代理的人还试过计算表达式、单步、暂停和在应用运行时添加断点，是直接驱动代理试的，我没有试这些。**没有试过：**iPhone、更新版本的 iOS、发布版生成，以及失败的情况。

## 试过的内容 {#what-was-tried}

在 macOS（Apple 芯片）上，使用 Xcode 27.2、iOS 工作负载 27.2、OpenDevelop 6.0 和上述模板：在 iOS 26.5 模拟器上进行命令行生成、安装和启动；以及在 IDE 中使用**调试 > Start Debugging**，它生成、安装到 iOS 27.2 模拟器上，进入“调试中”状态且应用在运行。**我没有试过：**模拟器里 iOS 应用中的断点、热重载、在设备上调试、签名和预配、发布版生成和 App Store、Intel Mac、MAUI iOS 应用（MAUI 设计器参见[设计器](designers.md)）。
