# Python

Python 插件为 Python 文件和项目添加代码补全、检查、运行、调试和测试。

> **新增，预览版。**此插件包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 版本中，适用于 OpenDevelop 6.0.0 及更高版本。请按照[扩展插件](extra-addins.md)中的说明，从**插件管理器**安装。

## 所需条件 {#what-you-need}

插件不包含 Python 及其工具。请自行安装：

- **Python。**
- **ty**，用于代码补全、类型检查和导航：`uv tool install ty`。没有它时，Python 文件只有语法着色，**错误列表**会提示需要 ty。
- **Ruff**，用于 lint 修复和格式化。没有它时，ty 单独工作，也没有任何提示说缺少 Ruff。
- **debugpy**，用于调试，需安装在运行你的程序的 Python 中：`python -m pip install debugpy`。
- **pytest**，用于测试。

OpenDevelop 使用文件所在目录或其上级目录中的虚拟环境（`.venv` 或 `venv`），否则使用 `PATH` 上的 `python3`。可以在**工具 > 选项 > Python** 中选择其他环境。

## 运行和调试文件 {#run-and-debug-a-file}

打开 `.py` 文件，选择**调试 > Run Python File** 在终端中运行它，或选择**调试 > Debug Python File** 进行调试，支持断点、单步执行、**调用堆栈**、**局部变量**和**监视**。两者也在编辑器的右键菜单中。

**调试 > Attach to debugpy...** 连接到你用 `python -m debugpy --listen 5678 app.py` 启动的程序。

**工具 > 选项 > Python** 页面包含解释器、程序参数、**Just My Code**、输出位置，以及打开项目时是否安装项目的包。

## 项目 {#projects}

“新建项目”窗口中有 **Python Application** 模板。它创建一个带 `main.py` 的 `.pyproj` 项目。**F5** 调试它，**Ctrl+F5** 运行它。在**项目**菜单中，**Create Python Environment** 创建虚拟环境，**Select Python Interpreter** 选择项目的解释器。

## 测试 {#tests}

**单元测试**面板列出 Python 项目以及带有 pytest 或 Python 项目文件的文件夹中的 pytest 测试。参见[单元测试](unit-testing.md)。

## 试过什么 {#what-was-tried}

开发者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用插件管理器安装了此插件。`.py` 文件打开后有语法着色，没有 ty 时**错误列表**提示需要它。此版本没有试过代码补全、调试、测试和 `.pyproj` 模板。我没有试过此插件。
