---
description: 在 OpenDevelop 中创建、生成并运行你的第一个 C# 控制台程序，并打开已有的项目。
---

# 你的第一个项目

本页创建一个控制台程序，生成并运行它。

本页针对安装在电脑上的版本。[网页版](web.md)能运行的项目类型较少，[步骤也不同](web.md#make-a-project)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[打开已有的项目](walkthroughs/open-existing-project.md)、[学习 C#](walkthroughs/learn-csharp.md)、[第一个控制台程序](walkthroughs/first-console-program.md)、[学习 Visual Basic](walkthroughs/learn-visual-basic.md)。
<!-- /walkthroughs -->

## 创建项目 {#create-the-project}

1. 选择**文件 > 新建 > 解决方案**。“新建项目”窗口随即打开。模板列表可能要过一会儿才填满。
2. 在搜索框中输入 `console`，选中**控制台应用**（Console App），然后选择**下一步**。模板来自 .NET SDK，所以你用 `dotnet new install` 安装的模板也在列表中。
3. 输入项目名称 `HelloWorld` 并选择位置。除非你修改，解决方案使用同样的名称。
4. 保持**创建解决方案的目录**选中，然后选择**创建**。

OpenDevelop 创建解决方案文件 `HelloWorld.slnx` 和项目文件夹，并打开解决方案。**项目**面板显示其内容，`Program.cs` 会在编辑器中打开。如果没有打开，请在面板中双击它；这一步我还没有在正式版中试过。

![“项目”面板中的新解决方案，以及编辑器中的 Program.cs](images/first-project.png)

模板可能有自己的选项，例如目标框架。它们在窗口的第二步，位于名称旁边。[项目类型和语言](templates.md)介绍了这两步。

## 生成和运行 {#build-and-run}

1. 选择**生成 > 生成解决方案**，或按 Ctrl+Shift+B（macOS 上为 Cmd+Shift+B）。**输出**面板显示生成过程。如果在代码中发现错误，**错误列表**面板会列出它们；双击某一项即可跳转到该处。
2. 选择**调试 > 运行（不调试）**，或按 Ctrl+F5（macOS 上为 Alt+F5）。程序启动。
3. 按 F5 则在调试器中运行。[调试](debugging.md)说明在调试器里可以做什么。

## 打开已有的项目 {#open-a-project-you-already-have}

选择**文件 > 打开 > 项目/解决方案**，然后选择解决方案或项目文件。项目必须是 [SDK 样式](projects.md#sdk-style)，旧项目请先转换。

如果 OpenDevelop 没见过这个文件夹，它会先询问你是否信任。生成项目、打开设计器或运行分析器都可能执行该文件夹中的代码，所以只有在你知道它的来源时才选择**信任此文件夹**。否则请选择**受限模式**：你可以阅读和编辑文件，有基本的着色，但不能生成、运行、调试或测试。

**工具 > 工作区信任**显示你信任的文件夹，可以在此信任当前打开的文件夹，或撤销信任。

在 OpenDevelop 中创建的解决方案是受信任的：我创建了一个控制台项目并立即生成。

## 向解决方案添加内容 {#add-to-the-solution}

- 新文件或文件夹：在**项目**面板中右键单击项目，使用其**添加**菜单。
- 另一个项目：右键单击解决方案，选择**添加**。
- NuGet 包：选择**项目 > 管理包**。

如果解决方案中有多个可运行的项目，在**项目**面板中选中要启动的项目，然后选择**项目 > 设为启动项目**。
