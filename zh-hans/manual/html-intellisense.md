# HTML IntelliSense

OpenDevelop 无需任何设置即可打开 HTML 文件并着色。补全、悬停提示、错误提示、格式化和大纲需要两样 OpenDevelop 不会安装的东西：

1. [Node.js](https://nodejs.org)。
2. npm 包 `vscode-langservers-extracted`，其中包含 HTML 语言服务器。

Razor 文件中的 HTML 部分使用同一个服务器。它们的 C# 支持不依赖它。

## 安装 {#install}

安装 Node.js，然后运行：

```bash
npm install --global vscode-langservers-extracted
```

重新启动 OpenDevelop，它在启动时查找两者。

## 如果找不到 {#if-it-is-not-found}

从桌面启动的程序，其 `PATH` 可能与终端中的不同，例如使用 `nvm` 时就会这样。要么从能运行 `node` 的终端启动 OpenDevelop，要么在启动前自己指定服务器：

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

在 Windows 上，把该变量设为 `vscode-html-language-server.cmd` 的完整路径。`OD_NODE_BIN` 以同样方式指定 Node.js 程序。

OpenDevelop 的日志会说明缺少什么：`NodeMissing` 表示未找到 Node.js，`LanguageServerMissing` 表示未找到该包。
