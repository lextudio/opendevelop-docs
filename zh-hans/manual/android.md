# Android SDK 和模拟器

OpenDevelop 有两个处理 Android 工具的窗口：**Android SDK 管理器**安装和移除 Android SDK 的各个部分，**设备管理器**列出设计器可以作为目标的设备，包括 Android 模拟器。两者都启动 Android SDK 的命令行工具（`sdkmanager`、`avdmanager`）并显示它们的报告。

这些窗口在 macOS（Apple 芯片）上试过，使用已经安装在 `~/Library/Android/sdk` 中的 Android SDK，OpenDevelop 版本为 5.9.8 和 6.0.0 的测试版，具体见下文。Windows 和 Linux 没有试过。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个移动应用](walkthroughs/first-mobile-app.md)。
<!-- /walkthroughs -->

## 打开窗口 {#open-the-windows}

两个菜单项都在**工具**菜单中：**Android SDK 管理器...** 和**设备管理器...**。

## 使用哪个 Android SDK {#which-android-sdk-is-used}

IDE 中的生成和调试使用同一个 SDK。IDE 取下列项中的第一个：

1. 项目设置的 `AndroidSdkDirectory`（如果有）。
2. IDE 启动时带有的环境变量 `AndroidSdkDirectory`。
3. 你在 Android SDK 管理器中选择的文件夹。
4. `ANDROID_HOME`。
5. `ANDROID_SDK_ROOT`。
6. 系统的常用文件夹，例如 macOS 上的 `~/Library/Android/sdk`。

对于第 3 到第 6 项中的文件夹，没有 `platform-tools/adb` 或没有 `platforms` 的文件夹会被跳过，而且不会有任何提示。命令行生成不会读取 SDK 管理器中的选择。

在 Apple 芯片的 macOS 上，一个在 IDE 中生成、没有任何 SDK 设置的新 Android 应用生成成功，而同一台机器上命令行的 `dotnet build` 以 XA5207 失败。我没有试过上面的顺序，也没有试过调试。

## Android SDK 管理器 {#android-sdk-manager}

![Android SDK 管理器窗口](images/android-sdk-manager.png)

窗口标题是 **Android SDK 和工具**。从上到下：

- **Android SDK 位置**是一个带下拉列表的框和一个用来浏览文件夹的 **...** 按钮。`~/Library/Android/sdk` 中的测试 SDK 不需任何设置就找到了。
- **平台**和**工具**选项卡。每个都是一棵树，列有名称、版本、大小和状态。树上方的提示是“选中或取消选中项目以安装或移除。”
- 左下角有一个按钮（例如显示“2 个更新可用”）、计数器 “Install: 0” 和**应用更改**按钮。截图中没有勾选任何项，**应用更改**呈灰色。

**平台**选项卡中每个 API 级别有一个节点，例如 “API Level 36” 和 “Android 15.0 (API 35)”，每个预览版也有一个节点。复选框中的实心方块表示节点下的包部分已安装。

在测试机器上，该工具列出 613 个包，其中 13 个已安装：三个平台、四个版本的 Build-Tools、Platform-Tools、两个版本的 Command-line Tools、Emulator、一个系统映像和一个 NDK。读取列表需要几秒钟。

### 安装和移除包 {#install-and-remove-packages}

勾选包，或取消勾选已安装的包，然后按**应用更改**。安装进行时状态列显示“待安装”，之后显示“已安装”。移除过程中我没有看到相应文字。

我用小包 `sources;android-30`（“Sources for Android 30”）试过。它显示“待安装”，约 20 秒后显示“已安装”，文件夹 `~/Library/Android/sdk/sources/android-30` 已经存在。我用同样的方式移除了它，文件夹消失了。这是在 6.0.0 的测试版中做的。OpenDevelop 开发者说，在 5.9.8 中安装包可能以 “Broken pipe” 失败；我没有在 5.9.8 中试过。更大的包和系统映像没有试过。

没有试过：**工具**选项卡、**...** 按钮、选择另一个 SDK 位置，以及更新可用按钮。

## 设备管理器 {#device-manager}

![设备管理器窗口](images/android-device-manager.png)

窗口标题是**管理设备**。它用一个列表列出所有类型的设备：

- **本机**，
- **iOS 模拟器**，带运行时和状态，
- **Android 模拟器**，带 API 级别和状态。

列表上方有一行说明各个来源是否就绪，例如 “iOS 模拟器：就绪   Android 模拟器：就绪”。Android 模拟器列表在窗口打开几秒后出现。窗口通过运行 `avdmanager list avd` 读取它。在测试机器上，它显示了唯一存在的虚拟设备 `maui_preview_35`，运行时为 “Android API 35”，状态为停止。我核对过 `avdmanager` 列出的是同一台设备。

右侧的按钮有**启动**、**停止**、**编辑...**、**删除...** 和**在选择器中隐藏**，然后是 **New iOS simulators...** 和**新建 Android 模拟器...**，以及**刷新**。前五个按钮作用于所选行，没有选中任何行时呈灰色。**刷新**重新读取所有来源；试过了，列表保持不变。

测试中我无法用鼠标选中某一行，所以**启动**、**停止**、**编辑...**、**删除...** 和**在选择器中隐藏**没有试过。

### 新建 Android 模拟器 {#new-android-emulator}

![Create Android Virtual Device 窗口](images/android-new-emulator.png)

**新建 Android 模拟器...** 打开 **Create Android Virtual Device** 窗口：

- 左侧：**名称**、**基础设备**、**处理器**、**操作系统**以及复选框 **Google APIs** 和 **Google Play Store**。
- 中间：一个属性表，每个属性有一个值（电池、摄像头、CPU 核心数、GPS、GPU 仿真模式、LCD 密度、内存 (RAM)、SD 卡大小等），每行末尾有一个用于删除它的按钮，还有用于添加更多属性的**添加属性**和**添加**按钮。
- 右侧：**详细信息**。
- 底部：**取消**和**保存**。

测试中，窗口打开时**基础设备**和**操作系统**框是空的，**处理器**显示 `x86_64`，尽管这台 Mac 是 arm64 处理器，安装的系统映像也是 arm64 的。唯一安装的映像是 `arm64-v8a`；我没有检查窗口是否提供它。我没有填写表单、按**保存**或启动模拟器。

## 没有试过的内容 {#what-was-not-tried}

- 创建、编辑、启动、停止和删除虚拟设备。
- Windows 和 Linux 上的设备管理器，以及 macOS 以外任何系统上的 Android SDK 管理器。
- 在模拟器或手机上运行程序。
