---
title: '从 SharpDevelop 到 OpenDevelop：支持现在的 .NET'
description: OpenDevelop 在现在的 .NET 上延续 SharpDevelop，支持 Windows、macOS 和 Ubuntu。了解哪些保留、哪些替换，以及迁移前的注意事项。
---

# 从 SharpDevelop 迁移

OpenDevelop 是 SharpDevelop 的分支，创建于 2026 年 7 月，保留了全部代码历史。SharpDevelop 本身已停止开发。版本号也延续下来：SharpDevelop 5.1 之后，OpenDevelop 的第一个版本是 5.2。

## 保留的部分 {#what-stayed}

带各种面板的工作台、AvalonEdit 编辑器、WPF 和 Windows Forms 设计器，以及可以用插件扩展的结构。它依然免费开源。

## 变化的部分 {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| 系统 | Windows | Windows、macOS 和 Ubuntu；对[其他 Linux 发行版](../manual/installation.md#supported-systems)尽力而为 |
| 项目 | .NET Framework | 面向现在的 .NET 的 SDK 样式项目 |
| C# 和 Visual Basic | NRefactory | Roslyn |
| 调试器 | 自带，面向 .NET Framework | SharpDbg，面向 .NET |
| 设计器 | 在 IDE 进程内 | 在单独的进程里，出错不会拖垮 IDE |
| 插件 API | AddIn 树 | [OpenDevelop.Extensibility](../extensibility/README.md)，AddIn 树已弃用 |

## 迁移之前 {#before-you-switch}

- 先把 SharpDevelop 的项目改成 SDK 样式，并升级到现在的 .NET。OpenDevelop 只支持 [SDK 样式的项目](../manual/projects.md#sdk-style)，也不能调试 .NET Framework 程序。
- SharpDevelop 的插件需要修改才能使用，见[插件迁移说明](../extensibility/from-addin-tree.md)。

完整经过见[历史](../history/README.md)。

下一步：[安装 OpenDevelop](../manual/installation.md)。
