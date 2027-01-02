# 聊天和 AI 代码补全

聊天（Chat）窗口是 OpenDevelop 的一部分。它不附带 AI 模型。它与 Codex、Claude Code 和 OpenCode 命令行工具配合使用，你需要自行安装并登录。插件 [Copilot CLI for Chat](#github-copilot) 会增加 GitHub Copilot。你发送的内容及其周围的代码会按所用工具的条款传给该工具的服务。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[配置聊天](walkthroughs/set-up-chat.md)。
<!-- /walkthroughs -->

## 聊天 {#chat}

用**视图 > 聊天**打开。你可以选择模型，以及模型支持时的推理强度和快速模式。代理工作时你可以发送另一条消息：它可以引导当前回复、排队等待，或停止回复并立即处理。

代理可以读取 IDE 掌握的信息：打开的文档（包括未保存的修改）、**错误列表**、解决方案、已暂停程序的调用堆栈和变量，以及最近一次的测试结果。它们不能通过这种方式启动生成或测试。代理读取的内容和你的消息一样，会传给该工具的服务。

你还可以在**工具 > 选项 > 工具 > MCP 服务器**中添加自己的 MCP 服务器，一次设置，所有代理都能使用。打开的解决方案文件夹中的 `.mcp.json` 文件，在你[信任该文件夹](workspace-trust.md)后会添加其中的服务器。我没有试过。

## GitHub Copilot {#github-copilot}

来自[扩展插件](extra-addins.md)的插件 **Copilot CLI for Chat** 把 GitHub Copilot CLI 添加到聊天窗口的代理列表中。使用 `npm install -g @github/copilot` 安装 Copilot CLI 1.0 或更高版本，并用 `copilot login` 登录。如果 OpenDevelop 找不到它，请把变量 `OD_COPILOT_BIN` 设置为它的完整路径。开发者在 Ubuntu 上的 OpenDevelop 6.0.2 中安装了此插件，并在代理列表中看到了 Copilot CLI，标记为未安装。没有试过与它对话。

## AI 代码补全 {#ai-code-completion}

你在 Chat 中选择的代理可以在插入符处建议代码。按 **Alt+\\** 请求建议，按 **Tab** 接受。键入时自动建议默认关闭。要让补全使用另一个代理或模型，打开**工具 > 选项 > 文本编辑器 > AI 补全**。

## 试过什么 {#what-was-tried}

在搭载 Apple 芯片的 macOS 上，用 6.0.0 的测试版，通过 IDE 的自动化接口：**视图 > 聊天**存在，C# 文件的编辑器提供 Chat 的补全来源。我没有发送消息或请求建议，所以本页其余内容都来自发布说明。Windows 和 Linux 没有试过。
