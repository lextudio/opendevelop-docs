---
title: '免费开源的 C# 和 .NET 调试器'
description: 在 Windows、macOS 和 Linux 上调试 .NET 程序：条件断点、日志断点、附加到进程、反编译源码，并可同时调试多个程序。
---

# 调试 .NET 程序

OpenDevelop 可以在 Windows、macOS 和 Linux 上调试 .NET 程序。它的调试器是 [SharpDbg](https://github.com/MattParkerDev/sharpdbg)，这是 Matt Parker 用 C# 编写的开源项目。OpenDevelop 使用的是加入了自己改动的[分支](https://github.com/lextudio/sharpdbg)。

![程序停在断点处，并显示变量](../manual/images/debugging.png)

## 可以做什么 {#what-you-can-do}

- 在某一行停下，或只在满足条件、达到命中次数时停下。断点也可以只写日志而不停下。
- 单步执行、运行到光标处、设置下一条要执行的语句。
- 查看变量、监视、调用堆栈和线程，并计算表达式。
- 附加到正在运行的 .NET 程序。
- 库没有符号时，打开反编译的源码。
- 使用 `launchSettings.json` 里的启动配置。

## 选择合适的工具 {#jobs}

| 你想要 | 使用 |
|---|---|
| 读代码时看到变量的值 | 程序暂停时，值会显示在用到它的行后面，变化过的值颜色不同 |
| 只在关键时刻停下 | 带条件或命中次数的断点，或等待另一个断点的断点 |
| 查看没有源代码的库 | [反编译的代码](decompiler.md)，可以设置断点 |
| 跟踪已经在运行的程序 | **调试 > 附加到进程** |
| 同时调试客户端和服务器 | [多个启动项目](../manual/several-projects.md) |
| 查明程序为什么崩溃 | **调试 > 调试内存转储** |
| 调试单个文件 | [不用项目的 C# 文件](csharp-scripts.md) |
| 在手机上调试 | [Android 和 iOS 应用](mobile.md) |

前两项、内存转储和反编译的代码需要 6.0.0 或更高版本。

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## 6.0.0 新增 {#new-in-6-0-0}

其中大部分我在 macOS 上用 6.0.0 的测试版试过。[调试](../manual/debugging.md#more-debugger-windows)写明了哪些可用、哪些不可用。在 Linux 上只检查了基本的调试。

- 同时调试多个程序，例如[多个启动项目](../manual/several-projects.md)。
- 在 Chromium 浏览器里调试 Blazor WebAssembly 页面的代码。
- 安装 Aspire 插件后，调试 [Aspire](../manual/aspire.md)应用的各个服务。

- 更多调试器窗口：自动窗口、任务、并行堆栈、并行监视、内存、寄存器、反汇编、快速监视和堆栈跟踪资源管理器。
- 正在运行的 WPF 程序的实时可视化树。
- 调试时修改值，在变量窗口和工具提示中都可以。
- 函数断点、临时断点和依赖断点，断点分组、快照点、逐语句执行特定函数、运行到点击处和强制运行到光标处。
- 用重新附加到进程再次附加到上一个程序。
- 行下方的异常卡片、PerfTips、固定的数据提示，以及 JSON 和图像的可视化工具。
- 在反编译器之前，先找库的原始符号和源码。
- 用**调试 > 调试内存转储**打开内存转储。
- [调试没有源代码的代码](../manual/debugging.md#decompiled-code)：在反编译的库中设置断点和单步执行。

命令和快捷键见手册的[调试](../manual/debugging.md)。

## 不支持 {#not-supported}

不支持调试 .NET Framework 程序。
