---
title: 'OpenDevelop 网页版、Android 平板版和 iPad 版'
description: 在 Chrome 或 Edge 里试用免费的 OpenDevelop IDE，什么都不用安装。Android 平板版和 iPad 版即将推出。这里介绍每个版本能做什么，以及暂不提供哪些功能。
---

# 网页版、Android 平板版和 iPad 版 {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop 也能直接在**网页**里运行：[ide.opendevelop.net](https://ide.opendevelop.net/) 提供下一个版本的预览。**Android 平板**版和 **iPad** 版即将推出。它们都是真正的 IDE，不是精简版：工作台、编辑器和 C# 服务与桌面版相同，界面由 [OpenAvalon](/zh-hans/openavalon/) 绘制。

::: info Android 平板版和 iPad 版尚未提供
这两个版本目前还不能下载，也没有确定发布日期。本页介绍的是开发版的情况，正式发布前可能会有变化。
:::

## 概览 {#at-a-glance}

| | 桌面版 | 网页版 | Android 平板版 | iPad 版 |
|---|---|---|---|---|
| 状态 | 已发布：[安装](../manual/installation.md) | 预览版：[打开](https://ide.opendevelop.net/) | 即将推出 | 即将推出 |
| 需要 | Windows、Apple 芯片的 macOS 或 Ubuntu，以及 .NET 11 | 电脑上的 Chrome 或 Edge | ARM64 平板，Android 11 或更高版本 | iPadOS 17 或更高版本 |
| 编辑 C#，带补全和错误提示 | 可以，也支持 Visual Basic | 可以，也支持 Visual Basic | 可以 | 可以 |
| 生成项目，还原 NuGet 包 | 可以 | 可以 | 可以 | 可以 |
| WPF 设计器 | 有 | 有 | 有 | 没有 |
| Windows 窗体设计器 | 有 | 有 | 没有 | 没有 |
| 运行和调试控制台、WPF 和 Windows 窗体程序 | 可以 | 可以 | 可以 | 可以 |
| 运行和调试 ASP.NET Core 程序 | [可以](../manual/web-projects.md) | 不可以 | 可以 | 可以 |
| 热重载 | [有](../manual/debugging.md#change-code-while-it-runs) | 没有 | 没有 | 没有 |
| 单元测试 | [有](../manual/unit-testing.md) | 没有 | 支持 xUnit.net v3 和 MSTest | 没有 |
| 发布程序 | [可以](../manual/web-projects.md#publish) | 不可以 | 没有试过 | 没有试过 |
| Git | 有，使用电脑上的 Git，可以连接任何服务器 | 有，就是 Git 本身，用于 GitHub 仓库 | 有，就是 Git 本身 | 有，使用应用内置的 Git |
| 与编程代理聊天 | [有](../manual/chat.md) | 没有 | 没有 | 没有 |
| 终端 | 有，使用系统自带的 shell | 有，提供一小组命令 | 有，使用 Android 自带的 shell | 有，提供一小组命令 |

## 网页版 {#in-the-browser}

打开 [ide.opendevelop.net](https://ide.opendevelop.net/) 就能用 IDE。什么都不用安装，连 .NET 也不用：网页自带 .NET SDK。

- **随时新建项目，试验想法：** 控制台程序、WPF 窗口、Windows 窗体或类库，C#、Visual Basic 和 F# 都可以，[不用登录，也不用准备什么](../manual/web.md#make-a-project)。
- **学习 C#，不用先配置电脑：** 初学者不用安装 Visual Studio、Visual Studio Code 或 .NET SDK，就能[编写、运行和调试第一个程序](../manual/web.md#learn-csharp)。
- **完全开源：**和整个 OpenDevelop 一样采用 MIT 许可证，任何人都可以获取[代码](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)、修改它，并运行自己的一份。
- **IDE 在网页里运行，不在服务器上。**IDE、编译器和你的程序都是 WebAssembly，运行在 Chrome 或 Edge 的沙盒里。服务器负责发送文件，并在你使用 Git 时把请求转发给 GitHub，[什么都不保存](../manual/web.md#open-source)。NuGet 包直接从 nuget.org 下载。
- **完整的开发过程：**创建、编辑、设计、生成、运行和调试。
- **用网址打开 GitHub 仓库：**`https://ide.opendevelop.net/open/<所有者>/<仓库>` 会克隆仓库并打开其中的解决方案。用 Git 提交和推送你的修改。使用 Git 需要[登录 GitHub](../manual/web.md#github-sign-in)，其他功能都不需要。
- **生成、运行和调试控制台程序，**支持 C#、Visual Basic 和 F#。条件断点、单步执行、调用堆栈、变量和异常都可以使用。
- **打开电脑上的文件夹。**两边的修改会互相同步。没有放在这类文件夹里的文件保存在浏览器中，关闭网页后也还在，直到你清除网站数据。
- **设计 WPF 窗口和 Windows 窗体**，适用于使用 [OpenAvalon](/zh-hans/openavalon/) 的项目，并在单独的标签页或窗口里运行和调试程序。

暂不提供的功能：聊天、热重载、`dotnet publish`，以及运行 ASP.NET Core 程序。F# 文件有语法着色，但没有补全。不支持 Firefox 和 Safari。第一次访问的下载量很大，打开项目时还会再下载 SDK；浏览器会把它们保存下来，供下次使用。

怎样开始、能运行哪些项目、文件保存在哪里，请看手册里的[网页版 OpenDevelop](../manual/web.md)。想自己决定何时更换版本，可以[把网页版放到自己的服务器上](../manual/web-server.md)。

## Android 平板版 {#on-an-android-tablet}

- **编辑和生成：**直接在平板上编辑和生成 C# 项目，可以使用 NuGet 包，不需要电脑，也不需要服务器。
- **用触摸设计 WPF 窗口：**从工具箱拖出控件、移动它、修改它的属性。
- **运行和调试：** 支持控制台、WPF、Windows 窗体和 ASP.NET Core 程序，以及 xUnit.net v3 和 MSTest 的单元测试。带窗口的程序运行时会盖住 IDE。
- **使用 Git 本身，** 在 IDE 和终端里都可以。
- **使用终端：**另有一排按键，提供屏幕键盘上没有的 Esc、Tab 和 Ctrl 等键。

暂不提供 Windows 窗体设计器、F# 项目、热重载、聊天，以及 C# 和 F# Interactive。

这里说的是在平板上使用 IDE。如果想用桌面版 IDE 开发 Android 应用，请看 [Android 和 iOS 应用](mobile.md)。

## iPad 版 {#on-the-ipad}

- **编辑、生成和运行：** 直接在 iPad 上处理控制台、WPF、Windows 窗体和 ASP.NET Core 程序。可以使用 NuGet 包，不需要电脑，也不需要服务器。
- **调试：** 可以使用断点、单步执行、调用堆栈和变量。带窗口的程序会在 IDE 旁边打开自己的窗口。
- **使用 Git：** 在 IDE 和终端里都可以，Git 是应用的一部分。
- **打开“文件”应用里的文件夹**，并修改其中的文件。
- **编辑 XAML**，带补全。

在 iPad 上，所有工作都必须在同一个应用里完成。因此没有设计器、F# 项目、单元测试、热重载和聊天，也不能安装插件。

## 试过的内容 {#what-was-tried}

Android 开发版在模拟器上运行过，还没有在真正的平板上试过；iPad 开发版在一台 iPadOS 17 的 iPad 上运行过。这些是开发者的测试结果，我没有为本页亲自使用这两个版本。网页版的公开网站，我在 Apple 芯片的 Mac 上用一个基于 Chromium 的浏览器试过：生成、运行并调试了 C# 的控制台程序和 WPF 程序，还用 C# 和 Visual Basic 各设计了一个 Windows 窗体。
