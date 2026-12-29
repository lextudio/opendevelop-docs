# 一个解决方案里的多个项目

实际的程序往往不止一个项目：一个应用程序和它使用的类库。本页就搭建这样一个解决方案并运行它。“项目”面板的其他命令见[项目和解决方案](projects.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[使用多个项目](walkthroughs/several-projects.md)。
<!-- /walkthroughs -->

## 从应用程序开始 {#start-with-the-app}

按[你的第一个项目](first-project.md)中的做法创建一个名为 `App` 的**控制台应用**（Console App）。它的解决方案是 `App.slnx`。

## 添加类库 {#add-a-class-library}

在**项目**面板中右键单击解决方案，选择**添加 > 新建项目...** 添加第二个项目，例如名为 `Lib` 的**类库**。**添加 > 现有项目...** 添加磁盘上已有的项目。写本页时，这个类库是在 IDE 之外创建后加入 `App.slnx` 的；**新建项目**这一步没有实际执行。

给类库添加一个类：

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

类库的目标 .NET 版本必须与应用程序相同或更低。如果更高，生成会停止并报 `NU1201: Project Lib is not compatible with net10.0`。请把类库项目文件中的 `TargetFramework` 改为应用程序的版本。安装了 .NET 10 运行时，控制台应用模板提供的就是 .NET 10，而类库模板可能提供 .NET 11，请留意检查。

## 添加引用 {#add-the-reference}

1. 右键单击项目 `App` 并选择**添加引用**，或者选中它后选择**项目 > 添加引用**。
2. 在 **Add Reference - App** 窗口中，**项目**选项卡列出解决方案中的其他项目。勾选 `Lib`。
3. 选择**添加**。

`App.csproj` 现在多了一行 `<ProjectReference Include="../Lib/Lib.csproj" />`。**浏览**选项卡则用于添加磁盘上的程序集。如果解决方案中没有其他项目，**项目**选项卡会说明这一点。

## 使用并运行 {#use-it-and-run}

替换 `Program.cs` 的代码：

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

选择**生成 > 生成解决方案**。由于 `App` 引用了 `Lib`，生成时先生成 `Lib`，再生成 `App`。用**调试 > 运行（不调试）**运行 `App`。程序打印 `Hello, OpenDevelop!`。

## 启动哪个项目 {#which-project-starts}

运行和调试启动的是启动项目，这里是 `App`。类库无法启动。要更改启动项目，或同时启动多个程序，请参阅[启动项目](projects.md#the-startup-project)。
