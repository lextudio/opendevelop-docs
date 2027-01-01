# 故障排除

找到对应的症状，然后跟着链接走。每一条描述的都是 OpenDevelop 目前实际会发生的情况。

## 生成不启动，或一开始就失败 {#the-build-does-not-start-or-it-fails-at-once}

- **解决方案处于受限模式。** OpenDevelop 不信任的解决方案可以阅读和编辑，但不能生成、运行、调试或测试。选择**工具 > 工作区信任**信任它的文件夹。参见[第一个项目](first-project.md#open-a-project-you-already-have)。
- **项目需要更新的 .NET。** 生成使用**工具 > 选项 > 常规 > .NET SDK** 里选定的 SDK。如果项目面向的 .NET 版本不受这个 SDK 支持，请换一个 SDK，或用**添加自定义路径**选择某个文件夹里的 SDK。参见[安装 OpenDevelop](installation.md#choose-the-net-sdk) 和[生成](building.md)。
- **项目文件是旧格式。** OpenDevelop 只支持 SDK 样式的项目。参见[如何识别和转换旧项目](projects.md#sdk-style)。

## 生成因 MSB3086 和 al.exe 停止 {#al-exe}

在 Windows 上使用 [Visual Studio 的 MSBuild](installation.md#build-tools) 时，带有第二种语言资源（如 `Strings.de.resx`）的项目可能停止并报告 `MSB3086: Task could not find al.exe`。`al.exe` 属于 .NET Framework SDK 工具。在 OpenDevelop 之外用 MSBuild 也一样。任选一种办法：

- 用 Visual Studio 安装程序安装 .NET Framework SDK 工具。
- 在项目文件中加入下面的内容。这样 .NET SDK 会自己写出这些文件，不需要 `al.exe`：

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## 第一次生成耗时很长 {#the-first-build-takes-a-long-time}

项目第一次生成时要下载 NuGet 包，可能需要几分钟。使用 OpenAvalon 的项目还要下载它的包。以后的生成会很快。参见[生成](building.md#packages)。

## 编辑器标出了生成时并不存在的错误 {#the-editor-marks-errors-that-the-build-does-not-have}

第一次生成之前，编辑器可能会标出它暂时找不到的类型和其他名称。生成过程会下载包并创建缺少的代码，之后这些标记就会消失。请生成解决方案。参见[第一个 OpenAvalon 程序](../ui-framework/first-program.md)。

## 设计视图是空白的，或提示无法绘制 {#the-design-view-is-empty-or-says-it-cannot-draw}

- **从未生成过的程序没有内容可显示。** 请先生成解决方案。参见[可视化设计器](designers.md)。
- **在 macOS 和 Linux 上，使用 Microsoft WPF 的程序无法绘制。** 设计视图会这样提示。请把项目改为使用 OpenAvalon。参见[迁移 WPF 或 Windows 窗体程序](../ui-framework/migrating.md)。
- **项目使用的 OpenAvalon 比 IDE 的新。** 这时设计视图会请你更新 OpenDevelop。程序仍然可以生成和运行。参见[更新](installation.md#updates)。
- **Windows 窗体只显示方框，不显示控件。** 在较慢的计算机上，对于使用 OpenAvalon 的项目，启动 IDE 后打开的第一个窗体可能一直显示为线框。代码不受影响。画面准备好后，窗体会自动绘制出来。

## 在 Linux 上，消息框留在屏幕上 {#message-box-stays}

使用 X11 时，对话框上方的消息框在你选择**确定**之后可能仍然显示，直到打开下一个窗口。它已经不起作用，也不会丢失任何内容。这是 OpenDevelop 6.0.1 的已知限制。

## 在使用 Wayland 的 Linux 上窗口闪烁或一直黑屏 {#wayland}

从 6.0.1 起，在 Wayland 上窗口以新的方式显示，仅在使用 Mesa 驱动的 GNOME 上测试过。如果窗口闪烁、一直黑屏或停止刷新，请像下面这样启动 OpenDevelop，并把你的驱动和桌面环境[告诉我们](https://github.com/lextudio/OpenDevelop/issues)：

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

在 Wayland 上，热重载徽章中的 **实时可视化树** 按钮不会把 OpenDevelop 带到前台。请自行切换到它的窗口。

## 在 GNOME 上某个菜单或按键行为异常 {#gnome}

- 在桌面上单击后，打开的菜单仍保持打开。按 Esc 键关闭它。
- GNOME 自己占用了 Ctrl+Alt+F10。要使用**强制运行到光标处**，请在**工具 > 选项 > 常规 > 键盘**中另选一个按键。

## “单元测试”面板没有显示测试，或无法运行它们 {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

该面板只通过 Microsoft.Testing.Platform 运行测试。用 .NET 10 的 xUnit、MSTest 或 NUnit 模板创建的项目使用较旧的 VSTest 运行器。参见[使用 Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)。

## 断点始终不命中 {#a-breakpoint-is-never-hit}

请生成 Debug 配置；如果上次生成之后代码改过，请重新生成。参见[调试](debugging.md#if-a-breakpoint-is-not-hit)。

## 某个文件里没有代码建议，或没有颜色 {#no-suggestions-or-no-colors-in-a-file}

文件的语言是按扩展名识别的，请先检查扩展名。处于受限模式的解决方案只有基本的语法高亮。参见[字体、颜色和主题](appearance.md)和 [HTML IntelliSense](html-intellisense.md)。

<a id="known-problems-in-60-rc2"></a>

## 仍然解决不了 {#still-stuck}

请在 [GitHub](https://github.com/lextudio/OpenDevelop/issues) 上提交 issue。请写明你使用的版本（见**帮助 > 关于**）、操作系统和你做了什么。提问和建议也欢迎发在那里。
