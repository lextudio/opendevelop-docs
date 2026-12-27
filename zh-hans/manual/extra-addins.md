# 扩展插件（预览）

仓库 [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 发布不随 OpenDevelop 安装包提供的插件。需要时从**插件管理器**安装。

> **稳定性较低，支持较少。** 这些插件不如 OpenDevelop 自带的插件稳定，获得的支持也较少。可能会有缺失的部分、未翻译的标签，以及并非在所有平台上都能工作的功能。请在 [OpenDevelop issues](https://github.com/lextudio/OpenDevelop/issues)（英文）报告问题。

## 安装插件 {#install-them}

OpenDevelop 6.0 默认信任 `lextudio/opendevelop-addins`。它的插件列在**工具 > 插件管理器**的**可用**中。它们以 `.odaddin` 文件的形式来自该仓库的 GitHub 发布版本。

1. 打开**工具 > 插件管理器**。
2. 在**可用**中选择插件并选择**安装**。不会出现确认对话框。
3. 重新启动 OpenDevelop。插件在重启后加载。

管理器提供仓库的最新发布版本，包括预发布版本。在 OpenDevelop 6.0 RC2 中它安装的是 `v6.0.0-rc2.3` 版本。十六进制编辑器是用该版本试的。`v6.0.0-rc2.1` 改过的其他插件用 `v6.0.0-rc2.1` 试过，其余的用 `v6.0.0-rc2` 试过。

`v6.0.0-rc9` 版本的插件是为 OpenDevelop 6.0.0 RC9 制作的。OpenDevelop 的开发者在 RC9 的插件管理器中安装了其中支持 macOS 的 18 个插件。没有在 Windows 和 Linux 上试过。为更早候选版本制作的插件可能无法使用。新版本会在 RC12 发布之后提供，其中包括 Windows 上的 C++ 项目。

不支持你所用系统的插件不会被安装。在 macOS 上，**C++ Binding** 显示 "Cpp Binding cannot be installed here: it supports only windows, and this is macos."。**File Type Registerer** 在 macOS 上同样无法安装。

其他 18 个插件的下载大小合计约 216 MB，其中 Stride Game Studio 就占 164 MB。

## 插件列表 {#the-addins}

备注说明的是在 macOS（Apple 芯片）上用 OpenDevelop 6.0 RC2 时的情况。Windows 和 Linux 没有试过。

| 插件 | 功能 | 在哪里找到 | 在 macOS 上的情况 |
|---|---|---|---|
| HTTP Client | 从 `.http` 文件发送请求 | **工具 > Send HTTP Request** | 可用 |
| Resource Editor | 编辑 `.resx` 文件 | 打开 `.resx` 文件 | 可用 |
| 正则表达式工具包 | 测试正则表达式 | **工具 > 正则表达式工具包** | 可用 |
| Hex Editor | 以十六进制显示二进制文件 | 打开二进制文件 | 可用 |
| Workflow Designer | 设计 Windows Workflow Foundation（CoreWF）活动 | 打开工作流 `.xaml` 文件 | 可用 |
| MewUI Designer | 设计 Aprillz.MewUI 窗口 | 打开 `.mxaml` 文件 | 可用 |
| 类图 | 绘制项目中的类型 | 项目右键菜单中的**类图** | 可用，有缺漏 |
| 探查器 | 记录 CPU 和内存分配分析数据 | **分析 > 探查器** | 可用，有缺漏 |
| 代码覆盖率 | 显示测试运行了哪些代码 | **分析 > 测试 > 运行所有代码覆盖率测试** | 可用，有缺漏 |
| Container Manager | 列出容器和镜像 | **查看 > Containers** | 部分可用 |
| [Google Cloud](google-cloud.md) | 显示 `gcloud`、Cloud Run 服务和日志，并部署到 Cloud Run | **工具 > Google Cloud...** | 能打开（尚未发布） |
| [AWS Lambda](aws-lambda.md) | 显示 `aws`、Lambda 函数和日志，并部署到 Lambda | **工具 > AWS Lambda...** | 能打开（尚未发布） |
| [Azure Functions](azure-functions.md) | 在本地创建并运行 Azure Functions 项目 | **工具 > Azure Functions...** | 能打开（尚未发布） |
| [Aspire](aspire.md) | 创建 Aspire 应用、运行 AppHost 并附加调试器 | **工具 > Aspire...** | 可用，有缺漏（尚未发布） |
| 数据库资源管理器 | 浏览数据库连接 | **查看 > 数据库资源管理器** | 面板能打开 |
| Code Quality | 显示程序集的依赖项矩阵 | **分析 > 分析代码质量** | 能打开 |
| Icon Editor | 编辑 `.ico` 文件 | 打开 `.ico` 文件 | 不可用 |
| AddIn Scout | 浏览已加载的插件树 | **工具 > AddIn Scout** | 文字缺失 |
| File Type Registerer | 注册 OpenDevelop 文件类型 | **工具 > 选项 > 常规 > 文件格式关联** | 仅限 Windows |
| Reporting | 设计报表 | 打开 `.srd` 文件 | 能打开和关闭（RC9）。删除后撤消不起作用 |
| [Stride Game Studio](#stride-game-studio) | 承载 Stride 资源和场景编辑器 | 打开 Stride 游戏的 `.sdpkg` 文件 | 可用，有缺漏（RC9） |
| C++ Binding | C++ 项目支持 | | 仅限 Windows |

## 各插件说明 {#notes-per-addin}

### HTTP Client {#http-client}

`.http` 文件有语法着色。把插入符放在某个请求上，选择**工具 > Send HTTP Request**。响应在新文档中打开，包含状态行、标头和正文。

它与 ASP.NET Core 项目配合得很好。`webapi` 模板会生成 `Api.http`，其中有一个 `GET {{Api_HostAddress}}/weatherforecast/` 请求：

1. 用**不调试运行项目**运行项目。“输出”窗口显示地址，例如 `Now listening on: http://localhost:5104`。`Api.http` 顶部的 `@Api_HostAddress` 是同一地址。
2. 把插入符放在 `GET` 行上并发送。响应显示 `HTTP/1.1 200 OK` 和 JSON 格式的天气预报。

响应文档打开时处于未修改状态，因此**全部保存**和生成不会要求你保存它。

失败的请求会显示一个带原因的错误窗口，例如 "Request failed: Connection refused (127.0.0.1:18766)"。选择**继续**关闭它。

### Resource Editor {#resource-editor}

它显示每个资源的**名称**、**类型**、**内容**和**注释**，并有一个**筛选**框。

### Hex Editor {#hex-editor}

它显示偏移量、字节和文本，每行 16 个字节，列标为 `0` 到 `F`。编辑器较窄时，水平滚动条移动字节和文本，偏移量列保持不动。

文本列为每个字节显示一个字符：可打印的 ASCII 字符原样显示，其他字节显示为点。

在任一列中拖过字节即可选中它们。选区在该列中高亮，在另一列中以轮廓标出。单击某个字节会把插入符放在上面，另一列中同一字节以虚线框标记。视图滚动后两者都有效。复制字节没有试过。

### Workflow Designer 和 MewUI Designer {#workflow-designer-and-mewui-designer}

两者都以**设计**视图和源码视图并排打开，并带工具箱。

- **Workflow Designer：** 工具箱列出 60 个活动，状态栏报告工作流中的活动数。
- **MewUI Designer：** 预览绘制窗口。

### Stride Game Studio {#stride-game-studio}

OpenDevelop 的开发者在 macOS 上用 `v6.0.0-rc9` 版本打开过场景。同一时间只能打开一个 Stride 游戏。

用旧版 Stride 制作的游戏需要升级，例如从 4.3 升级到 4.4。OpenDevelop 会先询问，并列出要改动的内容：

- **Skip**（跳过）：什么也不改，游戏不会打开。
- **Upgrade**（升级）：修改项目并打开游戏。原来的项目文件保存在游戏旁边名为 `.stride-backup-` 加时间的文件夹中。

升级可能会损坏资源，所以请先提交或复制游戏。在这个版本中，选择 **Skip** 之后请重新启动 OpenDevelop：在此之前任何 Stride 游戏都打不开，尽管提示说可以关闭文件再重新打开。

我在搭载 Apple 芯片的 macOS 上，用 OpenDevelop 6.0.0 RC9 和一个没有资源的小游戏试过这两种回答。在 `v6.0.0-rc9` 之前的版本中，升级不会询问，直接进行。

### 类图 {#class-diagram}

在**项目**面板中项目的右键菜单里选择**类图**。它创建 `<project>.cd` 并绘制项目中的类型。状态栏统计类型及其关系的数量。

`record` 在主构造函数中声明的属性不显示，只出现记录体中的属性。

### 探查器 {#profiler}

**分析 > 探查器 > 分析当前项目（CPU）**启动启动项目并显示一个小窗口 "Collecting samples..."。使用程序后，选择**停止并显示报告**。报告以 `cpu.nettrace` 打开，带时间线和**调用树**。其文件保存在解决方案的 `.od/profiling` 文件夹中。

对 ASP.NET Core 项目，调用树的大部分是 `dotnet run` 进程（`Microsoft.DotNet.Cli...`），而不是 Web 应用程序。探查器没有用控制台或桌面项目试过。

### 代码覆盖率 {#code-coverage}

**分析 > 测试 > 运行所有代码覆盖率测试**生成测试，用 AltCover 运行它们，并打开**代码覆盖率**面板。

对用 `xunit` 模板创建的 xUnit 项目，面板列出了测试框架的程序集（`xunit.core`、`Microsoft.TestPlatform...`），并报告其中没有任何代码被访问。该模板没有被测项目。对单独被测项目的覆盖率没有试过。

### Container Manager {#container-manager}

**Containers** 面板找到了 Apple 的 `container` 命令行工具，显示其版本和计数，例如 "1 containers (1 running), 8 images"。列表本身一直是空的。**工具 > Container Manager...** 没有试过。

该插件还为 Dockerfile 着色。这尚未发布；参见[Dockerfile 高亮和补全](dockerfile.md)。

**在容器中调试 .NET 项目。**这也尚未发布，我没有试过。项目必须面向 .NET 10 或更新版本。

- 项目右键菜单中的 **Add Container Launch Profile** 会写入一个带 `"commandName": "Docker"` 的启动配置文件。使用它时，F5 在一个新的 Linux 容器中调试项目，Ctrl+F5 在其中运行项目。程序结束后容器会被删除。
- 容器列表中的 **Attach Debugger** 把调试器附加到正在运行的容器里的 .NET 程序。
- C# [热重载](debugging.md#change-code-while-it-runs)可以在容器中使用。用 F5 启动时不需要额外设置。使用 **Attach Debugger** 时，容器启动时必须带有 `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`，并且运行的必须是项目输出文件夹中的同一次生成。否则**调试**输出中会有一行以 "No Hot Reload:" 开头的文字说明原因，调试本身不受影响。
- 刚打开项目时，它的引用还在加载。这时 OpenDevelop 可能会提示你稍后再应用一次修改。

热重载是在 Apple 芯片的 macOS 上，用 Apple 的 `container` 和一个 .NET 10 控制台应用测试的。Web 项目、Docker、Podman、Windows 和 Linux 没有测试过。

### 数据库资源管理器 {#database-explorer-and-chat}

面板显示**添加连接...** 和一个**数据库**节点。没有试过任何连接。

从 6.0.0 RC5 起，[聊天](chat.md)是 OpenDevelop 的一部分，不再是需要安装的插件。

### Code Quality {#code-quality}

它打开 **Code Quality Analyzer**，带**依赖项矩阵**选项卡、**添加程序集**和**添加当前项目程序集**按钮，以及 "Please select an assembly"。加载程序集没有试过。

### 正则表达式工具包 {#regular-expressions-toolkit}

它以文档选项卡打开。在**正则表达式**中输入模式，在下方的框中输入一些文本，然后选择**查找**。匹配项连同其**值**、**索引**、**结束**、**长度**和**群组**列出。只试过**查找**。

### AddIn Scout {#addin-scout}

选项卡打开后左侧是树，右侧是详细信息，但在 macOS 上树项和标签没有文字，因此无法使用。

### 不可用的插件 {#addins-that-did-not-work}

- **Icon Editor：** 旧的 16 色图标打开失败，提示 "Value does not fall within the expected range."。32 位图标能打开并列出其尺寸，但预览是空白的。

### StyleCop 规则 {#stylecop}

用 StyleCop 检查代码的 Source Analysis 插件在 6.0.0 RC12 中移除，也不再需要它：给 C# 项目[添加 NuGet 包](packages.md#add-a-package) `StyleCop.Analyzers` 即可。生成时，编译器会以警告的形式报告这些规则，编号类似 SA1300。我在 macOS 上用一个小的控制台项目和 `dotnet build` 试过这个包的 1.2.0-beta.556 版，没有在 IDE 里试过。

## 移除插件 {#remove-an-addin}

在**已安装**中选中它，选择**卸载**或**禁用**，然后重新启动。参见[插件](addins.md)。
