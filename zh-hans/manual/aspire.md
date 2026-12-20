# Aspire

[Aspire](https://aspire.dev/) 从一个 C# 项目（即 **AppHost**）启动一组服务。Aspire 插件用你自己的 `aspire` 命令行工具创建这类应用，并在 OpenDevelop 里运行它们。

它还没有发布。该插件位于 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 仓库，没有列在插件管理器里。它需要 OpenDevelop 6.0.0 RC4 或更高版本。[F5](#run-with-f5) 需要 6.0.0 RC5。

## 你需要什么 {#what-you-need}

- **Aspire CLI**。参见[安装方法（英文）](https://aspire.dev/get-started/install-cli/)。我用的是 17.0.2 版。
- .NET SDK。
- 只有在容器里运行的资源（例如 Redis 缓存）才需要 Docker 或 Podman。

OpenDevelop 依次在以下位置查找 `aspire`：**工具 > 选项 > 工具 > Aspire** 里的路径，变量 `OD_ASPIRE`，然后是 `PATH` 和常见安装目录。CLI 使用你在**工具 > 选项 > .NET SDK** 里选定的 .NET SDK。在你不信任的文件夹里，**Add Aspire Support**、**Run** 和 **Add an Integration** 不会运行。

## 开始使用 Aspire {#start-with-aspire}

**新应用。** 选择**文件 > New Aspire App...**，或 Aspire 窗口里的同名按钮。指定文件夹和名称。OpenDevelop 会创建 Aspire 入门解决方案（一个 AppHost、服务默认值项目、一个 Web 前端和一个 API），打开它并把 AppHost 设为启动项目。第一次还会下载模板。

**现有解决方案。** 在解决方案或 Web 项目的右键菜单里选择 **Add Aspire Support...**，然后选中要由 Aspire 启动的项目。一个新的 AppHost 项目会加入解决方案并成为启动项目。如果解决方案里已经有 AppHost，这些项目会添加到它里面。你的服务项目不会被改动。要把一个服务连接到另一个服务，请自己在 AppHost 的源代码里使用 `WithReference`。

## 按 F5 运行 {#run-with-f5}

从 6.0.0 RC5 起。

当 AppHost 是启动项目时，按 **F5** 由 IDE 启动 AppHost 和它的 .NET 服务，不经过 `aspire` 命令。容器和其他程序仍由 Aspire 启动。

- 调试器会附加到每个设有断点、或使用了设有断点的库的服务，从程序启动时就开始。如果 AppHost 有断点，也会调试 AppHost。如果没有任何断点，则什么也不调试，Aspire 窗口会说明这一点。
- 只想调试一个项目时，在 Aspire 窗口里右键单击它，选择 **Debug This Project on F5**。
- 同时调试多个程序时，参见[调试多个程序](debugging.md#debug-several-programs)。
- **Ctrl+F5** 不带调试器运行全部内容。**Shift+F5** 停止 AppHost 和所有服务。
- 解决方案之外的服务，或单个 C# 文件，会运行但不会被调试。
- 浏览器不会自动打开。请使用 Aspire 窗口里的 **Open the Aspire Dashboard**。
- AppHost 的输出在“输出”面板的 **Aspire** 类别里。如果你调试 AppHost，调试输出里也会有它，其中包含仪表板的登录令牌。分享该输出之前请删掉令牌。

## Aspire 窗口 {#the-aspire-window}

用**工具 > Aspire...** 打开。工具栏下面的那一行显示 CLI 版本、AppHost 以及它是否在运行。

| 按钮或菜单项 | 作用 |
|---|---|
| **Run** | 在终端里运行 `aspire run`。列表随后显示各资源的状态、健康状况和端点。 |
| **Stop** | 停止 AppHost 及其资源。 |
| **Attach the Debugger** | 附加到选中的 .NET 项目。断点从附加那一刻起生效，而不是从程序启动时。 |
| **Follow the Selected Resource's Logs** | 打开一个带日志的终端选项卡。 |
| **Add an Integration** | 在终端里运行 `aspire add`。 |
| **Check Environment** | 运行 `aspire doctor`，并在消息框里显示结果。 |
| **Open the Aspire Dashboard** | 在浏览器里打开仪表板。 |

资源的右键菜单还可以在浏览器里打开它，以及启动、停止、重新启动或重新生成它。

## HTTPS 开发证书 {#the-https-development-certificate}

**Run** 从不更改你电脑信任的内容。如果终端提示 HTTPS 开发证书不受信任，而你想信任它，请自己运行下面的命令。系统会要求你输入密码。

```bash
aspire certs trust
```

## 机密信息 {#secrets}

命令 `aspire describe` 会打印每个资源的完整环境变量，包括机密信息。把它的输出复制到缺陷报告之前，请先检查一遍。

## 测试过什么 {#what-was-tried}

在搭载 Apple 芯片的 macOS 上，用 OpenDevelop 6.0.0 RC4 和 Aspire CLI 17.0.2，没有容器运行时，通过 IDE 的自动化进行。检查脚本在 `tests/check-aspire.py`。

- 在有两个 Web 项目的解决方案上执行 **Add Aspire Support**、**Run**，附加调试器并停在断点处，然后 **Stop**。
- **文件 > New Aspire App**，以命令方式运行，而不是用鼠标点击。
- **Follow Logs** 和 **Add an Integration** 打开了各自的终端选项卡。我没有查看日志，也没有添加集成。

在 6.0.0 RC5 上还试过在两个服务里各设一个断点后按 F5：两个服务都被调试并停在各自的行上，**Stop** 结束了它们。[按 F5 运行](#run-with-f5)一节的其余内容没有试过。

没有试过：新建应用的按钮、单个项目的菜单、仪表板和端点按钮、**Check Environment** 的结果、启动和停止单个资源、选项页、容器中的资源、Windows 和 Linux。
