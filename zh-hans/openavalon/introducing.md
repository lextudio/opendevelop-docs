---
title: 认识 OpenAvalon
description: 了解 OpenAvalon：WPF 和 Windows Forms 的开源发行版，把熟悉的编程模型带到更多平台。
---

# 认识 OpenAvalon

**熟悉的 WPF，更多可能。**

OpenAvalon 是 WPF 和 Windows Forms 的开源发行版，由 LeXtudio 维护。它把 LibreWPF、LibreWinForms 和 ProGPU 这些开源项目整合在一起，并加入我们自己的设计和补丁，让开发者能在桌面、移动端和 Web 上运用已有的 XAML 和 .NET 经验。

## 从熟悉的地方出发 {#a-familiar-place-to-start}

使用 XAML、控件、布局、样式和数据绑定创建应用。探索 Windows、macOS 和 Linux 桌面，以及 iOS、Android 和浏览器中的 WebAssembly。同一个视图可以在多个目标之间共享，同时让应用适应各平台和屏幕。

OpenDevelop 使用 OpenAvalon，让基于 WPF 的 IDE 运行在 Windows、macOS 和 Linux 上。它是用 OpenAvalon 构建的一个应用；你的应用不依赖 OpenDevelop 也能使用 OpenAvalon。

## 探索更多可能 {#a-path-to-new-possibilities}

XAML 源生成器在构建时把 XAML 转换为代码，并支持类型化绑定路径；F# 项目也可以使用生成的 XAML。对于受支持的应用，NativeAOT 提供提前编译为原生程序的路径；浏览器宿主使用 WebGPU。

OpenAvalon 开发包目前是预览版本。API 兼容性、渲染、辅助功能、打印和部署能力因平台及应用而异；请测试项目实际需要的路径。移动端和浏览器开发需要对应的平台工作负载和工具。

## 开放地开发 {#built-in-the-open}

OpenAvalon 建立在微软开源的 WPF 和 Windows Forms，以及 LibreWPF、LibreWinForms 和 ProGPU 之上。我们吸收这些项目的新成果，也把自己的修复和改进提交回去。感谢它们的维护者和贡献者：没有他们，就没有 OpenAvalon。

OpenAvalon 自己的代码使用 [MIT 许可证](https://github.com/lextudio/openavalon/blob/main/LICENSE)（英文）。它包含的项目及其许可证列在[第三方声明](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md)（英文）中。

[获取开发包](/zh-hans/ui-framework/use-openavalon) · [查看源代码](https://github.com/lextudio/openavalon) · [探索示例](https://github.com/lextudio/openavalon/tree/main/samples)
