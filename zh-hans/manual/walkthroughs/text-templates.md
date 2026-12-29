<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 用模板生成代码

让 T4 模板编写那些手写起来很繁琐的代码。

这是 IDE 中的学习导览**用模板生成代码**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建程序 {#create}

选择“文件 > 新建 > 解决方案”。在窗口中选择“控制台应用”（Console App），输入名称并创建解决方案。

## 2. 编写模板 {#template}

在“项目”面板中右键单击项目，选择“添加 > 新建项”。选择“Text Template (.tt)”，名称为 Planets.tt，然后用下面这些行替换文件的内容：

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

\<# 和 #> 之间的内容是会运行的 C# 代码，其他内容都会写入结果。

保存文件，然后把这一步标记为已完成。

## 3. 运行模板 {#process}

这个命令会运行解决方案中的所有模板，并在 Planets.tt 旁边写入 Planets.cs。保存模板也有同样的作用。

IDE 中的按钮：**处理 T4 模板**

## 4. 使用生成的代码 {#use}

用这一行替换 Program.cs 的内容，然后按 F5。程序输出 Earth：

```csharp
Console.WriteLine(Planets.Earth);
```

在模板中加入一颗行星并保存，类中也会有它。不要手动修改 Planets.cs。

## 更多内容 {#read-more}

- [文本模板 (T4)](../text-templates.md)
