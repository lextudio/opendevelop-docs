# Dockerfile 高亮和补全

此功能尚未发布。它是 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 仓库中 Container Manager 插件的一部分，需要 OpenDevelop 6.0.0 RC4 或更新版本。撰写本文时该插件尚未发布。

仅凭该插件，OpenDevelop 就能为 Dockerfile 着色。补全、悬停提示、问题提示、格式化和大纲需要一个 OpenDevelop 不会安装的语言服务器。你不需要 Docker。

## 哪些文件 {#which-files}

插件识别以下名称，不区分大小写：

- `Dockerfile` 和 `Dockerfile.*`
- `Containerfile` 和 `Containerfile.*`
- `*.dockerfile` 和 `*.containerfile`

扩展名属于其他语言的文件仍归该语言。`Dockerfile.cs` 是 C# 文件。

## 语言服务器提供什么 {#what-the-language-server-gives-you}

有了语言服务器，Dockerfile 支持：

- 问题提示：显示在**错误列表**中并以波浪线标出。文本修正后即消失。
- 补全：手动触发或键入时出现。
- 悬停提示。
- 转到定义。在 `COPY --from=build` 上会跳到名为 `build` 的阶段。
- 格式化：缩进续行。
- 语义着色。
- **大纲**面板。
- 重命名。把插入符放在阶段名上按 Ctrl+R，或使用**查找**菜单。声明及其引用处（例如 `COPY --from=...`）一起修改。只有原名称含有 `-` 或 `.` 时，新名称才可以包含它们。
- 快速修复。插入符处的灯泡提供服务器给出的修复，例如把 `from` 改成大写。这需要用新 SDK 生成的 Container Manager 包。

查找引用不可用，因为该服务器不提供此功能。

## 安装语言服务器 {#install-the-language-server}

你需要两样东西：

1. [Node.js](https://nodejs.org)。
2. npm 包 `dockerfile-language-server-nodejs`，它的命令是 `docker-langserver`。它就是 MIT 许可证的 [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server)。

安装 Node.js，然后运行：

```bash
npm install --global dockerfile-language-server-nodejs
```

之后重新打开任意 Dockerfile 即可。不需要重新启动 OpenDevelop。

## OpenDevelop 在哪里查找 {#where-opendevelop-looks}

OpenDevelop 按以下顺序查找服务器，找到即停：

1. 环境变量 `OD_DOCKERFILE_LSP_BIN`，其值是服务器的完整路径。一旦设置，就不再查找其他位置。
2. `PATH`。
3. 在 macOS 和 Linux 上：`/opt/homebrew/bin`、`/usr/local/bin`、`~/.npm-global/bin` 和 `nvm` 的各版本。在 Windows 上：`%APPDATA%\npm` 和 `Program Files\nodejs`。

OpenDevelop 用在服务器旁边找到的 `node` 来运行它。所以 `nvm` 可以正常工作，你不必从终端启动 OpenDevelop。

## 如果找不到 {#if-it-is-not-found}

此时打开 Dockerfile 会在**错误列表**中添加一条消息（不是错误）。它的来源是 **Container Manager**，内容说明缺少的是 Node.js 还是 npm 包。着色仍然有效。

在该消息的右键菜单中选择 **Open Help Link** 即可打开本页。按上文安装缺少的东西，然后重新打开一个 Dockerfile。

## 试过什么 {#what-was-tried}

在搭载 Apple 芯片的 macOS 上，使用在 `PATH` 中找到的 `dockerfile-language-server-nodejs` 0.15.0，在 IDE 中：问题提示、补全、悬停提示、转到定义、格式化、语义着色和**大纲**面板均正常，对名为 `Dockerfile.dev` 的文件也一样。灯泡在编辑器中应用了一个修复。一个阶段在声明处和引用处被重命名。该重命名是通过语言服务完成的；重命名对话框本身没有试过。缺少服务器时的消息、其链接以及无需重启即可找到服务器，是用服务器的替身试的。

在 Linux 上，只有查找服务器的测试在容器中通过。没有在那里试过 IDE。Windows 完全没有试过。
