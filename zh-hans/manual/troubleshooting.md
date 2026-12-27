# 故障排除

找到对应的症状，然后跟着链接走。每一条描述的都是 OpenDevelop 目前实际会发生的情况。

## 生成不启动，或一开始就失败 {#the-build-does-not-start-or-it-fails-at-once}

- **解决方案处于受限模式。** OpenDevelop 不信任的解决方案可以阅读和编辑，但不能生成、运行、调试或测试。选择**工具 > 工作区信任**信任它的文件夹。参见[第一个项目](first-project.md#open-a-project-you-already-have)。
- **项目需要更新的 .NET。** 生成使用**工具 > 选项 > 常规 > .NET SDK** 里选定的 SDK。如果项目面向的 .NET 版本不受这个 SDK 支持，请换一个 SDK，或用**添加自定义路径**选择某个文件夹里的 SDK。参见[安装 OpenDevelop](installation.md#choose-the-net-sdk) 和[生成](building.md)。
- **项目文件是旧格式。** OpenDevelop 只支持 SDK 样式的项目。参见[如何识别和转换旧项目](projects.md#sdk-style)。

## 第一次生成耗时很长 {#the-first-build-takes-a-long-time}

项目第一次生成时要下载 NuGet 包，可能需要几分钟。使用 OpenAvalon 的项目还要下载它的包。以后的生成会很快。参见[生成](building.md#packages)。

## 编辑器标出了生成时并不存在的错误 {#the-editor-marks-errors-that-the-build-does-not-have}

第一次生成之前，编辑器会标出它暂时找不到的类型，以及 WPF 项目里的 `InitializeComponent`。生成过程会下载包并创建缺少的代码，之后这些标记就会消失。请生成解决方案。参见[第一个 OpenAvalon 程序](../ui-framework/first-program.md)。

## 设计视图是空白的，或提示无法绘制 {#the-design-view-is-empty-or-says-it-cannot-draw}

- **从未生成过的程序没有内容可显示。** 请先生成解决方案。参见[可视化设计器](designers.md)。
- **在 macOS 和 Linux 上，使用 Microsoft WPF 的程序无法绘制。** 设计视图会这样提示。请把项目改为使用 OpenAvalon。参见[迁移 WPF 或 Windows 窗体程序](../ui-framework/migrating.md)。

- **Windows 窗体只显示方框，不显示控件。** 在较慢的计算机上，对于使用 OpenAvalon 的项目，启动 IDE 后打开的第一个窗体可能一直显示为线框。选择任意一个控件，窗体就会绘制出来。代码不受影响。这是 6.0.0 RC11 的已知问题。从 RC12 起，画面准备好后，窗体会自动绘制出来。

## “单元测试”面板没有显示测试，或无法运行它们 {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

该面板只通过 Microsoft.Testing.Platform 运行测试。用 .NET 10 的 xUnit、MSTest 或 NUnit 模板创建的项目使用较旧的 VSTest 运行器。参见[使用 Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)。

## 断点始终不命中 {#a-breakpoint-is-never-hit}

请生成 Debug 配置；如果上次生成之后代码改过，请重新生成。参见[调试](debugging.md#if-a-breakpoint-is-not-hit)。

## 某个文件里没有代码建议，或没有颜色 {#no-suggestions-or-no-colors-in-a-file}

文件的语言是按扩展名识别的，请先检查扩展名。处于受限模式的解决方案只有基本的语法高亮。参见[字体、颜色和主题](appearance.md)和 [HTML IntelliSense](html-intellisense.md)。

## 6.0 RC2 的已知问题 {#known-problems-in-60-rc2}

我在 macOS（Apple 芯片）上的 OpenDevelop 6.0 RC2 里遇到了这些问题。除非条目另有说明，每个问题都有一个我在该版本里试过的绕过办法。

- **新建解决方案时会询问是否信任它的文件夹。** 文件 > 新建 > 解决方案创建解决方案后，会在打开之前显示“您信任此文件夹的作者吗？”。绕过办法：选择**信任父文件夹**。这会信任你存放新项目的文件夹，之后在那里创建的解决方案打开时就不再询问。我在同一个文件夹里用两个新解决方案试过。参见[第一个项目](first-project.md#open-a-project-you-already-have)。
- **在选项里添加的标记不起作用。** 在**工具 > 选项 > 常规 > 任务列表**里，**添加**会把新标记放进列表，但**任务列表**面板不显示带该标记的注释，而且重启后标记就没了。绕过办法：用五个内置标记之一开头写注释，例如 `// TODO REVIEW: check this`。`// TODO now` 这样的注释被列出过；上面这段原文我没有试过。要查找你自定义的词，请使用**查找 > 在文件中查找**，范围设为整个解决方案；它找到了 `// REVIEW:` 注释。参见[错误和任务](problems.md#tags)。
- **带下划线的标签。** 同一个选项页的部分标签显示为 "_Token list" 和 "_Name"。这只是标签的显示问题，页面功能与上面描述的一致。
- **被截断的选项名称。** 在“新建项目”窗口的第二步，Console App 显示了选项 "Do not use top-level staten"。完整名称是 "Do not use top-level statements"。它是 `dotnet new console` 的 `--use-program-main` 选项，按 `dotnet new console --help` 的说明，它会生成带 `Main` 方法的 `Program` 类，而不是顶级语句。我没有勾选它创建过项目。

## 仍然解决不了 {#still-stuck}

请在 [GitHub](https://github.com/lextudio/OpenDevelop/issues) 上提交 issue。请写明你使用的版本（见**帮助 > 关于**）、操作系统和你做了什么。提问和建议也欢迎发在那里。
