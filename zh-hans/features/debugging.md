---
title: '免费开源的 C# 和 .NET 调试器'
description: 在 Windows、macOS 和 Linux 上调试 .NET 程序：条件断点、日志断点、附加到进程、反编译源码，并可同时调试多个程序。
---

# 调试 .NET 程序

OpenDevelop 可以在 Windows、macOS 和 Linux 上调试 .NET 程序。它的调试器是 [SharpDbg](https://github.com/MattParkerDev/sharpdbg)，这是 Matt Parker 用 C# 编写的开源项目。OpenDevelop 使用的是加入了自己改动的[分支](https://github.com/lextudio/sharpdbg)。

![程序停在断点处，并显示变量](../../manual/images/debugging.png)

## 可以做什么

- 在某一行停下，或只在满足条件、达到命中次数时停下。断点也可以只写日志而不停下。
- 单步执行、运行到光标处、设置下一条要执行的语句。
- 查看变量、监视、调用堆栈和线程，并计算表达式。
- 附加到正在运行的 .NET 程序。
- 库没有符号时，打开反编译的源码。
- 使用 `launchSettings.json` 里的启动配置。

## 6.0.0 RC5 新增

RC5 是下一个候选版本。

- 同时调试多个程序，例如[多个启动项目（英文）](../../manual/several-projects.md)。
- 在 Chromium 浏览器里调试 Blazor WebAssembly 页面的代码。
- 安装 Aspire 插件后，调试 [Aspire（英文）](../../manual/aspire.md)应用的各个服务。

命令和快捷键见手册的[调试（英文）](../../manual/debugging.md)。

## 不支持

不支持调试 .NET Framework 程序。
