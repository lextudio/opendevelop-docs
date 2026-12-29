<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 即时试用 C#

不需要项目就能运行单行 C# 代码，也可以从文件中发送代码。

这是 IDE 中的学习导览**即时试用 C#**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 打开 C# Interactive {#open}

C# Interactive 在“终端”面板中打开，你输入一行，它就运行一行。

IDE 中的按钮：**C# Interactive**

## 2. 查看值 {#values}

输入下面两行，每行之后按 Enter：

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

第二行显示 55。行末不写分号时，C# Interactive 会显示这一行的值。

然后把这一步标记为已完成。

## 3. 编写一个函数 {#function}

输入下面这些行。没有写完的内容会在下一行继续：

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

最后一行显示 "cba"。你定义的内容在后面的行中可以继续使用。

然后把这一步标记为已完成。

## 4. 从文件中发送代码 {#send}

打开一个 C# 文件，选中几行并按 Alt+Enter。C# Interactive 会运行它们。它不了解项目中的其他文件，也不了解项目的包。

然后把这一步标记为已完成。

## 5. 了解命令 {#commands}

\#help 列出命令，#reset 清除所有内容，Tab 补全名称，Alt+Up 找回之前输入的内容，Ctrl+C 停止运行过久的代码。

然后把这一步标记为已完成。

## 更多内容 {#read-more}

- [C# 和 F# 交互窗口](../interactive.md)
