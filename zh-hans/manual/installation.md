---
title: '安装 OpenDevelop'
description: 在 Windows、macOS 和 Linux 上下载并安装免费开源的 OpenDevelop，以及运行它需要的 .NET 版本。
---

# 安装 OpenDevelop

<a id="what-you-need"></a>

## 需要准备什么

- Windows（x64 或 ARM64）、搭载 Apple 芯片的 Mac，或 Linux（x64 或 ARM64）。Linux 需要 glibc 2.43 或更高版本，例如 Ubuntu 26.04。[Android 平板版和网页版](../features/mobile-and-web.md)即将推出。
- [.NET 11 运行时](https://dotnet.microsoft.com/download/dotnet/11.0)，用来运行 OpenDevelop。
- .NET SDK，用来生成你的项目。SDK 的安装程序已包含对应的运行时，所以装 .NET 11 SDK 就够了。新项目默认面向 .NET 10，要开发这类项目，请再安装 .NET 10 SDK。

<a id="download-and-start"></a>

## 下载并启动

从[发布页面](https://github.com/lextudio/OpenDevelop/releases)下载适合你系统的文件，并阅读发布说明里的已知问题。

**Windows：** 解压 `OpenDevelop-win.7z`，运行 `OpenDevelop.exe`；ARM64 电脑请运行 `OpenDevelopARM64.exe`。Windows 11 可以直接打开 `.7z` 文件，旧版本需要 7-Zip。

从 6.0.0 RC5 起，还会提供适用于 Windows 11 的安装程序 `OpenDevelop-setup.exe`。它会下载 OpenDevelop，询问安装位置并完成安装。它安装最新发布的版本。从 RC8 起，这可能就是候选版本，因此不需要勾选预发布版本的选项。装在自己的用户文件夹里不需要管理员权限。安装程序不会安装 .NET，缺少运行时会提醒你。如果 IDE 无法启动，请看[在 Windows 上启动 OpenDevelop（英文）](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md)。

**macOS：** 打开 `OpenDevelop-macos.dmg`，把 OpenDevelop 复制到“应用程序”文件夹。如果 macOS 拒绝打开，请移除隔离标记后再启动：

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Linux：** 解压 `OpenDevelop-linux-x64.tar.xz` 或 `OpenDevelop-linux-arm64.tar.xz`，运行其中的 `OpenDevelop`。如果无法启动，请查看[所需的库（英文）](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md)。

<a id="choose-the-net-sdk"></a>

## 选择 .NET SDK

OpenDevelop 用**工具 > 选项 > 常规 > .NET SDK** 里选定的 SDK 来生成、调试和测试项目，默认是系统里安装的 SDK。

该页列出 OpenDevelop 找到的 SDK，最高到 .NET SDK 11。要使用其他 SDK，例如更新的版本或自己解压的版本，请选择**添加自定义路径...**。

<a id="updates"></a>

## 更新

用**帮助 > 检查更新**查看有没有新版本。更新时，下载新版本并替换旧版本即可。设置保存在你的用户文件夹里，不会丢失。

::: warning 更新检查分不清候选版本
更新检查只比较 6.0.0 这样的版本号。OpenDevelop 5.9.8 会收到 6.0.0 的更新提示；但 6.0.0 的候选版本会显示已是最新版本，即使已经有更新的候选版本或 6.0.0 正式版。请直接查看[发布页面](https://github.com/lextudio/OpenDevelop/releases)。
:::

如果是在 Windows 上用 `OpenDevelop-setup.exe` 安装的，再运行一次就能更新。要卸载，请打开 Windows 的**设置 > 应用**。

<a id="language-of-the-ide"></a>

## 界面语言

在 **Tools > Options > General > UI Language** 里选择菜单和窗口的语言。界面已经是中文时，这一页叫**工具 > 选项 > 常规 > 用户界面语言(UI)**。除英文外共有 20 种语言，包括简体中文和繁体中文。

从 6.0.0 RC5 起，所有语言的翻译都是完整的；更早的版本有部分文字显示为英文。很多译文由 AI 翻译，还没有经过母语者校对。发现翻译有误或不通顺，请到[简体中文翻译反馈](https://github.com/lextudio/OpenDevelop/issues/57)留言，可以直接写中文。

下一步：[第一个项目](first-project.md)。
