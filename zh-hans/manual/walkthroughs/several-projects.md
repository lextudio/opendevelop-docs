<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 使用多个项目

把代码放进单独的库，再从你的程序中使用它。

这是 IDE 中的学习导览**使用多个项目**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建程序 {#create}

选择“控制台应用”（Console App），输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 添加类库 {#library}

在“项目”面板中右键单击解决方案，选择“添加 > 新建项目”。选择“类库”（Class Library），名称为 Greetings。它的 .NET 版本不能比程序的版本新。

然后把这一步标记为已完成。

## 3. 在库中编写一个类 {#class}

打开 Greetings 的 Class1.cs（Class1.vb），用下面这些行替换其内容：

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public 使其他项目也能看到它。

然后把这一步标记为已完成。

## 4. 添加引用 {#reference}

右键单击你的程序项目，选择“添加引用”。在“项目”选项卡中勾选 Greetings，然后选择“添加”。

然后把这一步标记为已完成。

## 5. 使用这个库 {#use}

用下面这些行替换 Program.cs (Program.vb) 的内容：

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

然后把这一步标记为已完成。

## 6. 运行程序 {#run}

按 F5。由于程序引用了 Greetings，OpenDevelop 会先生成 Greetings，再启动程序。要启动其他项目，右键单击它并选择“设为启动项目”。

IDE 中的按钮：**开始调试**

## 更多内容 {#read-more}

- [一个解决方案里的多个项目](../several-projects.md)
- [项目和解决方案](../projects.md)
