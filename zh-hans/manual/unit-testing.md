# 单元测试

**单元测试**面板查找解决方案中的测试、运行它们并显示哪些通过了。它位于左侧，**项目**面板旁边。如果没有显示，请从**视图**菜单打开。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[测试你的代码](walkthroughs/unit-tests.md)。
<!-- /walkthroughs -->

## 使用 Microsoft.Testing.Platform {#microsoft-testing-platform}

面板通过 [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro)（英文）运行测试，它是内置于测试项目本身的测试运行器。不支持较旧的 VSTest 运行器。这对项目模板有影响：.NET 10 SDK 的 **xUnit 测试项目**（xUnit Test Project）、**MSTest 测试项目**（MSTest Test Project）和 **NUnit 测试项目**（NUnit Test Project）模板创建的是 VSTest 项目。面板能从源代码中列出它们的测试，但无法运行，并会给出提示和指向本节的链接。

### 新项目 {#a-new-project}

较新的 .NET SDK 模板可能在“新建项目”窗口中提供合适运行器的选项，例如 xUnit v3 选项，或 MSTest 和 NUnit 的测试运行器选项。请在那里选择。.NET 10 模板对 xUnit 和 NUnit 没有这样的选项，所以要在创建项目后修改项目文件。

### 现有的 VSTest 项目 {#an-existing-vstest-project}

按如下方式修改项目文件，三种情况都要把 `OutputType` 设为 `Exe`：

- **xUnit：** 引用 `xunit.v3` 代替 `xunit`，并把 `UseMicrosoftTestingPlatformRunner` 设为 `true`。移除 `Microsoft.NET.Test.Sdk` 和 `xunit.runner.visualstudio` 引用。
- **MSTest：** 把 `EnableMSTestRunner` 设为 `true`。
- **NUnit：** 把 `EnableNUnitRunner` 设为 `true`。

然后生成解决方案。生成之后面板就能识别该项目。

在 OpenDevelop 6.0.0 及更早版本中，要关闭解决方案再重新打开，面板才能看到改动。

## 运行测试 {#run-tests}

![一次成功运行后的单元测试面板](images/unit-tests.png)

请先生成解决方案，因为面板列出的是上次生成的测试。然后使用**分析 > 测试**菜单：

| 要做什么 | 命令 |
|---|---|
| 运行解决方案中的所有测试 | **分析 > 测试 > 运行所有测试** |
| 运行一个项目的测试 | **分析 > 测试 > 在当前项目中运行单元测试** |
| 停止运行 | **分析 > 测试 > 停止测试** |

面板工具栏中有同样的命令。要只运行部分测试，请在面板中右键单击项目、类或测试，选择**运行测试**。

绿色圆圈表示测试通过，红色圆圈表示测试失败。面板底部的一行给出计数。**输出**面板的**单元测试**类别中有运行的文本，每个测试一行。

## 调试测试 {#debug-a-test}

在面板中右键单击测试，选择**带调试器运行**。调试器会像调试程序一样停在你设置的断点处；断言失败时，会停在测试中的那一行。参见[调试](debugging.md)。

## 转到测试 {#go-to-a-test}

在面板中右键单击测试，选择**转到定义**即可打开它的源代码。

## 选项 {#options}

**工具 > 选项 > 工具 > 单元测试**中有该面板的选项。
