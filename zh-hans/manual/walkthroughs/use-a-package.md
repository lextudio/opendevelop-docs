<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 使用 NuGet 包

查找他人编写的库，把它添加到你的程序中并使用它。

这是 IDE 中的学习导览**使用 NuGet 包**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 创建程序 {#create}

选择“文件 > 新建 > 解决方案”。在窗口中选择“控制台应用”（Console App），输入名称并创建解决方案。

## 2. 添加包 {#add}

在“可用”选项卡中搜索 Humanizer.Core，选中“Humanizer Locale (en)”这一行。右侧显示 ID Humanizer.Core、包的作者和许可证。在这一行选择“添加”。

IDE 中的按钮：**管理包**

## 3. 查看发生的变化 {#look}

右键单击项目，选择“编辑项目文件”。含有 PackageReference 的一行写明了包及其版本。每个生成该项目的人都会得到相同的包。

然后把这一步标记为已完成。

## 4. 使用它 {#use}

用下面这些行替换 Program.cs (Program.vb) 的内容：

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

然后把这一步标记为已完成。

## 5. 运行程序 {#run}

按 F5。程序输出“3 hours ago”和“5 cases”。

## 6. 保持更新 {#update}

“管理包”的“已安装”选项卡列出项目的包，也可以在那里移除。“更新”选项卡显示较新的版本。

然后把这一步标记为已完成。

## 更多内容 {#read-more}

- [NuGet 包](../packages.md)
