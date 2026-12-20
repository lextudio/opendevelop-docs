# 迁移 WPF 或 Windows Forms 程序

对很多程序来说，迁移只需改项目文件里的一两行。本页在 OpenDevelop 中用两个小示例演示。截图来自 macOS。

## 开始之前 {#before-you-start}

- 使用 OpenDevelop 6.0.0 或更高版本。
- 提交你的工作，以便可以退回。
- 项目文件必须是 SDK 风格：第一行指定了一个 `Sdk`。旧项目请先在 Windows 上转换。
- 项目必须面向 .NET 10。如果它面向 .NET Framework 或更旧的 .NET，请先在 Windows 上升级，并确认仍能正常工作。
- 查看[需要更多工作的部分](#what-needs-more-work)里列出的内容。

## WPF {#wpf}

示例是 [TipCalculator](../../ui-framework/samples/TipCalculator)，一个带文本框、滑块和数据绑定的窗口。

### 1. 打开项目 {#1-open-the-project}

选择**文件 > 打开 > 项目/解决方案**，选中 `TipCalculator.csproj`。在 macOS 和 Linux 上，`MainWindow.xaml` 的设计视图会提示它无法显示面向微软 WPF 的项目：

![设计视图提示该项目使用仅能在 Windows 上运行的微软 WPF](../../ui-framework/images/wpf-before.png)

**生成 > 生成解决方案**在那里同样会失败。**错误列表**面板提示，面向 Windows 的项目无法在此操作系统上生成。在 Windows 上两者都可以。

### 2. 更改 SDK {#2-change-the-sdk}

在**项目**面板中右键单击项目，选择**编辑项目文件**。只改第一行，其他不动：

```xml
<Project Sdk="LibreWPF.Sdk/0.1.0-preview.69">
```

![项目文件的新第一行，下方是上次生成的错误](../../ui-framework/images/wpf-project-file.png)

保存文件。OpenDevelop 会重新加载项目。目标框架仍是 `net10.0-windows`，`UseWPF` 也保留。

### 3. 生成并查看窗口 {#3-build-and-look-at-the-window}

选择**生成 > 生成解决方案**。第一次生成会下载 LibreWPF。现在 `MainWindow.xaml` 的设计视图显示出窗口，下方一行写明是 LibreWPF：

![设计视图显示小费计算器的窗口](../../ui-framework/images/wpf-after.png)

### 4. 运行 {#4-run-it}

选择**调试 > 运行（不调试）**。XAML 和 C# 文件与之前完全相同。

## Windows Forms {#windows-forms}

示例是 [Notes](../../ui-framework/samples/Notes)，一个带文本框、按钮和列表的窗体。步骤相同，但要改两行：

```xml
<Project Sdk="LibreWinForms.Sdk/0.1.0-preview.69">
```

```xml
<TargetFramework>net10.0</TargetFramework>
```

目标框架去掉了 `-windows`。如果忘了这一点，生成会停止并报错 `LWFTFM001`。

生成之后，设计视图显示窗体：

![设计视图显示笔记程序的窗体](../../ui-framework/images/winforms-after.png)

## 包含多个项目的解决方案 {#solutions-with-several-projects}

在解决方案文件夹中的 `global.json` 文件里统一写一次版本号：

```json
{
  "msbuild-sdks": {
    "LibreWPF.Sdk": "0.1.0-preview.69",
    "LibreWinForms.Sdk": "0.1.0-preview.69"
  }
}
```

之后各项目使用不带版本号的 `Sdk="LibreWPF.Sdk"`。如果已经有 `global.json`，把 `msbuild-sdks` 部分添加进去即可。修改每个使用 WPF 或 Windows Forms 的项目。两者都不使用的项目保持原样。

## 如果编辑器仍显示错误 {#if-the-editor-still-shows-errors}

生成解决方案。在生成下载好包并创建缺少的代码之前，编辑器会把新 SDK 的类型，以及 WPF 项目中的 `InitializeComponent` 标记为错误。

## 需要更多工作的部分 {#what-needs-more-work}

能生成的程序并不等于完成了。以下部分依赖 Windows，请逐一检查：

| 你的程序使用 | 预期情况 |
|---|---|
| 通过 `DllImport` 调用的 Windows 函数、窗口句柄（`HWND`）或 COM | 它们在 macOS 和 Linux 上不存在。请替换，或仅在 Windows 上调用。 |
| `D3DImage`、Direct3D 或窗口内的原生控件 | 无法移植。请规划替代方案。 |
| 打印 | 尚未完成。在 Windows 之外，打印对话框会返回而不打印。 |
| `RenderTargetBitmap`，例如用于把窗口保存为图片 | 在 `0.1.0-preview.69` 版本上，macOS 下会失败。 |
| 屏幕阅读器和其他辅助工具 | 尚未完成。 |
| 第三方公司的库 | 很多无需改动即可工作。请逐一测试，尤其是自身会调用 Windows 的库。 |
| 文件路径 | 使用 `Path.Combine`。大多数 Linux 系统上文件名区分大小写。 |

LibreWPF 更详细地说明了[打印、辅助功能和 NativeAOT 的限制](https://github.com/wieslawsoltes/LibreWPF/blob/progpu-rendering-port/docs/nativeaot-accessibility-printing.md)（英文）。

然后在你想支持的每个系统上测试程序。在 Linux 上，LibreWPF 使用 X11，在 Wayland 会话中也是如此；其 [README](https://github.com/wieslawsoltes/LibreWPF#linux-windowing-behavior)（英文）解释了原因以及如何更改。

如果某功能在微软版本上可用而在这里不行，请附上能复现问题的小程序[提交 issue](README.md#getting-help)。
