<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 查看没有源代码的代码

阅读一个库的工作方式，并用调试器进入其中。

这是 IDE 中的学习导览**查看没有源代码的代码**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建程序 {#create}

创建一个控制台程序，用下面这些行替换 Program.cs (Program.vb) 的内容：

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. 打开库的代码 {#open}

按住 Ctrl，单击 Join。OpenDevelop 会把已编译的 .NET 库还原为 C#，并打开这个方法。选项卡上有一把锁：你可以阅读这些代码，但不能修改。这个库很大，第一次需要等一会儿。

然后把这一步标记为已完成。

## 3. 在其中浏览 {#browse}

“项目”面板把这个库显示为只读项目，其中有命名空间和类型。“转到定义”和“查找引用”与在你自己的代码中一样可用。右键单击一个方法并选择“显示 IL”，可以查看它的中间语言。

然后把这一步标记为已完成。

## 4. 允许进入库 {#justmycode}

打开“工具 > 选项 > 调试”，关闭“使用"仅我的代码"特性步进调试”。它让调试器只停在你自己的代码中，所以之后请重新打开。

然后把这一步标记为已完成。

## 5. 进入库中 {#step}

单击 Join 那一行左侧的边距设置断点，然后按 F5。程序停下后，F11 进入库中，Shift+F11 返回。第一次进入库时，可能需要一分钟或更久。

## 6. 打开任意 .NET 文件 {#assembly}

选择一个 .dll、.exe 或 NuGet 包，不需要解决方案。它的右键菜单中的“另存为 C# 项目”会把所有代码写入一个文件夹。

IDE 中的按钮：**打开程序集**

## 更多内容 {#read-more}

- [阅读没有源代码的程序集](../assemblies.md)
- [调试](../debugging.md#decompiled-code)
- [用 OpenDevelop 代替 ILSpy](../ilspy.md)
