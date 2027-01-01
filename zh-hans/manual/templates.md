# 项目类型和语言

**文件 > 新建 > 解决方案**打开“新建项目”窗口。其中的模板来自**工具 > 选项 > 常规 > .NET SDK** 里选定的 .NET SDK，所以列表就是该 SDK 下 `dotnet new list` 显示的内容。用 `dotnet new install` 添加的模板也会出现。

窗口分两步：先选模板，再给项目命名并设置。本页描述的是 macOS 上 OpenDevelop 6.0 的窗口。旧版本只有一个页面。

## 第 1 步：选择模板 {#step-1-choose-a-template}

![“新建项目”窗口的第一步，搜索结果缩小到 Console App](images/new-project.png)

每个模板都列出图标、说明，以及一行语言和标签，例如 `C# · F# · VB · Common · Console`。列表下方的一行显示当前展示了多少个模板。

- **搜索框。** 输入名称、短名称、说明或标签的一部分，例如 `console` 或 `blazor`。框里显示快捷键 Ctrl+E，我没有试过。输入 `console` 时，该行显示 "1 of 238 template(s) match."。IDE 使用其他语言时，如果 SDK 有译名，其模板会显示该语言的名称。这时搜不到英文名称，但仍可以用短名称搜索，例如 `console`、`classlib`、`xunit` 或 `webapi`。
- **左侧。** **项目类型**把列表缩小到一个分组：**控制台**、**桌面**、**Web**、**移动**、**库**、**测试**、**云和服务**、**AI** 或**其他**。**平台**把列表缩小到适用于 **Windows**、**macOS**、**Linux**、**Android**、**iOS**、**Mac Catalyst**、**浏览器**或 **Tizen** 的模板。**所有项目类型**显示全部；在本页所用的版本上共有 55 项。创建过项目之后，顶部会出现**最近使用**一项，列出你用过的模板。窗口也会记住你上次选的分组。
- **语言框。** 搜索框旁边的框按语言筛选，初始为**所有语言**。我无法确认它提供哪些选项，因为测试工具读不出它展开的列表。

选中一个模板后选择**下一步**。

## 第 2 步：设置项目 {#step-2-set-up-the-project}

![“新建项目”窗口第二步中的 Console App](images/new-project-configure.png)

标题写明模板及其语言，例如 "Configure your new project: Console App (C#)"。

1. 输入**项目名称**并检查**位置**，第一次使用时尤其要检查。除非你修改，**解决方案名称**会跟随项目名称。底部的**创建位置**一行显示将要创建的文件夹。
2. 保持勾选**创建解决方案的目录**，让解决方案文件放在单独的文件夹里。
3. **语言**显示模板的语言及 .NET 版本，例如 `C# (.NET 10)`。
4. 按需设置**模板选项**。它们是模板自身的选项。例如控制台应用提供 **Framework**、**Target framework override**、**Language version**、**Skip restore**、**Do not use top-level statements** 和 **Enable native AOT publish**。**其他模板选项（高级）**接受任何其他选项，写法与在 `dotnet new` 后面键入的一样。
5. 选择**创建**。项目名称为空时该按钮不可用。**上一步**回到第一步。

当我选择**创建**后，OpenDevelop 写出了 `HelloWorld.slnx` 和项目文件夹。打开解决方案之前，它询问我是否信任该文件夹；参见[第一个项目](first-project.md#open-a-project-you-already-have)。

## 非 .NET 项目 {#folder-projects}

从 6.0.1 起，“新建项目”还可以创建解决方案无法包含的项目，例如 Lazarus 项目。OpenDevelop 本身没有这类模板；它来自扩展，或是您用 `dotnet new install` 添加的模板。

对于这类模板，OpenDevelop 不写解决方案文件，并隐藏解决方案的字段。新项目以文件夹方式打开，与[打开文件夹](projects.md#open-a-folder)相同。保持选中**创建项目的目录**，项目会放在以其名称命名的文件夹中；取消选中后，文件直接放在所选位置。向已打开的解决方案添加项目时，不会列出这些模板。

如果您编写这类模板，请在其 `template.json` 中添加标记 `"opens": "folder"`。

## 哪种任务用哪个模板 {#which-template-for-which-job}

| 你想做 | 查找 |
|---|---|
| 命令行程序 | **控制台应用**（Console App） |
| 用于共享代码的库 | **类库**（Class Library） |
| Windows 桌面应用 | **WPF 应用程序**（WPF Application）或 **Windows 窗体应用**（Windows Forms App）；参见 [UI 框架](../ui-framework/README.md) |
| 面向 Windows、macOS 和 Linux 的 WPF 应用 | **WPF Application (OpenAvalon)**。在 macOS 上试过：可以生成、用 F5 启动，也能在设计器中打开 |
| 网站或服务 | **ASP.NET Core** 模板、**Blazor Web 应用**（Blazor Web App）、**Web API**、**辅助角色服务**（Worker Service） |
| 测试 | **xUnit**、**MSTest** 或 **NUnit** 测试项目；参见[单元测试](unit-testing.md) |
| 手机或跨平台应用 | **.NET MAUI**、**Avalonia**、**Uno Platform** |

从 6.0.1 起，在 macOS 和 Linux 上，Microsoft 的 WPF 和 Windows 窗体模板排在列表末尾，标有**仅限 Windows**，并指出可在所有平台运行的 OpenAvalon 模板。当你在这些系统上创建此类项目时，OpenDevelop 会询问是否添加 `EnableWindowsTargeting`，项目需要它才能在 Windows 之外生成。**取消**返回该窗口。

WPF 和 Windows 窗体的设计器见[可视化设计器](designers.md)。
