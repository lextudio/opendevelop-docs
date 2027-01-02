# 扩展插件（预览）

仓库 [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 发布不随 OpenDevelop 安装包提供的插件。需要时从**插件管理器**安装。

> **稳定性较低，支持较少。** 这些插件不如 OpenDevelop 自带的插件稳定，获得的支持也较少。可能会有缺失的部分、未翻译的标签，以及并非在所有平台上都能工作的功能。请在 [OpenDevelop issues](https://github.com/lextudio/OpenDevelop/issues)（英文）报告问题。

## 安装插件 {#install-them}

OpenDevelop 6.0 默认信任 `lextudio/opendevelop-addins`。它的插件列在**工具 > 插件管理器**的**可用**中。它们以 `.odaddin` 文件的形式来自该仓库的 GitHub 发布版本。

1. 打开**工具 > 插件管理器**。
2. 在**可用**中选择插件并选择**安装**。不会出现确认对话框。
3. 重新启动 OpenDevelop。插件在重启后加载。

管理器提供仓库的最新发布版本。如果列出的还是旧版本，或者没有显示新插件，请选择**刷新**：列表可能是上次保存下来的。

当前版本是 `v6.0.2`，适用于 OpenDevelop 6.0.0 及更高版本。它新增了九个插件：Python、PowerShell、Firefox 调试器、.NET MAUI 设计器、Aspire、Azure Functions、AWS Lambda、Google Cloud 和 Copilot CLI for Chat。其他插件与 `v6.0.1` 中的相同。[v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) 和 [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) 的发行说明列出了更改和已知问题。

不支持你所用系统的插件不会被安装。在 macOS 上，**C++ Binding** 显示 "Cpp Binding cannot be installed here: it supports only windows, and this is macos."。**File Type Registerer** 在 macOS 上同样无法安装。

`v6.0.2` 的 29 个插件下载大小合计约 330 MB，其中 Uno 和 WinUI 设计器占 117 MB，.NET MAUI 设计器占 87 MB，Stride Game Studio 占 70 MB。

## 插件列表 {#the-addins}

我在搭载 Apple 芯片的 macOS 上，在 OpenDevelop 6.0.1 中安装了 `v6.0.1` 的 14 个插件：除性能探查器、代码覆盖率、Container Manager、File Type Registerer、Stride Game Studio 和 C++ Binding 之外的全部插件。它们全部加载成功。最后一列提到 `v6.0.1` 的地方，是我在该版本中看到的。其余内容来自较早的测试版和候选版本，没有指明其他系统时是在 macOS 上。在 Windows 上，开发者在 6.0.0 的较晚测试版中，用插件管理器安装过 `v6.0.0-rc12` 版本的三个插件：C++ Binding、Reporting 和 Workflow Designer，三个都加载成功。其他插件稍早的版本在那里也都能加载。在 Ubuntu 上，开发者用插件管理器安装了 Workflow Designer 和 Code Coverage：Workflow Designer 实际用过，包括它在浮动窗口上方打开的对话框；Code Coverage 只确认了能加载。

| 插件 | 功能 | 在哪里找到 | 试用情况 |
|---|---|---|---|
| [Python](python.md) | Python 的代码补全、运行、调试和测试 | 打开一个 `.py` 文件 | 语法着色和关于 ty 的提示 |
| [PowerShell](powershell.md) | 脚本的代码补全、运行和调试 | 打开一个 `.ps1` 文件 | 代码补全可用 |
| [Firefox 调试器](web-projects.md#debug-in-firefox) | 调试 Firefox 中的页面 | 类型为 `firefox` 的 `launch.json` 配置 | 打开文件夹时提供 |
| [.NET MAUI 设计器](maui-designer.md) | 设计 MAUI 页面 | 打开一个 MAUI `.xaml` 文件 | 可用，有缺漏 |
| [Copilot CLI for Chat](chat.md#github-copilot) | 为聊天添加 GitHub Copilot | **视图 > 聊天** | 列在代理中 |
| HTTP Client | 从 `.http` 文件发送请求 | **工具 > HTTP Client** | 可用 |
| Resource Editor | 编辑 `.resx` 文件 | 打开 `.resx` 文件 | 可用 |
| 正则表达式工具包 | 测试正则表达式 | **工具 > 正则表达式工具包** | 可用 |
| [Hex Editor](#hex-editor) | 以十六进制显示二进制文件 | **项目**中某个文件上的**打开方式...** | 可用 |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | 设计 Windows Workflow Foundation（CoreWF）活动 | 打开工作流 `.xaml` 文件 | 可用 |
| MewUI Designer | 设计 Aprillz.MewUI 窗口 | 打开 `.mxaml` 文件 | 可用 |
| [GTK Designer](#gtk-designer) | 设计 GTK 4 窗口 | 打开 GTK 4 的 `.ui` 文件 | 在 Windows 上可用；`v6.0.1` 在 macOS 上也可用 |
| [Uno 和 WinUI 设计器](#uno-and-winui-designer) | 为 Uno Platform 和 WinUI 设计 XAML | 打开此类项目的 `.xaml` 文件 | `v6.0.1` 中新增 |
| 类图 | 绘制项目中的类型 | 项目右键菜单中的**类图** | 可用，有缺漏 |
| 性能探查器 | 记录 CPU 和内存分配分析数据 | **分析 > 性能探查器** | 可用，有缺漏 |
| 代码覆盖率 | 显示测试运行了哪些代码 | **分析 > 测试 > 运行所有代码覆盖率测试** | 可用，有缺漏 |
| Container Manager | 列出容器和镜像 | **视图 > Containers** | 部分可用 |
| [Google Cloud](google-cloud.md) | 显示 `gcloud`、Cloud Run 服务和日志，并部署到 Cloud Run | **工具 > Google Cloud...** | 能打开 |
| [AWS Lambda](aws-lambda.md) | 显示 `aws`、Lambda 函数和日志，并部署到 Lambda | **工具 > AWS Lambda...** | 能打开 |
| [Azure Functions](azure-functions.md) | 在本地创建并运行 Azure Functions 项目 | **工具 > Azure Functions...** | 能打开 |
| [Aspire](aspire.md) | 创建 Aspire 应用、运行 AppHost 并附加调试器 | **工具 > Aspire...** | 可用，有缺漏 |
| 数据库资源管理器 | 浏览数据库连接 | **视图 > 数据库资源管理器** | 面板能打开 |
| Code Quality | 显示程序集的依赖项矩阵 | **分析 > 分析代码质量** | 能打开 |
| Icon Editor | 编辑 `.ico` 文件 | 打开 `.ico` 文件 | 在 Windows 上可用；`v6.0.1` 在 macOS 上也能显示图标 |
| AddIn Scout | 浏览已加载的插件树 | **工具 > AddIn Scout** | 在 `v6.0.1` 中可用 |
| File Type Registerer | 注册 OpenDevelop 文件类型 | **工具 > 选项 > 常规 > 文件格式关联** | 仅限 Windows |
| [Reporting](#report-designer) | 设计报表 | 打开 `.srd` 文件 | 在 Windows 上可用，有缺漏；`v6.0.1` 在 macOS 上能打开报表 |
| [Stride Game Studio](#stride-game-studio) | 承载 Stride 资源和场景编辑器 | 打开 Stride 游戏的 `.sdpkg` 文件 | 可用，有缺漏 |
| [C++ Binding](cpp-projects.md) | 打开和生成 C++ 项目 | 打开 `.vcxproj` 文件 | 在 Windows 上可用，有缺漏。仅限 Windows |

对于 `v6.0.2` 中新增的九个插件，开发者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用插件管理器全部安装了这九个插件。它们全部列出并加载。最后一列是在那里看到的情况。各插件的页面有更多说明。

## 各插件说明 {#notes-per-addin}

### HTTP Client {#http-client}

`.http` 文件有语法着色。把插入符放在某个请求上，选择**工具 > HTTP Client > Send HTTP Request**，或使用右键菜单中的同名命令。响应在新文档中打开，包含状态行、标头和正文。

这个插件的所有命令都在**工具 > HTTP Client** 中。

它与 ASP.NET Core 项目配合得很好。`webapi` 模板会生成 `Api.http`，其中有一个 `GET {{Api_HostAddress}}/weatherforecast/` 请求：

1. 用**不调试运行项目**运行项目。“输出”窗口显示地址，例如 `Now listening on: http://localhost:5104`。`Api.http` 顶部的 `@Api_HostAddress` 是同一地址。
2. 把插入符放在 `GET` 行上并发送。响应显示 `HTTP/1.1 200 OK` 和 JSON 格式的天气预报。

响应文档打开时处于未修改状态，因此**全部保存**和生成不会要求你保存它。

失败的请求会显示一个带原因的错误窗口，例如 "Request failed: Connection refused (127.0.0.1:18766)"。选择**继续**关闭它。

### Resource Editor {#resource-editor}

它显示每个资源的**名称**、**类型**、**内容**和**注释**，并有一个**筛选**框。

### Hex Editor {#hex-editor}

二进制文件会在文本编辑器中打开。要以十六进制查看它，请在**项目**面板中右键单击它，选择**打开方式...**，然后选择 **Hex editor**。

十六进制编辑器显示偏移量、字节和文本，每行 16 个字节，列标为 `0` 到 `F`。编辑器较窄时，水平滚动条移动字节和文本，偏移量列保持不动。

文本列为每个字节显示一个字符：可打印的 ASCII 字符原样显示，其他字节显示为点。

在任一列中拖过字节即可选中它们。选区在该列中高亮，在另一列中以轮廓标出。单击某个字节会把插入符放在上面，另一列中同一字节以虚线框标记。视图滚动后两者都有效。复制字节没有试过。

### Workflow Designer 和 MewUI Designer {#workflow-designer-and-mewui-designer}

两者都以**设计**视图和源码视图并排打开，并带工具箱。

- **Workflow Designer：** 从它的某个模板创建工作流，或打开包含工作流的 `.xaml` 文件。在控制台项目中，`v6.0.1` 的工具箱列出 43 个活动，状态栏报告工作流中的活动数。
- **MewUI Designer：** 预览绘制窗口。

我在 macOS 上用 `v6.0.1` 把模板中的一个工作流添加到控制台项目，添加了一个 **WriteLine** 活动，并把它运行到结束。我还打开过一个 `.mxaml` 文件。

**查找工作流中的错误。** 选中一个活动，点设计视图上方的 **Breakpoint** 按钮（Ctrl+E, B），再点 **Run**。停下之后，用旁边的按钮继续：

| 按钮 | 作用 | 按键 |
|---|---|---|
| **Continue** | 运行到下一个断点 | Ctrl+E, D |
| **Step** | 到下一个活动，包括内层的活动 | Ctrl+E, S |
| **Step Over** | 到同一层的下一个活动，内层活动照常运行，但不停下 | |
| **Step Out** | 运行到离开外层的活动为止 | |

断点会在活动运行之前停下，修改工作流后断点仍留在原来的活动上。流程图中没有连接的步骤也会显示出来。开发者在 Windows 上用 `v6.0.0-rc12` 版本试过断点和 **Step Over**。其他按钮和本段其余内容来自发布说明和源代码。

设计视图会显示运行停在哪个活动上。

运行工作流的引擎来自 Andrei Oros 的 [Rehosted Workflow Designer](/zh-hans/openavalon/showcase#rehosted-workflow-designer)。

### GTK Designer {#gtk-designer}

它为 GTK 4 的 `.ui` 文件添加**设计**选项卡。GTK 3 的文件只在文本编辑器中打开。计算机上必须装有 GTK 4。

在设计器中重命名对象时，代码中的名称会一起修改，**撤消**会同时恢复两者。开发者在 Windows 上用这个设计器打开过一个窗口。我没有试过。

在框内拖动控件时，会有一条线显示它将放到哪里。这需要 OpenDevelop 6.0.1。

### Uno 和 WinUI 设计器 {#uno-and-winui-designer}

它是 XAML 设计器，用于 Windows、macOS 和 Linux 上的 Uno Platform 项目，以及 Windows 上的 WinUI 项目，支持 Hot Reload。打开项目的 XAML 之前，请先生成项目。WinUI 项目的预览始终是浅色的。在**工具 > 选项**中，保留默认的 Surface host：Microsoft WinUI host 不包含在此插件中。我安装过这个插件，但没有用它打开过项目。

### 报表设计器 {#report-designer}

**Reporting** 插件用来设计报表，也就是 `.srd` 文件。选择**文件 > 新建 > 文件**并搜索 `report`，可以创建一个空报表。报表有三个选项卡：设计、显示 XML 的 **XmlView**，以及预览 **WpfPreview**。

可以用鼠标操作：

- **添加项目：** 从**工具箱**面板拖到某个节上，或者在工具箱中选中后在节上画出来。可用的有 `Label`、`DataField`、`Line`、`Rectangle`、`Circle`、`GroupHeader`、`DataRow` 和 `Image`。
- **修改项目：** 移动它（也可以移到另一个节），或拖动它的控制点。拖出一个框可以选中多个项目，**属性**面板会显示它们共有的属性。
- **其他命令：** 右键单击项目，有**剪切**、**复制**、**粘贴**、**删除**和 **View Code**。在节的空白处只能**粘贴**。节本身不能删除。

保存用 SharpDevelop 4 制作的报表时，这个设计器不认识的内容会保留下来。

**分组和排序**在**属性**或对话框中编辑。预览显示的是示例行，而不是你数据库中的数据，并且可以导出为 PDF。

可能与你预期不同的地方：

- 页脚中的 `sum()` 累加的是报表的所有行，而不是当前页的行，与 SharpDevelop 4 相同。
- 文字超过 200 个字符的项目可能无法删除。
- 焦点在设计视图中时，按 Ctrl+O（打开文件）没有反应。请先点一下别的面板。

我在 macOS 上用 `v6.0.1` 在设计器中打开过一个由模板创建的报表。我没有编辑它。

其余内容是开发者在 Windows 上用自己生成的 OpenDevelop 和这个插件试过的。用 `v6.0.0-rc12` 版本时，他们移动过项目、保存过报表并打开过右键菜单。列表中的最后两点是在该版本中看到的。

### Stride Game Studio {#stride-game-studio}

OpenDevelop 的开发者在 macOS 上用 `v6.0.0-rc9` 版本打开过场景。同一时间只能打开一个 Stride 游戏。

用旧版 Stride 制作的游戏需要升级，例如从 4.3 升级到 4.4。OpenDevelop 会先询问，并列出要改动的内容：

- **Skip**（跳过）：什么也不改，游戏不会打开。
- **Upgrade**（升级）：修改项目并打开游戏。原来的项目文件保存在游戏旁边名为 `.stride-backup-` 加时间的文件夹中。

升级可能会损坏资源，所以请先提交或复制游戏。选择 **Skip** 之后请重新启动 OpenDevelop：在 `v6.0.0-rc9` 版本中，在此之前任何 Stride 游戏都打不开，尽管提示说可以关闭文件再重新打开。

我在搭载 Apple 芯片的 macOS 上，用 OpenDevelop 6.0.0 的测试版和一个没有资源的小游戏试过这两种回答。

### 类图 {#class-diagram}

在**项目**面板中项目的右键菜单里选择**类图**。它创建 `<project>.cd` 并绘制项目中的类型。状态栏统计类型及其关系的数量。

`record` 在主构造函数中声明的属性不显示，只出现记录体中的属性。

### 性能探查器 {#profiler}

**分析 > 性能探查器 > 分析当前项目（CPU）**启动启动项目并显示一个小窗口 "Collecting samples..."。使用程序后，选择**停止并显示报告**。报告以 `cpu.nettrace` 打开，带时间线和**调用树**。其文件保存在解决方案的 `.od/profiling` 文件夹中。

对 ASP.NET Core 项目，调用树的大部分是 `dotnet run` 进程（`Microsoft.DotNet.Cli...`），而不是 Web 应用程序。性能探查器没有用控制台或桌面项目试过。

### 代码覆盖率 {#code-coverage}

**分析 > 测试 > 运行所有代码覆盖率测试**生成测试，用 AltCover 运行它们，并打开**代码覆盖率**面板。

对用 `xunit` 模板创建的 xUnit 项目，面板列出了测试框架的程序集（`xunit.core`、`Microsoft.TestPlatform...`），并报告其中没有任何代码被访问。该模板没有被测项目。对单独被测项目的覆盖率没有试过。

### Container Manager {#container-manager}

**Containers** 面板找到了 Apple 的 `container` 命令行工具，显示其版本和计数，例如 "1 containers (1 running), 8 images"。列表本身一直是空的。**工具 > Container Manager...** 没有试过。

该插件还为 Dockerfile 着色。参见 [Dockerfile 高亮和补全](dockerfile.md)。

**在容器中调试 .NET 项目。** 我没有试过这项功能。项目必须面向 .NET 10 或更新版本。

- 项目右键菜单中的 **Add Container Launch Profile** 会写入一个带 `"commandName": "Docker"` 的启动配置文件。使用它时，F5 在一个新的 Linux 容器中调试项目，Ctrl+F5 在其中运行项目。程序结束后容器会被删除。
- 容器列表中的 **Attach Debugger** 把调试器附加到正在运行的容器里的 .NET 程序。
- C# [热重载](debugging.md#change-code-while-it-runs)可以在容器中使用。用 F5 启动时不需要额外设置。使用 **Attach Debugger** 时，容器启动时必须带有 `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`，并且运行的必须是项目输出文件夹中的同一次生成。否则**调试**输出中会有一行以 "No Hot Reload:" 开头的文字说明原因，调试本身不受影响。
- 刚打开项目时，它的引用还在加载。这时 OpenDevelop 可能会提示你稍后再应用一次修改。

热重载是在 Apple 芯片的 macOS 上，用 Apple 的 `container` 和一个 .NET 10 控制台应用测试的。Web 项目、Docker、Podman、Windows 和 Linux 没有测试过。

### 数据库资源管理器 {#database-explorer-and-chat}

面板显示**添加连接...** 和一个**数据库**节点。开发者在 Linux 和 macOS 上建立过到 SQLite 的连接。我没有试过。

[聊天](chat.md)是 OpenDevelop 的一部分，不是需要安装的插件。

### Code Quality {#code-quality}

它打开 **Code Quality Analyzer**，带**依赖项矩阵**选项卡、**添加程序集**和**添加当前项目程序集**按钮，以及 "Please select an assembly"。加载程序集没有试过。

### 正则表达式工具包 {#regular-expressions-toolkit}

它以文档选项卡打开。在**正则表达式**中输入模式，在下方的框中输入一些文本，然后选择**查找**。匹配项连同其**值**、**索引**、**结束**、**长度**和**群组**列出。只试过**查找**。

### AddIn Scout {#addin-scout}

选项卡打开后，左侧是插件及其路径的列表，右侧是详细信息。

### Icon Editor {#addins-that-did-not-work}

它能显示图标中各种尺寸和颜色深度的图像。开发者在 Windows 上试过，我在 macOS 上用 `v6.0.1` 打开过一个图标。

### StyleCop 规则 {#stylecop}

用 StyleCop 检查代码的 Source Analysis 插件不再提供。如果你装了它，请在**插件管理器**中卸载。现在也不需要它了：给 C# 项目[添加 NuGet 包](packages.md#add-a-package) `StyleCop.Analyzers` 即可。生成时，编译器会以警告的形式报告这些规则，编号类似 SA1300。我在 macOS 上用一个小的控制台项目和 `dotnet build` 试过这个包的 1.2.0-beta.556 版，没有在 IDE 里试过。

## 移除插件 {#remove-an-addin}

在**已安装**中选中它，选择**卸载**或**禁用**，然后重新启动。参见[插件](addins.md)。
