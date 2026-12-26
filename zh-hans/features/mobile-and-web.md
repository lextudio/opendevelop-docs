---
title: 'OpenDevelop 网页版和 Android 平板版'
description: 在 Chrome 或 Edge 里试用免费的 OpenDevelop IDE，什么都不用安装。Android 平板版即将推出。这里介绍两个版本能做什么，以及暂不提供哪些功能。
---

# Android 平板版和网页版

OpenDevelop 也能直接在**网页**里运行：[ide.opendevelop.net](https://ide.opendevelop.net/) 提供 6.0.0 RC11 的预览版。**Android 平板**版即将推出。两者都是真正的 IDE，不是精简版：工作台、编辑器和 C# 服务与桌面版相同，界面由 [OpenAvalon](/zh-hans/openavalon/) 绘制。**iPad** 版也已进入预研阶段。

::: info 平板版尚未提供
平板版目前还不能下载，也没有确定发布日期。本页介绍的是开发版的情况，正式发布前可能会有变化。
:::

## 概览 {#at-a-glance}

| | Android 平板版 | 网页版 |
|---|---|---|
| 状态 | 即将推出 | 预览版，不如桌面版稳定 |
| 需要 | ARM64 平板，Android 11 或更高版本 | 电脑上的 Chrome 或 Edge |
| 编辑 C#，带补全和错误提示 | 可以 | 可以，也支持 Visual Basic |
| 生成项目，还原 NuGet 包 | 可以 | 可以 |
| WPF 设计器 | 有 | 有 |
| 运行和调试生成的程序 | 不可以 | 控制台程序可以 |
| 终端 | 有，使用 Android 自带的 shell | 有，提供一小组命令 |

## 网页版 {#in-the-browser}

打开 [ide.opendevelop.net](https://ide.opendevelop.net/) 就能用 IDE。什么都不用安装，连 .NET 也不用：网页自带 .NET SDK。

- **一切都在网页里完成，不经过服务器。**编译器、生成过程和你的程序都在你电脑上的浏览器中运行。NuGet 包直接从 nuget.org 下载。
- **生成、运行和调试控制台程序，**支持 C#、Visual Basic 和 F#。条件断点、单步执行、调用堆栈、变量和异常都可以使用。
- **打开电脑上的文件夹。**两边的修改会互相同步。没有放在这类文件夹里的文件保存在浏览器中，关闭网页后也还在。
- **设计 WPF 窗口**，适用于使用 [OpenAvalon](/zh-hans/openavalon/) 的项目。

暂不提供的功能：Windows 窗体设计器、Git、聊天、热重载，以及运行 WPF、Windows 窗体或 ASP.NET Core 程序。F# 文件有语法着色，但没有补全。不支持 Firefox 和 Safari。第一次访问的下载量很大，打开项目时还会再下载 SDK；浏览器会把它们保存下来，供下次使用。

需要准备什么、文件保存在哪里，请看手册里的[网页版 OpenDevelop](../manual/web.md)。想自己决定何时更换版本，可以[把网页版放到自己的服务器上](../manual/web-server.md)。

## Android 平板版 {#on-an-android-tablet}

- **编辑和生成：**直接在平板上编辑和生成 C# 项目，可以使用 NuGet 包，不需要电脑，也不需要服务器。
- **用触摸设计 WPF 窗口：**从工具箱拖出控件、移动它、修改它的属性。
- **使用终端：**另有一排按键，提供屏幕键盘上没有的 Esc、Tab 和 Ctrl 等键。

Android 不允许应用启动其他程序。因此，在平板上不能运行或调试你生成的程序，也没有 Git、聊天和 Windows 窗体设计器。

这里说的是在平板上使用 IDE。如果想用桌面版 IDE 开发 Android 应用，请看 [Android 和 iOS 应用](mobile.md)。

## iPad 版 {#on-the-ipad}

这还处于预研阶段。我们正在研究怎样让 IDE 作为应用在 iPad 上运行，在那里所有工作都必须在同一个进程中完成。它最终能做什么、是否会发布，目前还不确定。

## 试过的内容 {#what-was-tried}

平板版的开发版在 Android 模拟器上运行过，还没有在真正的平板上试过。这是开发者的测试结果，我没有为本页亲自使用平板版。网页版的一个开发版，我在 Apple 芯片的 Mac 上用 Chrome 试过，但还没有试过公开的网站。
