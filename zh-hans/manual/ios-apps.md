# iOS 应用：生成并在模拟器中运行

本页带你走一遍一个小型 iOS 应用，从模板到 iOS 模拟器，先用命令行，再用 OpenDevelop 中的**调试**。需要一台 Mac：iOS 工具使用 Xcode。

![模板应用在 iOS 模拟器中运行](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个移动应用](walkthroughs/first-mobile-app.md)。
<!-- /walkthroughs -->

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
3. 选择**调试 > 运行**（F5）。**调试**输出先显示生成过程，然后是 “Installing on iPhone 17 (iOS 27.2)...”，应用在模拟器中启动并已附加调试器。

**第一次请耐心等待。** 使用**自动**时，OpenDevelop 选了一个从未启动过的 iOS 27.2 上的 iPhone 17。安装步骤在应用出现前用了大约五分钟，期间**调试**输出没有任何新内容。之前启动过的模拟器和第二次运行快得多：仅生成用了七秒。如果你担心等待时间，可以在第一次运行前自己启动一次模拟器（`xcrun simctl boot ...` 和 `xcrun simctl bootstatus ... -b`）。

## 在 iPhone 或 iPad 上调试 {#debug-on-an-iphone-or-ipad}

在设备上，应用不是你 Mac 的进程，所以调试器无法从外部附加。OpenDevelop 把一个小代理（`SharpDbg.IosAgent`）放进应用。代理在应用内部运行，通过 USB 线或 Wi-Fi 与 IDE 通信。

**需要什么。**

- 上面说的一切，以及与 Mac 配对的设备。用 USB 线连接它，或者让它与 Mac 处于同一网络。
- 一个已经在 Xcode 中登录的 Apple 账号。免费账号就足以试用你的应用：见[为应用签名](#sign-the-app)。

**步骤。**

1. 在**调试 > iOS 设备**中，或者在工具栏**运行**按钮旁的下拉列表中，`devicectl` 所知的已配对设备会与模拟器并列显示。圆点表示可以通过 USB 线或 Wi-Fi 连上的设备。选择你的设备。这个选择与项目一起保存。如果应用还没有可用于该设备的描述文件，按 F5 时 OpenDevelop 会询问[如何签名](#sign-the-app)。
2. 按 F5。OpenDevelop 为 `ios-arm64` 生成应用，并把代理放进去，让 iOS SDK 为两者签名。它用 `devicectl` 启动应用，并连接到代理。插着 USB 线时使用 USB 线。应用的输出显示在**调试**面板中。
3. 设置断点、单步执行并查看变量。**调试 > 终止进程**会结束设备上的应用。

**值得知道的。**

- **启动超过约 20 秒的应用会被 iOS 结束，**停在断点上的时间也算在内。我在 `FinishedLaunching` 中停得比这更久时，应用被结束，调试会话也随之结束。启动之后没有这个限制：我让应用在计时器的断点处停了 40 秒，它仍能继续。
- **自动**始终指模拟器。你选择的设备如果没有连接，就是错误。OpenDevelop 从不替你选别的设备。
- 应用最多等 15 秒让 IDE 连接，因为 iOS 会结束启动过久的应用。
- 通过 Wi-Fi 时，调试器使用 macOS 在 Mac 与已配对设备之间维持的加密隧道。调试端口不会对网络中的其他人开放。
- 不支持附加到设备上已经在运行的应用。
- 如果刚打开解决方案就按 F5，出现 `NETSDK1047` 错误，请再按一次。我遇到过一次。

**哪些可用，哪些不可用。**我在一台 iOS 17.7 的 iPad Pro（10.5 英寸）上通过 USB 试过，Mac 是 Apple 芯片，使用 Xcode 27.2 和开发版。

| 可用 | 在设备上不可用 |
|---|---|
| 断点（包括应用运行时添加的）、函数断点，以及断点的日志消息 | 在**局部变量**窗口中设置新值 |
| 逐过程、逐语句、跳出和**中断调试进程** | 设置下一条语句 |
| 局部变量、对象的成员、自动窗口，以及编辑器中显示的值 | 内存、寄存器和反汇编 |
| 计算表达式，包括调用方法或赋值的表达式，例如 `count = 5` | |
| 调用堆栈、线程、并行堆栈和已装载的模块 | |
| 在已处理的异常处停下，卡片上有它的类型和消息 | |
| 应用的输出、**运行（不调试）**，以及在应用已运行时重新启动它来调试 | |
| **重新启动**，它会生成项目并再次启动应用，用了 100 秒 | |

**通过 Wi-Fi，**在一台 iOS 17.7 的 iPad 上测试过这些：启动、断点、局部变量、断点的日志消息、**重新启动**和**终止进程**。

**没有试过：**iPhone、更新版本的 iOS、Release 配置、断点的条件，以及设备未连接的情况。

## 为应用签名 {#sign-the-app}

Apple 只允许由某个团队签名的应用在设备上运行。团队来自 Xcode 中的账号，因为 Apple 只允许 Xcode 登录 Apple 账号。

**工具 > 选项 > 工具 > iOS 签名**列出 Xcode 中的团队。如果没有你的团队，请单击**团队**旁的**通过 Xcode 登录**按钮。窗口会引导你登录，等 Xcode 有了新的团队才能完成。密码在 Xcode 中输入，OpenDevelop 看不到它。要移除团队，请在 Xcode 中退出登录。

| 账号 | 需要知道 |
|---|---|
| 免费 | 描述文件的有效期为 7 天，一台设备上最多有 3 个这样的应用 |
| Apple 开发者计划中的团队（付费） | 如果还没有开发证书、设备也没有注册，OpenDevelop 还会创建证书并注册设备 |

启动一个没有可用于该设备的描述文件的应用时，会打开**为 iOS 设备签名**窗口：

1. 选择团队。
2. 检查**应用 ID**，例如 `com.example.app`。它不能属于其他团队。
3. 选择**创建并继续**。

这会在你的 Apple 账号中创建应用 ID 和开发用的描述文件。**改用模拟器**则只在这一次改为在模拟器中启动应用。

- 选中**过期后自动续期**时，旧的描述文件过期后，OpenDevelop 会在下次启动时创建新的。如果不想让它创建描述文件，请在选项的**描述文件**下选择**只使用已有的**。
- OpenDevelop 把团队和应用 ID 保存在你自己的项目设置中，而不是项目文件中。
- 如果项目自己指定了 `CodesignKey` 或 `CodesignProvision`，OpenDevelop 不会改动它。
- 这里不需要 App Store Connect 密钥。它只用于 [Mac 应用程序](publishing.md#macos)。

通过 Xcode 登录已在一台 Mac 上试过。开发者还为一个应用创建了描述文件，该应用随后在 iPad 上运行。这是用命令完成的；没有试过按 F5 并使用**为 iOS 设备签名**窗口。

## 试过的内容 {#what-was-tried}

在 macOS（Apple 芯片）上，使用 Xcode 27.2、iOS 工作负载 27.2、OpenDevelop 6.0 和上述模板：在 iOS 26.5 模拟器上进行命令行生成、安装和启动；以及在 IDE 中使用**调试 > 运行**，它生成、安装到 iOS 27.2 模拟器上，进入“调试中”状态且应用在运行。**我没有试过：**模拟器里 iOS 应用中的断点、热重载、发布版生成和 App Store、Intel Mac、MAUI iOS 应用（MAUI 设计器参见[设计器](designers.md)）。
