# UI 框架

OpenAvalon 将熟悉的 WPF 应用模型带到桌面、移动端和浏览器。OpenDevelop 使用 OpenAvalon，让基于 WPF 的 IDE 在 Windows、macOS 和 Linux 上运行。OpenAvalon 是预览软件，请先在目标平台上测试自己的应用。

[探索 OpenAvalon](/zh-hans/openavalon/)，了解它在每个平台上提供什么。

## 从这里开始 {#start-here}

1. [第一个 OpenAvalon 程序](first-program.md)：创建一个小程序，在你的系统上运行。
2. [迁移 WPF 或 Windows Forms 程序](migrating.md)：一步步修改现有项目。
3. [OpenAvalon](openavalon.md)：它提供什么，包括 XAML 编译、移动端和浏览器宿主、辅助功能和打印。
4. [使用 OpenAvalon 包](use-openavalon.md)：添加包源并启用 XAML 源生成器。

## 它由什么组成 {#what-it-is-made-of}

OpenAvalon 在 Windows、macOS 和 Linux 上运行 WPF 程序和 Windows Forms 程序，在 iOS、Android 和浏览器（WebAssembly）中运行 WPF 程序。一个程序可以用 WPF、Windows Forms 或两者。它们底下的图形引擎用 Metal、Vulkan 或 Direct3D 12 绘制，在浏览器中用 WebGPU。你通常不需要自己选择这些部分：`OpenAvalon.Sdk` 会把它们带进来。

OpenAvalon 与 OpenDevelop 一样由 LeXtudio 维护。它自己的代码使用 [MIT 许可证](https://github.com/lextudio/openavalon/blob/main/LICENSE)（英文）。它包含的项目及其许可证列在[第三方声明](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md)（英文）中。

## 它从哪里来 {#where-it-comes-from}

OpenAvalon 整合了 Wiesław Šoltés 的三个开源项目的代码：LibreWPF、LibreWinForms 和 ProGPU。它们使用 MIT 许可证，我们很感谢。LeXtudio 加入自己的设计和补丁，吸收这些项目的新成果，把自己的改动提交回去，并发布彼此配套的包。

## 与微软的 WPF 和 Windows Forms 相比 {#compared-with-microsofts-wpf-and-windows-forms}

| | 微软 | OpenAvalon |
|---|---|---|
| 系统 | Windows | Windows、macOS 和 Linux |
| 状态 | 受支持的产品 | 预览版 |
| 是否为 .NET SDK 的一部分 | 是 | 否，项目文件指定 `OpenAvalon.Sdk` 包 |
| 打印和辅助功能 | 支持 | 因发行版和平台而异；见 [OpenAvalon](openavalon.md) |

OpenDevelop 两者都支持。新项目可以考虑直接从 `OpenAvalon.Sdk` 开始，即使程序首先面向 Windows：它与 OpenDevelop 配合得最好。IDE 自带项目模板，设计视图在 Windows、macOS 和 Linux 上都能用，程序以后也可以在其他系统上运行。怎样开始见[第一个 OpenAvalon 程序](first-program.md)。

如果你需要的是受支持的产品，而不是预览版，请选择微软的版本。使用微软版本的项目，其设计视图仅在 Windows 上可用。

## 获取帮助 {#getting-help}

欢迎以 [OpenDevelop 的 GitHub issue](https://github.com/lextudio/OpenDevelop/issues) 的形式提问、提建议和报告缺陷，无论它们与 IDE 有关还是与 OpenAvalon 有关。请注明包版本、操作系统和架构，以及可复现问题的小程序。
