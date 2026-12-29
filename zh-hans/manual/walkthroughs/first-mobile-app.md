<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 第一个移动应用

配置 Android 或 iOS 工具，然后生成、运行和调试应用。

这是 IDE 中的学习导览**第一个移动应用**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 安装 .NET 工作负载 {#workload}

打开“终端”面板，为 Android 运行这一行：

```bash
dotnet workload install android
```

开发 iOS 需要 Mac 和这一行：

```bash
dotnet workload install ios
```

如果命令要求管理员权限，在 macOS 和 Linux 上在前面加 sudo，在 Windows 上以管理员身份运行。

## 2. 安装平台工具 {#tools}

Android：安装 JDK 17。然后选择“工具 > Android SDK 管理器”，勾选最新的平台，以及 Tools 选项卡上的 Platform-Tools、Build-Tools 和 Emulator，再按“应用更改”。

iOS：从 App Store 安装 Xcode，并打开一次。

## 3. 准备设备 {#device}

打开设备管理器，创建一个 Android 模拟器或 iOS 模拟器并启动它。首次启动需要几分钟。

IDE 中的按钮：**设备管理器**

## 4. 创建应用 {#create}

选择“文件 > 新建 > 解决方案”，然后选择 Android Application 或 iOS Application。输入名称并创建解决方案。

## 5. 选择运行位置 {#target}

工具栏上“运行”按钮旁的列表包含设备和模拟器。“自动”会选用一个已就绪的。

## 6. 运行应用 {#run}

按 F5。OpenDevelop 会生成应用、安装到设备上并启动它。第一次需要几分钟，“输出”面板显示进度。

## 7. 在断点处停下 {#breakpoint}

在 MainActivity.cs 的 OnCreate 方法中设置断点；iOS 则在 AppDelegate.cs 的 FinishedLaunching 方法中设置。再次按 F5。调试器的用法与调试本机程序相同。

## 8. 修改应用 {#change}

在项目中搜索 "Hello, Android!" 或 "Hello, iOS!"，改成你自己的文字，然后按 F5。

## 9. 在自己的手机上运行 {#phone}

Android：在手机的开发者选项中打开 USB 调试，然后连接手机。

iOS：将 iPhone 或 iPad 与 Mac 配对。项目还需要签名身份和预配描述文件。

之后手机会出现在“运行”按钮旁的列表中。

[详细了解 iOS 设备](../ios-apps.md)

## 更多内容 {#read-more}

- [Android 应用：生成并在模拟器中运行](../android-apps.md)
- [Android SDK 和模拟器](../android.md)
