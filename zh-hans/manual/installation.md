---
description: 在 Windows、macOS 和 Ubuntu 上下载并安装免费开源的 OpenDevelop，以及运行它需要的 .NET 版本。
---

# 安装 OpenDevelop

不想安装？可以先在 Chrome 或 Edge 里试用[网页版](web.md)。它是预览版，不如安装的版本稳定。

## 需要准备什么 {#what-you-need}

- 一台运行 Windows、macOS 或 Ubuntu 的电脑，参见[支持的系统](#supported-systems)。[Android 平板版](../features/mobile-and-web.md#on-an-android-tablet)和 [iPad 版](../features/mobile-and-web.md#on-the-ipad)即将推出。
- [.NET 11 运行时](https://dotnet.microsoft.com/download/dotnet/11.0)，用来运行 OpenDevelop。
- .NET SDK，用来生成你的项目。SDK 的安装程序已包含对应的运行时，所以装 .NET 11 SDK 就够了。如果也装了 .NET 10 运行时，新项目默认面向 .NET 10，否则面向已安装的最新版本。
- 如果要打开已有的项目，它们必须是 [SDK 样式](projects.md#sdk-style)。不支持旧的项目文件。

## 支持的系统 {#supported-systems}

| 系统 | 处理器 | 支持方式 |
|---|---|---|
| Windows | x64、ARM64 | 官方支持 |
| macOS | Apple 芯片 | 官方支持 |
| Ubuntu 26.04 或更高版本 | x64、ARM64 | 官方支持 |
| 其他 Linux 发行版 | x64、ARM64 | 尽力而为 |

**官方支持**：我们为这个系统构建并测试 OpenDevelop，也会处理在它上面出现的问题。

**尽力而为**：OpenDevelop 也许能运行，但我们不做测试。发行版需要 glibc 2.43 或更高版本。你可以报告问题，但我们不承诺修复。如果同样的问题在 Ubuntu 上也会出现，请在报告里写明。

本手册中关于 IDE 在 Linux 上的说明，以 Ubuntu 为准。

## 下载并启动 {#download-and-start}

从[发布页面](https://github.com/lextudio/OpenDevelop/releases)下载适合你系统的文件，并阅读发布说明里的已知问题。

**Windows：** 解压 `OpenDevelop-win.7z`，运行 `OpenDevelop.exe`；ARM64 电脑请运行 `OpenDevelopARM64.exe`。Windows 11 可以直接打开 `.7z` 文件，旧版本需要 7-Zip。

还会提供适用于 Windows 11 的安装程序 `OpenDevelop-setup.exe`。它会下载 OpenDevelop，询问安装位置并完成安装。它安装最新发布的版本。装在自己的用户文件夹里不需要管理员权限。安装程序不会安装 .NET，缺少运行时会提醒你。如果 IDE 无法启动，请看[在 Windows 上启动 OpenDevelop（英文）](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md)。

**macOS：** 打开 `OpenDevelop-macos.dmg`，把 OpenDevelop 复制到“应用程序”文件夹。第一次启动时，macOS 会询问是否打开从互联网下载的程序：选择**打开**。从 6.0.0 起，OpenDevelop 带有签名，并通过了 Apple 的检查。

如果 macOS 拒绝打开更早的版本，请移除隔离标记后再启动：

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu 和其他 Linux 发行版：** 解压 `OpenDevelop-linux-x64.tar.xz` 或 `OpenDevelop-linux-arm64.tar.xz`，运行其中的 `OpenDevelop`。如果无法启动，请查看[所需的库（英文）](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md)。

打开和保存文件、文件夹的对话框由 `zenity` 或 `kdialog` 提供。两个都没有安装时，对话框不会出现。在 Ubuntu 上可以运行 `sudo apt install zenity` 安装。

## 选择 .NET SDK {#choose-the-net-sdk}

OpenDevelop 用**工具 > 选项 > 常规 > .NET SDK** 里选定的 SDK 来生成、调试和测试项目，默认是系统里安装的 SDK。

该页列出 OpenDevelop 找到的 SDK，最高到 .NET SDK 11。要使用其他 SDK，例如更新的版本或自己解压的版本，请选择**添加自定义路径...**。

## 更新 {#updates}

用**帮助 > 检查更新**查看有没有新版本。更新时，下载新版本并替换旧版本即可。设置保存在你的用户文件夹里，不会丢失。

::: tip 如果你用的是 6.0.0 的候选版本
RC9 及以后的版本会在**检查更新**中提示 6.0.0。RC8 及更早的版本会说已经是最新版本，请自己到[发布页面](https://github.com/lextudio/OpenDevelop/releases)下载 6.0.0。
:::

如果是在 Windows 上用 `OpenDevelop-setup.exe` 安装的，再运行一次就能更新。要卸载，请打开 Windows 的**设置 > 应用**。

## 界面语言 {#language-of-the-ide}

在 **Tools > Options > General > UI Language** 里选择菜单和窗口的语言。界面已经是中文时，这一页叫**工具 > 选项 > 常规 > 用户界面语言(UI)**。除英文外共有 21 种语言，包括简体中文和繁体中文。

所有语言的翻译都是完整的；更早的版本有部分文字显示为英文。很多译文由 AI 翻译，还没有经过母语者校对。发现翻译有误或不通顺，请到[简体中文翻译反馈](https://github.com/lextudio/OpenDevelop/issues/57)留言，可以直接写中文。

下一步：[第一个项目](first-project.md)。
