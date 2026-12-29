---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon：熟悉的 WPF，更多可能'
titleTemplate: false
description: 使用熟悉的 WPF 编程模型和 XAML，为桌面、移动端和 Web 探索 .NET 应用开发。
hero:
  name: OpenAvalon
  text: 熟悉的 WPF，更多可能。
  tagline: 一套熟悉的应用模型，面向桌面、移动端和 Web。WPF 和 Windows Forms 的开源发行版，由 LeXtudio 维护。
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon 山岛图标
  actions:
    - theme: brand
      text: 获取开发包
      link: /zh-hans/ui-framework/use-openavalon
    - theme: alt
      text: 查看源代码
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: 项目介绍
      link: /zh-hans/openavalon/introducing
features:
  - title: 熟悉的 WPF
    details: 用熟悉的 XAML、控件、布局、样式和数据绑定构建 .NET 应用。
  - title: 跨越平台
    details: 使用统一版本的开发包，探索 Windows、macOS、Linux、iOS、Android 和 WebAssembly。
  - title: 编译时 XAML
    details: XAML 源生成器在构建时生成代码，并支持类型化绑定路径。
  - title: NativeAOT
    details: 对受支持的应用路径进行提前编译，探索原生部署。
  - title: 实际应用
    details: OpenDevelop 使用 OpenAvalon，将基于 WPF 的 IDE 带到 Windows、macOS 和 Linux。
    link: /zh-hans/openavalon/showcase
    linkText: 查看应用案例
  - title: 开放开发
    details: OpenAvalon 建立在微软开源的 WPF 和 Windows Forms，以及 LibreWPF、LibreWinForms 和 ProGPU 的基础上，由 LeXtudio 维护，并加入自己的设计和补丁。
---

## 应用案例 {#showcase}

**OpenDevelop** 是一个完整的 C# 和 .NET IDE，带有可视化设计器、调试器和终端。它源自只能在 Windows 上运行的 SharpDevelop，有了 OpenAvalon，可以在 Windows、macOS 和 Linux 上运行。

[![OpenDevelop 和它的 WPF 设计器](../manual/images/designer.png)](/zh-hans/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer** 是 2014 年为 .NET Framework 编写的 WPF 程序，现在也可以在 Linux 和 macOS 上运行。

[![Rehosted Workflow Designer 停在流程图的断点上](/openavalon/showcase/rehosted-workflow-designer.png)](/zh-hans/openavalon/showcase#rehosted-workflow-designer)

*图片：Andrei Oros。*

[进一步了解这些应用](/zh-hans/openavalon/showcase)

## 开始探索 {#start-exploring}

OpenAvalon 开发包以预览版本发布在 nuget.org。功能和应用兼容性因平台而异。阅读[安装指南](/zh-hans/ui-framework/use-openavalon)，查看[项目介绍](/zh-hans/openavalon/introducing)和[示例](https://github.com/lextudio/openavalon/tree/main/samples)。

## 一个视图，更多平台 {#one-view-many-places}

OpenAvalon 把 WPF 应用程序模型带到桌面以外。它的 SDK 把框架、各平台的原生宿主和图形组件放在同一套协调一致的版本中发布。[查看示例应用](https://github.com/lextudio/openavalon/tree/main/samples)。

![OpenAvalon 健康演示运行在 macOS、iOS、Android 和 Web 上](/openavalon/poster-preview184.png)

图中展示同一个 XAML 健康示例，拍摄于较早的 OpenAvalon 预览版本；浏览器使用 WebGPU。示例数据为虚构，不提供医疗建议。它改编自跨平台的 XsgApp 示例。

OpenAvalon 与微软没有关联，也未获得微软的认可。
