# iOS 应用：生成并在模拟器中运行

本页带你走一遍一个小型 iOS 应用，从模板到 iOS 模拟器，先用命令行，再用 OpenDevelop 中的**调试**。需要一台 Mac：iOS 工具使用 Xcode。

![模板应用在 iOS 模拟器中运行](../../manual/images/ios-hello.png)

## 首先需要什么 {#what-you-need-first}

- 一台装有 **Xcode** 的 Mac，并且打开过一次，使它已接受许可协议并安装了模拟器。
- .NET **iOS 工作负载**：`dotnet workload install ios`。用 `dotnet workload list` 检查。
- 模拟器不需要 OpenDevelop 使用签名标识或 Apple 账户。真机需要，本页不涉及。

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

## 试过的内容 {#what-was-tried}

在 macOS（Apple 芯片）上，使用 Xcode 27.2、iOS 工作负载 27.2、OpenDevelop 6.0 和上述模板：在 iOS 26.5 模拟器上进行命令行生成、安装和启动；以及在 IDE 中使用**调试 > Start Debugging**，它生成、安装到 iOS 27.2 模拟器上，进入“调试中”状态且应用在运行。**没有试过：** iOS 应用中的断点、热重载、真机、签名和预配、发布版生成和 App Store、Intel Mac、MAUI iOS 应用（MAUI 设计器参见[设计器](designers.md)）。
