# PowerShell

PowerShell 插件为 PowerShell 脚本添加代码补全、检查、格式化、帮助、运行和调试。

> **新增，预览版。**此插件包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 版本中，适用于 OpenDevelop 6.0.0 及更高版本。请按照[扩展插件](extra-addins.md)中的说明，从**插件管理器**安装。

## 所需条件 {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 或更高版本（`pwsh`）。插件附带 PowerShell Editor Services，由它提供代码补全和检查。如果 `pwsh` 安装在 OpenDevelop 找不到的位置，请在**工具 > 选项 > PowerShell** 中选择它。

## 编写脚本 {#write-a-script}

打开 `.ps1`、`.psm1` 或 `.psd1` 文件。你可以获得代码补全、导航，以及**错误列表**中的 PSScriptAnalyzer 检查结果。编辑器的右键菜单还有 **Show PowerShell Help** 和 **Expand PowerShell Aliases**。

**Format Document** 按照**工具 > 选项 > PowerShell** 中的样式和选项设置格式。同一页面还有脚本的参数和 PSScriptAnalyzer 的设置文件。

## 运行和调试 {#run-and-debug}

- **调试 > Run PowerShell Script** 在终端中运行脚本。
- **F8** 运行选中的行。
- **调试 > Debug PowerShell Script** 调试脚本。脚本在终端中的 PowerShell 控制台里运行，暂停时可以在其中键入命令。

## Pester 测试 {#pester-tests}

在名为 `*.Tests.ps1` 的文件中，**Run Pester Tests** 运行插入点所在的 `Describe`、`Context` 或 `It` 块，或整个文件。**Debug Pester Tests** 在调试器中执行同样的操作。两者都需要 Pester 5 或更高版本。

## 试过什么 {#what-was-tried}

开发者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用插件管理器安装了此插件，并在装有 PowerShell 时看到了 `.ps1` 文件中的代码补全。此版本没有试过调试和 Pester 测试。我没有试过此插件。
