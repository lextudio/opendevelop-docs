# OpenAvalon

[OpenAvalon](/zh-hans/openavalon/) 是由 LeXtudio 开发的开源 .NET UI 框架。它将熟悉的 WPF 应用模型带到桌面、移动端和浏览器。OpenDevelop 使用 OpenAvalon，其他应用也可以独立使用它。开发包是预览版本，兼容性取决于应用和平台。

OpenAvalon 建立在微软 WPF 以及 LibreWPF、LibreWinForms 和 ProGPU 的工作之上。感谢这些项目的维护者和贡献者打下的基础。

## 用 OpenAvalon 还是 nuget.org 上的包？ {#openavalon-or-the-packages-on-nugetorg}

OpenAvalon 独立开发，并以 `OpenAvalon.*` 包名发布在 GitHub Packages。nuget.org 上的 LibreWPF 和 LibreWinForms 是独立发布的版本。请选择适合项目的包，并遵循相应项目的安装和兼容性说明。OpenDevelop 使用 OpenAvalon 包。

## 文字如何绘制 {#how-text-is-drawn}

在可移植平台上，OpenAvalon 图形栈使用可用的平台和渲染路径绘制文字。字体和输入法的可用性因平台而异。OpenDevelop 的设置见[字体、颜色和主题](../manual/appearance.md#editor-font)。

## 扩展能力 {#features-that-are-not-in-the-main-projects}

- **XAML 源生成器：**在构建时将 XAML 编译为代码，并在指定数据类型时支持类型化绑定路径。
- **NativeAOT：**结合编译时 XAML，探索受支持应用路径的原生发布；并非所有 WPF 功能和依赖都适合裁剪或 AOT。
- **F#：**在 F# 项目中使用生成的 XAML。
- **移动端和浏览器：**使用 SDK 的 iOS、Android 和浏览器入口运行共享应用。浏览器渲染使用 WebGPU。
- **辅助功能：**平台桥接将 WPF 自动化对等体连接到原生辅助功能 API；覆盖范围因平台而异，请使用目标辅助技术测试应用。

请参阅 [OpenAvalon 示例](https://github.com/lextudio/openavalon/tree/main/samples)了解具体配置。

## 获取包 {#get-the-packages}

[使用 OpenAvalon 包](use-openavalon.md)介绍包源、SDK 版本和 XAML 源生成器。

## 报告问题 {#report-a-problem}

请在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue，并注明包版本、操作系统、架构和可复现问题的小程序。
