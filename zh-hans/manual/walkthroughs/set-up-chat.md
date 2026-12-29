<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 配置聊天

将 Codex、Claude Code 或 OpenCode 接入“聊天”窗口。

这是 IDE 中的学习导览**配置聊天**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 安装命令行工具 {#install}

“聊天”使用你自行安装的工具，装一个就够了。计算机上有 Node.js 后，打开“终端”面板并运行你选择的那一行。

Codex：

```bash
npm install -g @openai/codex
```

Claude Code：

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode：

```bash
npm install -g opencode-ai
```

## 2. 登录 {#sign-in}

在“终端”面板中运行你所用工具的那一行，并按提示回答问题：

```bash
codex login
claude auth login
opencode auth login
```

你发送的内容会按该工具的条款传给它的服务。

## 3. 在聊天中选择工具 {#open}

打开“聊天”窗口，在代理列表中选择你的工具。如果显示“未安装”，请重启 OpenDevelop，让它找到新工具。

IDE 中的按钮：**打开聊天**

## 4. 提个问题 {#ask}

打开一个解决方案，输入“这个项目是做什么的？”之类的问题，然后按 Ctrl+Enter。如果代理要修改文件或运行命令，可能会请求你的许可。

## 5. 让它补全代码 {#complete}

在编辑器中按 Alt+\\ 请求建议，按 Tab 接受。用于此功能的代理和模型在“工具 > 选项 > 文本编辑器 > AI 补全”中设置。

## 更多内容 {#read-more}

- [聊天和 AI 代码补全](../chat.md)
