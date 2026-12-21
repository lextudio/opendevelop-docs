# UI 框架

OpenAvalon 将熟悉的 WPF 应用模型带到桌面、移动端和浏览器。OpenDevelop 使用 OpenAvalon，让基于 WPF 的 IDE 在 Windows、macOS 和 Linux 上运行。OpenAvalon 是预览软件，请先在目标平台上测试自己的应用。

[探索 OpenAvalon](/zh-hans/openavalon/)，或继续阅读它与 LibreWPF、LibreWinForms 和 ProGPU 的关系。

## 从这里开始 {#start-here}

1. [第一个 LibreWPF 程序](first-program.md)：创建一个小程序，在你的系统上运行。
2. [迁移 WPF 或 Windows Forms 程序](migrating.md)：一步步修改现有项目。
3. [OpenAvalon](openavalon.md)：基于 LibreWPF 开展的工作，包括 XAML 编译、移动端宿主和辅助功能。
4. [使用 OpenAvalon 包](use-openavalon.md)：添加包源并启用 XAML 源生成器。

## 四个项目 {#the-four-projects}

![程序使用 LibreWPF、LibreWinForms 或两者兼用。两者都用 ProGPU 绘制，而 ProGPU 使用 Metal、Vulkan 或 Direct3D 12。](../../ui-framework/diagrams/projects.svg)

| 项目 | 是什么 |
|---|---|
| [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) | 适用于 Windows、macOS 和 Linux 的 WPF |
| [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) | 适用于 Windows、macOS 和 Linux 的 Windows Forms |
| [ProGPU](https://github.com/wieslawsoltes/ProGPU) | 上述两者底层的图形引擎 |
| [OpenAvalon](https://github.com/lextudio/openavalon) | LeXtudio 独立维护的 UI 框架，建立在其他项目的工作之上 |

LibreWPF、LibreWinForms 和 ProGPU 由 Wiesław Šoltés 主导，它们的包发布在 [nuget.org](https://www.nuget.org/packages/LibreWPF.Sdk)（英文）上。OpenAvalon 与 OpenDevelop 一样由 LeXtudio 运营。本部分把前三者称为*主项目*。它们全部使用 MIT 许可证。

### LibreWPF {#librewpf}

LibreWPF 以微软 WPF 的源代码为起点。它保留了用 C# 编写的部分：布局、控件、数据绑定、样式和 XAML。Wiesław Šoltés 选择用 ProGPU 跨平台渲染这层 WPF。这是一个有力的架构选择：它建立在 WPF 现有的应用程序模型之上，同时给它配上跨平台的图形引擎。现有的 XAML、代码和库往往可以复用，不过兼容性取决于具体应用程序。

### LibreWinForms {#librewinforms}

LibreWinForms 对 Windows Forms 做了同样的事。它保留控件和应用程序模型，替换对 Windows 用户界面和 GDI+ 的调用。LibreWPF 和 LibreWinForms 可以在同一个程序中一起使用。

### ProGPU {#progpu}

ProGPU 用图形处理器绘制形状、文本和图像。它使用 WebGPU，后者运行在 Metal、Vulkan 和 Direct3D 12 之上。通常你不会直接使用 ProGPU：LibreWPF 和 LibreWinForms 会把它带进来。

## 与微软的 WPF 和 Windows Forms 相比 {#compared-with-microsofts-wpf-and-windows-forms}

| | 微软 | LibreWPF 和 LibreWinForms |
|---|---|---|
| 系统 | Windows | Windows、macOS 和 Linux |
| 状态 | 受支持的产品 | 预览版 |
| 是否为 .NET SDK 的一部分 | 是 | 否，项目文件指定一个 NuGet 包 |
| 打印和辅助功能 | 支持 | 因发行版和平台而异；见 [OpenAvalon](openavalon.md) |

如果你的程序只需在 Windows 上运行，请继续用微软的版本。OpenDevelop 两者都支持。使用微软版本的项目，其设计视图仅在 Windows 上可用。

## 获取帮助 {#getting-help}

欢迎以 GitHub issue 的形式提问、提建议和报告缺陷：

- 如果与 IDE 有关，或你不确定，请提到 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues)；
- 如果问题出现在上游 LibreWPF、LibreWinForms 或 ProGPU 的包上，请提到 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF/issues)、[LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms/issues) 或 [ProGPU](https://github.com/wieslawsoltes/ProGPU/issues)；
- 如果问题出现在 OpenAvalon 的包上，也请提到 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues)。
