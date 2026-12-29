<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 翻译一个程序

把程序的文本放在单独的文件中，并用翻译工具翻译它们。

这是 IDE 中的学习导览**翻译一个程序**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建程序 {#create}

选择“文件 > 新建 > 解决方案”。在窗口中选择“控制台应用”（Console App），输入名称并创建解决方案。

## 2. 把文本放进文件 {#texts}

右键单击项目，选择“添加 > 新建项”，创建一个名为 Text.resx 的空资源文件。以文本方式打开它，在 \</root> 上方加入下面这些行：

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

然后把这一步标记为已完成。

## 3. 添加一种语言 {#language}

再创建一个名为 Text.fr.resx 的空资源文件。.resx 前面的字母表示语言；fr 是法语。

然后把这一步标记为已完成。

## 4. 翻译 {#translate}

打开 Text.fr.resx，选择“翻译”选项卡。Greeting 显示为“未翻译”。选中它，写入译文并保存文件：

```text
Bonjour, {0} !
```

如果漏掉大括号中的部分，翻译工具会报告问题。

然后把这一步标记为已完成。

## 5. 使用译文 {#run}

用下面这些行替换 Program.cs (Program.vb) 的内容，然后按 F5。程序会用法语问候：

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

如果没有含 CurrentUICulture 的那一行，程序会使用系统的语言。

## 6. 继续学习 {#more}

翻译项目把许多文件中的文本放在一个列表中，保持术语一致，并记录由谁审阅。

[打开手册](../translation-projects.md)

## 更多内容 {#read-more}

- [翻译 .resx 文件](../translator.md)
