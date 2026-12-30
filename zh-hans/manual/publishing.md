# 发布程序

程序可以交给别人时，OpenDevelop 能生成他们要安装的东西：macOS 的磁盘映像、Windows 或 Linux 的安装包、Android 应用，或者放到 Web 服务器上的文件夹。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[发布 OpenAvalon 应用](walkthroughs/publish-program.md)。
<!-- /walkthroughs -->

## 能生成什么 {#formats}

| 结果 | 用于 | 在哪里生成 |
|---|---|---|
| 磁盘映像（`.dmg`）或应用程序（`.app`，也可以是 `.zip`） | macOS | macOS |
| 安装包（`.msix`） | Windows 和 Microsoft Store | Windows |
| 安装包（`.deb`） | Debian 和 Ubuntu | Linux 或 macOS |
| 应用包（`.aab`）或直接安装的文件（`.apk`） | Android 和 Google Play | 任何系统 |
| 用于 Web 服务器的文件夹 | 浏览器 | 任何系统 |

使用 OpenAvalon 的程序、Uno Platform 桌面程序，以及 Android 和浏览器项目有这个命令。Windows 和 Linux 的安装包需要 `OpenAvalon.Sdk` 12.0.0-preview.236 或更新的版本。

其他有窗口的程序只能生成 macOS 的格式，并且目标框架必须是 `net10.0` 这样不带系统名的框架。微软 WPF 或 Windows Forms 项目的目标框架类似 `net10.0-windows`，没有这个命令：请在[终端](terminal.md)中使用 `dotnet publish`。ASP.NET Core 项目有[**发布到文件夹...**](web-projects.md#publish)。

## 发布 {#publish}

1. 在**项目**面板中右键单击项目，选择**发布…**。
2. **选择格式：** 选择要生成的结果。不能在你的电脑上生成的格式显示为灰色，并说明原因。
3. **应用程序信息：** 输入名称、应用程序 ID（例如 `com.example.notes`）和版本。生成 `.deb` 时，还要按 `Name <name@example.com>` 的形式输入**维护者**，拿到安装包的人都能看到它。这些值保存在项目文件中。
4. **选项：** 选择处理器和[签名](#signing)。这些选择属于你，不会改变项目。
5. 选择**结果文件夹**，然后开始。该文件夹中以前的结果会保留。
6. 最后一页列出各个步骤，完成的步骤有对勾，并显示所用的时间。全部完成后，**在文件夹中显示**会打开该文件夹。

如果失败，**输出**面板会显示原因。

最后一页还会显示所用的命令：它是一条带有属性的 `dotnet publish`。复制它，就能在脚本或 CI 中做同样的事。命令中没有密码。

在 macOS 上，**自定义…**会在项目中创建 `Platforms/macOS/Info.plist` 等文件，你可以在其中加入更多信息。以后发布时都会使用这些文件。

## 需要签名吗？ {#signing}

签名告诉系统程序是谁制作的。第一次试用时，没有自己的签名也可以：

| 用于 | 没有自己的签名 | 有签名 |
|---|---|---|
| macOS | macOS 起初会阻止下载的程序。用户可以在**系统设置 > 隐私与安全性**中允许它 | 经过 Apple 检查后，可以正常打开 |
| Windows | Microsoft Store 会接受安装包，并自己签名。在商店之外，Windows 不会安装它 | 在信任该证书的电脑上，Windows 会安装它 |
| Linux | `.deb` 不签名 | |
| Android | 使用测试密钥，只能用于试用 | Google Play 会接受 |

密钥和证书属于你，不属于项目。它们在**工具 > 选项 > 工具**中，每一类有一个页面。密码保存在系统的安全存储中。没有这种存储的 Linux 电脑每次都会询问密码。

### macOS {#macos}

你需要付费加入 Apple 开发者计划，并有一个 App Store Connect 密钥。在**签名**旁选择**添加团队**，然后按步骤操作。密钥需要 **Admin** 权限，Apple 只提供一次下载，请把文件保存在安全的地方。OpenDevelop 把密钥保存在 Mac 的钥匙串中。这与 [iOS 应用](ios-apps.md#sign-the-app)所用的通过 Xcode 登录不是一回事。

如果 Mac 上还没有 **Developer ID Application** 证书，OpenDevelop 会引导你申请。随后它为程序签名，把程序交给 Apple 检查，并把检查结果附到生成的文件上。

最后一页上的步骤依次是：签名、制作磁盘映像、发送给 Apple、等待 Apple 检查，以及附上检查结果。签名时会显示文件的进度，例如“60 / 87”。Apple 的检查通常需要几分钟，有时更久。

- 如果 macOS 询问钥匙串的密码，请选择**始终允许**，否则每个文件都会再问一次。
- 如果程序旁边（`Contents/MacOS` 中）有名称带点的文件夹，macOS 无法为该应用程序签名。OpenDevelop 会在一开始就告诉你。这类文件夹应放在 `Contents/Resources` 中。

对于已经生成好的应用程序，请使用**工具 > 签名 Mac 应用程序…**。它处理的是副本，不会改动应用程序本身。

### Windows {#windows}

**Windows 签名**列出你的代码签名证书。如果密钥在硬件令牌上，令牌自己的窗口可能会询问 PIN。

**创建测试证书…**会生成一个有效期为一年的证书。OpenDevelop 把它保存在文件中，而不是 Windows 的证书存储中。用它签名的安装包，只能安装在信任该证书的电脑上：选择**保存证书…**，把文件拿到那台电脑上，由你自己设置信任。OpenDevelop 不会替你做这一步。

用于 Microsoft Store 时，选择**不签名，用于 Microsoft Store**，并输入 Partner Center 显示的**发布者**。

### Android {#android}

**Android 签名**中是你的密钥。**添加 Android 密钥…**可以新建一个密钥，或使用文件中已有的密钥。

::: warning 请备份密钥
应用的每次更新都需要与以前相同的密钥。如果丢失密钥或密码，可能就无法再更新应用。请使用**保存副本…**。
:::

从列表中移除密钥不会删除它的文件。

## 试过什么 {#what-was-tried}

开发者在 6.0.0 发布之前试过这些：

| 结果 | 试过的内容 |
|---|---|
| `.msix` | 在 Windows x64 上用向导生成，没有签名。其中的程序能启动；没有安装过这个包 |
| `.deb` | 在 ARM64 的 Ubuntu 26.04 上用向导生成，并检查了内容。程序能启动。没有试过用 `apt` 安装 |
| `.app` 和 `.zip` | 在 macOS 上用同样的命令生成，没有使用证书。没有启动过程序 |
| `.apk` | 用 OpenDevelop 创建的密钥签名，并用 Google 的 `apksigner` 检查过。没有安装过 |
| `.dmg`、`.aab`、用于 Web 服务器的文件夹 | 没有试过 |
| Android 和 Windows 密钥的页面 | 在 Windows 和 Ubuntu 上添加、保存和移除过 Android 密钥 |

在**签名 Mac 应用程序**中用真实的 Apple 证书试过一次签名。证书可用，但 macOS 拒绝了该应用程序，因为程序旁边有名称带点的文件夹。没有试过从这个窗口或**发布…**进行 Apple 的检查。
