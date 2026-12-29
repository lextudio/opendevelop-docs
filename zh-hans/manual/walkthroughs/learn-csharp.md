<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 学习 C#

写一个小程序，运行它，再一步步观察它如何工作。

这是 IDE 中的学习导览**学习 C#**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 新建控制台程序 {#create}

选择“控制台应用”（Console App），输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 写下最初的几行代码 {#write}

从“项目”面板打开 Program.cs，把其中的内容换成这几行：

```csharp
Console.Write("你的名字：");
string? name = Console.ReadLine();
Console.WriteLine($"你好，{name}！");
```

## 3. 运行程序 {#run}

按 F5。程序会在“终端”面板中询问你的名字。单击那里，输入名字并按 Enter。

IDE 中的按钮：**开始调试**

## 4. 重复执行 {#loop}

在末尾加上一个循环，再按 F5：

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

把 3 改成别的数字，看看有什么变化。然后把这一步标记为已完成。

## 5. 观察程序的运行 {#breakpoint}

单击循环内那一行左侧的边栏设置断点，然后按 F5。程序会停在那里。把鼠标指向 i 或 name 可查看它的值，按 F5 继续运行。

## 6. 继续学习 {#more}

微软的 C# 教程会一步步讲解这门语言。其中的示例可以直接在这个项目里试。

[打开 C# 教程](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## 更多内容 {#read-more}

- [你的第一个项目](../first-project.md)
- [调试](../debugging.md)
- [网页版 OpenDevelop](../web.md#learn-csharp)
