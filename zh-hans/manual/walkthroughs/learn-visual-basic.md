<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 学习 Visual Basic

写一个小程序，观察它的运行，再做一个带窗口的程序。

这是 IDE 中的学习导览**学习 Visual Basic**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 新建控制台程序 {#create}

选择“控制台应用”（Console App），把语言设为 VB，输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 写下最初的几行代码 {#write}

从“项目”面板打开 Program.vb，用下面这些行替换其内容：

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. 运行程序 {#run}

按 F5。程序会在“终端”面板中询问你的名字。单击那里，输入名字并按 Enter。

IDE 中的按钮：**开始调试**

## 4. 重复执行 {#loop}

在 End Sub 上方加上一个循环，再按 F5：

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

把 3 改成别的数字，看看有什么变化。然后把这一步标记为已完成。

## 5. 观察程序的运行 {#breakpoint}

单击循环内那一行左侧的边栏设置断点，然后按 F5。程序会停在那里。把鼠标指向 i 或 name 可查看它的值，按 F5 继续运行。

## 6. 创建带窗口的程序 {#window}

按 Shift+F5 停止程序，然后再创建一个解决方案：选择 OpenAvalon Windows Forms App，语言设为 VB。它可以在 Windows、macOS 和 Linux 上运行。

IDE 中的按钮：**新建解决方案**

## 7. 让按钮做点事情 {#button}

打开 Form1.vb，从“工具箱”面板把一个 Button 拖到窗体上。双击它，编辑器会打开处理单击的方法。在 End Sub 上方写下这一行，按 F5 并单击你的按钮：

```vb
        MessageBox.Show("Hello!")
```

## 8. 继续学习 {#more}

手册进一步介绍了如何用 Visual Basic 开发 WPF 和 Windows Forms 程序。

[打开手册](../vb-fsharp-desktop.md)

## 更多内容 {#read-more}

- [你的第一个项目](../first-project.md)
