<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 单文件 C#

编写、运行和调试一个没有项目的程序。

这是 IDE 中的学习导览**单文件 C#**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建文件 {#create}

选择 C# File-Based App，并在一个空文件夹中将文件保存为 hello.cs。

IDE 中的按钮：**新建文件**

## 2. 编写程序 {#write}

用下面这些行替换文件的内容并保存：

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. 运行 {#run}

在编辑器中单击右键并选择“运行基于文件的应用”，或使用此按钮。输出显示在“终端”面板中。

IDE 中的按钮：**运行基于文件的应用**

## 4. 在断点处停下 {#breakpoint}

单击 Console.WriteLine 那一行左侧的边栏设置断点，然后用此按钮启动调试器。程序停下后，在“局部变量”面板（视图 > 调试 > 局部变量）中查看 i 和 name。F10 转到下一行，F5 继续运行。

IDE 中的按钮：**调试基于文件的应用**

## 5. 传入参数 {#arguments}

选择“调试 > 基于文件的应用启动设置”。在打开的文件中设置参数，保存后再次运行程序：

```json
"commandLineArgs": "Ada"
```

## 6. 使用 NuGet 包 {#package}

把这两行放到 hello.cs 的开头：

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

在末尾添加这一行，然后再次运行程序：

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. 转换为项目 {#convert}

当程序大到一个文件装不下时，此按钮会在旁边的文件夹中生成一个项目。原文件保持不变。

IDE 中的按钮：**将基于文件的应用转换为项目**

## 更多内容 {#read-more}

- [不用项目的 C# 文件](../../features/csharp-scripts.md)
- [项目和解决方案](../projects.md#file-based-apps)
