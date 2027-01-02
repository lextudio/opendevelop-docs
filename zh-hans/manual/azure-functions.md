# Azure Functions

Azure Functions 插件用 Azure Functions Core Tools（`func`）创建 Azure Functions 项目、添加函数、在你的电脑上运行它们，并启动 Azurite 存储模拟器。一切都在本地运行：你不需要 Azure 账号，也不会向 Azure 部署任何东西。

> **新增，预览版。**此插件包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 版本中，适用于 OpenDevelop 6.0.0 及更高版本。请按照[扩展插件](extra-addins.md)中的说明，从**插件管理器**安装。

## 先要准备什么 {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) 第 4 版。插件创建的是 .NET 8、.NET 9 或 .NET 10 的独立工作进程（isolated worker）模型项目。
- 与所选框架对应的 [.NET SDK](dotnet-sdks.md)。
- 要运行需要存储连接的定时器、队列和 blob 函数，还需要 [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite)，例如用 `npm install -g azurite` 安装。HTTP 函数不需要它。

## 告诉 OpenDevelop 工具在哪里 {#tell-opendevelop-where-the-tools-are}

如果 `func` 或 Azurite 装在插件不查找的位置，请在**工具 > 选项 > 工具 > Azure Functions** 里指定。每个输入框都会显示自动查找的结果，留空即使用该结果。你指定了文件后就只用它：如果它不存在，Azure Functions 窗口会如实提示。

## 创建项目 {#create-a-project}

1. 选择**工具 > Azure Functions...**。状态行显示找到了 `func`、.NET SDK 和 Azurite 中的哪些。
2. 选择 **New Project...** 并填写表单：创建项目的文件夹（用**浏览...**选取）、项目名称、目标框架（`net8.0`、`net9.0` 或 `net10.0`）以及第一个函数的触发器模板。选择**确定**。
3. 等待。在搭载 Apple 芯片的 Mac 上，真实的 `func init` 和 `func new` 各用了大约 30 秒。完成后，窗口底部的那一行会显示 "Created" 和项目文件夹。
4. 用**文件 > 打开 > 解决方案**打开新的 `.csproj`。

**New Function...** 会向当前打开的解决方案里带 `host.json` 的项目添加函数。

## 运行 {#run-it}

选择 **Run (func start)**。它会在**终端**面板里、在项目文件夹中启动 `func start`，并要求该文件夹受信任。终端会列出各个函数及其地址；HTTP 函数在 `http://localhost:7071/api/<name>` 上响应。

**Start Azurite** 在终端里运行 Azurite，数据保存在 OpenDevelop 的本地应用程序数据文件夹中。**Use Azurite Storage** 把项目 `local.settings.json` 里的 `AzureWebJobsStorage` 设为 `UseDevelopmentStorage=true`。由 `func init` 创建的项目本来就是这个值，所以它用于指向其他存储的项目。

## 测试过什么 {#what-was-tried}

整个流程在 macOS 上的 OpenDevelop 6.0 里走通过，使用 Core Tools 4.17.0 和 .NET 11 SDK，由一个驱动 IDE 的测试完成：**New Project...** 创建了一个带 HTTP 函数的 .NET 10 项目，打开该项目，**New Function...** 添加了一个定时器函数，**Use Azurite Storage** 保持了原设置，**Run (func start)** 在终端里启动了项目，项目在 `http://localhost:7071/api/Function1` 上回应 "Welcome to Azure Functions!"。整个过程大约三分半钟。第二次运行使用了 Azurite：创建了一个带定时器函数的项目，用 **Start Azurite** 启动 Azurite，再运行项目；宿主报告它正在运行。第三次运行创建了一个带队列函数的项目，往它的队列里放了一条消息，运行项目后，函数从队列里取走了这条消息。没有 Azurite 时，同类项目在启动时会停下，报告端口 10000 "Connection refused"。其他模板只在 IDE 之外手动试过，Windows 和 Linux 没有试过。
