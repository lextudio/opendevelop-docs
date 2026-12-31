# 文本模板 (T4)

T4 模板是扩展名为 `.tt` 的文件，它用来生成另一个文件：一个类、一组常量或一个文本文件。**Text Templating** 插件在 OpenDevelop 中运行这类模板。用**工具 > 处理 T4 模板...** 运行解决方案中的所有模板。

这些步骤在 macOS（Apple 芯片）上的 OpenDevelop 6.0.0 的测试版中用一个控制台应用项目试过。我没有试过 5.9.8。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[用模板生成代码](walkthroughs/text-templates.md)。
<!-- /walkthroughs -->

## 设置模板 {#set-up-a-template}

这个命令只运行项目项中指定了生成器的模板。要创建这样的模板，请在**项目**面板中右键单击项目，选择**添加 > 新建项**，然后选择 **Text Template (.tt)**。OpenDevelop 会把生成器写进项目文件。根据程序代码，**添加 > 新建文件**不会这样做。这两种方式我都没有试过。

我是自己写入这几行的，内容与 Visual Studio 写的相同：

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

如果没有 `Generator` 元素，命令会跳过该模板，**输出**面板会说明它没有自定义工具。生成器有两个：`TextTemplatingFileGenerator` 运行模板，`TextTemplatingFilePreprocessor` 生成一个类（见下文）。

测试中 `.tt` 和 `.ttinclude` 文件没有列在项目面板中，所以请用**文件 > 打开**打开它们。

从 6.0.1 起，模板中的 `$(TargetDir)` 和 `$(TargetPath)` 指向项目的生成输出。

## 运行模板 {#run-a-template}

模板 `Hello.tt` 的内容是：

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

我先生成了一次项目，然后选择**工具 > 处理 T4 模板...**。模板旁边出现了文件 `Hello.txt`，内容是 `Line 1`、`Line 2` 和 `Line 3` 三行。OpenDevelop 写到控制台的日志文本中没有错误。输出文件以字节顺序标记开头。

测试中注意到：

- 输出文件的扩展名取自 `output` 指令。没有这个指令的模板生成了 `.cs` 文件，即 C# 项目的代码文件扩展名。
- 当模板生成 `.cs` 文件时，OpenDevelop 把它作为 `Compile` 项添加到项目文件中，带有指向模板的 `DependentUpon`，并且 `AutoGen` 设为 `True`，该文件也显示在项目面板中。
- 用 `<#@ include file="Common.ttinclude" #>` 读入了一个 `.ttinclude` 文件，其中的类功能块（`<#+ ... #>`）能正常工作：包含文件中的一个值出现在输出里。
- 模板正文中的文本 `$(ProjectName)` 按原样写出。根据程序代码，`$(ProjectDir)` 之类的项目和解决方案占位符会在指令的路径中被替换；我只试过文本这种情况。

## 保存模板 {#saving-a-template}

我打开 `Hello.tt`，把 `v1` 改成 `v2` 并保存文件。随后 `Hello.txt` 中就是 `v2`，我没有再运行命令。

## 生成在运行时运行的类 {#generate-a-class-that-runs-at-run-time}

使用生成器 `TextTemplatingFilePreprocessor` 时，输出的不是文本，而是一个 C# 类。对于模板 `Pre.tt`，它生成了 `Pre.cs`，其中有命名空间 `T4Demo` 和类 `Pre`，该类有一个方法 `TransformText()` 和基类 `PreBase`。我没有编译过调用它的程序。

## 模板中的错误 {#errors-in-a-template}

有语法错误的模板（第 2 行是 `<# int x = ; #>`）不会生成输出文件。保存模板会在**错误列表**中添加一条记录："Invalid expression term ';'"，文件为 `Broken.tt`，第 2 行第 10 列。**输出**面板的**自定义工具**类别中有同样的消息，前面一行是 "Custom tool 'TextTemplatingFileGenerator' failed for" 和模板路径。

当错误出现在被包含的文件中（`<#@ include file="Common.ttinclude" #>`）时，记录中给出的是 `Common.ttinclude` 和该文件中的行号。我改正错误并重新保存模板后，记录消失，输出文件也写出来了。

## 没有试过的内容 {#not-tried}

- Windows 和 Linux。
- “新建项”窗口中的模板 **Text Template (.tt)**，以及项目面板中模板的右键命令。
- Visual Basic 中的模板，以及 `assembly` 和 `parameter` 指令。
- 控制台应用以外的项目中的模板。
