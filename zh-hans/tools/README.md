---
title: 'OpenDevelop 工具：建立在 IDE 之上的独立应用'
description: OpenWharf、OpenDecompile 和 OpenProbe 是单一用途的应用，不带 IDE 就能运行一个 OpenDevelop 扩展。本页说明每个应用是什么，以及它们目前的状态。
---

# 独立工具 {#standalone-tools}

OpenWharf、OpenDecompile 和 OpenProbe 是小应用，各做一件事。每个应用都是一个也能在 IDE 中加载的 OpenDevelop 插件，单独启动，有自己的名称和图标，只显示它需要的窗口。你不需要 IDE，这些应用也不与它共用设置。

| 应用 | 用途 |
|---|---|
| [OpenWharf](openwharf.md) | 管理容器、镜像、卷和网络，并编辑 Dockerfile 和 Compose 文件 |
| [OpenDecompile](opendecompile.md) | 打开 .NET 程序集，像 ILSpy 一样把它们读成 C# |
| [OpenProbe](openprobe.md) | 分析 .NET 程序的性能，抓取堆快照和内存转储，并打开抓取的文件 |

## 这些应用的状态 {#state-of-these-apps}

这些应用都是新的，我只在本机上运行过：

- 只在 Apple 芯片的 macOS 上生成并试过。Windows 和 Linux 没有试过。
- 目前还没有发布版会生成它们，也没有可下载的内容。有变化时，本页会写明。
- 一个构建解压后约 180 到 200 MB，因为每个应用都带着自己的 .NET 运行时。打包后约 50 MB。

OpenDevelop 6.0 里有同样的功能，以插件的形式提供。[Dockerfile 高亮和补全](../manual/dockerfile.md)、[用 OpenDevelop 代替 ILSpy](../manual/ilspy.md) 和[附加插件](../manual/extra-addins.md)这几页介绍了它们。

## 它们如何制作 {#how-they-are-made}

这类应用是带有一个产品文件的 OpenDevelop 窗口和插件加载器，产品文件写明应用的名称、图标，以及它显示 IDE 的哪些部分。功能来自扩展，就是 IDE 加载的同一个扩展。设计见 [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md)（英文），它是实验性的。每个应用的“关于”对话框都会写明 OpenDevelop 是它的宿主。
