# 迁移 WPF 或 Windows Forms 程序

对很多程序来说，迁移到 [OpenAvalon](openavalon.md) 只需改项目文件里的一行。本页在 OpenDevelop 中用两个小示例演示。截图来自 macOS。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[让 WPF 或 Windows Forms 程序在各个系统上运行](../manual/walkthroughs/move-to-openavalon.md)。
<!-- /walkthroughs -->

## 开始之前 {#before-you-start}

- 使用 OpenDevelop 6.0.0 或更高版本。
- 提交你的工作，以便可以退回。
- 项目文件必须是 SDK 样式：第一行指定了一个 `Sdk`。旧项目请先在 Windows 上[转换](../manual/projects.md#sdk-style)。
- 项目必须面向 .NET 10 或 .NET 11。如果它面向 .NET Framework 或更旧的 .NET，请先在 Windows 上升级，并确认仍能正常工作。
- 查看[需要更多工作的部分](#what-needs-more-work)里列出的内容。

## WPF {#wpf}

示例是 [TipCalculator](../../ui-framework/samples/TipCalculator)，一个带文本框、滑块和数据绑定的窗口。

### 1. 打开项目 {#1-open-the-project}

选择**文件 > 打开 > 项目/解决方案**，选中 `TipCalculator.csproj`。在 macOS 和 Linux 上，`MainWindow.xaml` 的设计视图会提示它无法显示面向微软 WPF 的项目：

![设计视图提示该项目使用仅能在 Windows 上运行的微软 WPF](images/wpf-before.png)

**生成 > 生成解决方案**在那里同样会失败。**错误列表**面板提示，面向 Windows 的项目无法在此操作系统上生成。在 Windows 上两者都可以。

### 2. 更改 SDK {#2-change-the-sdk}

在**项目**面板中右键单击项目，选择**编辑项目文件**。只改第一行，其他不动：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.227">
```

保存文件。OpenDevelop 会重新加载项目。

![项目文件的新第一行，下方是上次生成的错误](images/wpf-project-file.png)

目标框架仍是 `net10.0-windows`，`UseWPF` 也保留。程序仍然可以在所有系统上运行。

### 3. 生成并查看窗口 {#3-build-and-look-at-the-window}

选择**生成 > 生成解决方案**。第一次生成会下载 OpenAvalon。之后 `MainWindow.xaml` 的设计视图会显示窗口，下方一行写明是 OpenAvalon：

![设计视图显示小费计算器的窗口](images/wpf-after.png)

### 4. 运行 {#4-run-it}

选择**调试 > 运行（不调试）**。XAML 和 C# 文件与之前完全相同。

## Windows Forms {#windows-forms}

示例是 [Notes](../../ui-framework/samples/Notes)，一个带文本框、按钮和列表的窗体。步骤相同，改的也是同一行：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.227">
```

`UseWindowsForms` 和目标框架保持不变。

生成之后，设计视图显示窗体：

![设计视图显示笔记程序的窗体](images/winforms-after.png)

## 包含多个项目的解决方案 {#solutions-with-several-projects}

在解决方案文件夹中的 `global.json` 文件里统一写一次版本号：

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.227"
  }
}
```

之后各项目使用不带版本号的 `Sdk="OpenAvalon.Sdk"`。如果已经有 `global.json`，把 `msbuild-sdks` 部分添加进去即可。修改每个使用 WPF 或 Windows Forms 的项目。两者都不使用的项目保持原样。

## 如果编辑器仍显示错误 {#if-the-editor-still-shows-errors}

生成解决方案。在生成下载好包并创建缺少的代码之前，编辑器可能会把新 SDK 的类型和其他名称标记为错误。

## 需要更多工作的部分 {#what-needs-more-work}

能生成的程序并不等于完成了。以下部分依赖 Windows，请逐一检查：

| 你的程序使用 | 预期情况 |
|---|---|
| 通过 `DllImport` 调用的 Windows 函数、窗口句柄（`HWND`）或 COM | 它们在 macOS 和 Linux 上不存在。请替换，或仅在 Windows 上调用。 |
| `D3DImage`、Direct3D 或窗口内的原生控件 | 无法移植。请规划替代方案。 |
| WPF 程序的打印 | 在 macOS 和 Linux 上使用 CUPS。请用你自己的文档测试。 |
| Windows 窗体程序的打印 | 只能在 Windows 上使用。从 12.0.0-preview.225 起，打印预览在 macOS 和 Linux 上也能打开，但其中的**打印**按钮在那里会失败。 |
| `NotifyIcon`，通知区域里的图标 | 程序可以在 macOS 和 Linux 上运行，但那里不会显示图标。不要让它成为打开或关闭窗口的唯一方法。 |
| `RenderTargetBitmap`，例如用于把窗口保存为图片 | 在 macOS 上用一个小程序试过，可以使用。请在其他系统上测试。 |
| 屏幕阅读器和其他辅助工具 | Windows 和 macOS 上部分支持，Linux 上还没有。 |
| 第三方公司的库 | 很多无需改动即可工作。请逐一测试，尤其是自身会调用 Windows 的库。 |
| 文件路径 | 使用 `Path.Combine`。大多数 Linux 系统上文件名区分大小写。 |

各部分的状态见 [OpenAvalon 提供什么](openavalon.md#what-openavalon-provides)。

然后在你想支持的每个系统上测试程序。

如果某功能在微软版本上可用而在这里不行，请附上能复现问题的小程序[提交 issue](README.md#getting-help)。

我在搭载 Apple 芯片的 macOS 上，用 OpenDevelop 6.0.0 的测试版，通过 IDE 的自动化功能试过两个示例：使用 .NET 11 时，可以生成、在设计器中打开并启动；使用 .NET 10 时，可以生成和启动。当时使用的是 12.0.0-preview.220；使用 12.0.0-preview.227 时，我只生成过它们。没有试过 Windows 和 Linux。
