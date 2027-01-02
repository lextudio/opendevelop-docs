# Web 项目

OpenDevelop 可以创建、生成和运行 .NET SDK 的 ASP.NET Core 项目类型。本页说明每种类型提供什么以及如何运行。它们的步骤相同，所以先介绍步骤。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个网页](walkthroughs/first-web-page.md)、[用 Blazor 编写 Web 应用](walkthroughs/first-blazor-app.md)、[编写 Web API](walkthroughs/first-web-api.md)。
<!-- /walkthroughs -->

## 创建、运行和停止 {#create-run-and-stop}

1. 选择**文件 > 新建 > 解决方案**，搜索模板（参见[项目类型和语言](templates.md)），输入名称，检查位置，然后选择**创建**。
2. 检查 `Properties/launchSettings.json` 中的端口。参见[设置端口](#set-the-ports)。
3. 选择**生成 > 生成解决方案**。
4. 选择**调试 > 运行（不调试）**。应用用 `dotnet` 启动。服务器会打印它监听的地址，例如 `Now listening on: http://localhost:5101`。这段文字在 IDE 的什么地方显示，本页没有核实。
5. 在浏览器中打开该地址。如果 `launchSettings.json` 中的启动配置有 `"launchBrowser": true`，服务器一有响应，页面就会自动打开。**调试 > 运行**也是这样。这由 OpenDevelop 的开发者测试过，我没有试过。即使程序启动时没有输出任何内容，浏览器也会打开。如果想先运行起始页的代码，让其中的断点在浏览器打开之前命中，请在项目选项的 **ASP.NET Core 启动**页勾选**打开浏览器前先请求起始页**。它默认关闭。

要在断点处停下，请改用**调试 > 运行**启动。参见[调试 Web 应用](#debug-a-web-app)。

## 设置端口 {#set-the-ports}

`Properties/launchSettings.json` 保存应用监听的地址，每个配置文件（`http` 和 `https`）有一个列表。在本页使用的版本中，在 OpenDevelop 中创建的项目，每个地址的端口可能是 `0`：

```json
"applicationUrl": "http://localhost:0"
```

这样应用在启动时会停止，并显示消息 “Dynamic port binding is not supported when binding to localhost”。这在 **ASP.NET Core Web API** 上出现过。请检查你创建的任何 Web 项目中的这个文件，把 `0` 换成固定数字，例如：

```json
"applicationUrl": "http://localhost:5100"
```

在 `https` 配置文件中，该值有两个地址，例如 `"https://localhost:7100;http://localhost:5100"`。运行项目之前请保存文件。本页的其他项目都是这样把端口设为固定数字后运行的。

## 项目类型 {#the-project-types}

| 模板 | 得到什么 | 运行后 |
|---|---|---|
| **ASP.NET Core 空**（ASP.NET Core Empty） | `Program.cs`，用一段文本回应每个请求 | `GET /` 返回 `Hello World!` |
| **ASP.NET Core Web API** | 带 `/weatherforecast` 端点的 `Program.cs`、一个 `.http` 文件、一个 OpenAPI 文档 | `GET /weatherforecast` 返回 JSON |
| **ASP.NET Core Web 应用(Razor Pages)**（ASP.NET Core Web App (Razor Pages)） | `Pages/`，含 `.cshtml` 页面及其 `.cshtml.cs` 类 | `GET /` 返回主页 |
| **ASP.NET Core Web 应用(模型-视图-控制器)**（ASP.NET Core Web App (Model-View-Controller)） | `Controllers/`、`Models/` 和 `Views/` | `GET /` 返回主页 |
| **Blazor Web 应用**（Blazor Web App） | `Components/`，含 `App.razor`、布局以及 `Counter.razor` 等页面 | `GET /` 返回应用页面 |
| **Blazor WebAssembly 独立应用**（Blazor WebAssembly Standalone App） | `App.razor`、`Layout/`、`Pages/`；在浏览器中运行 | `GET /` 返回加载该应用的页面 |
| **ASP.NET Core gRPC 服务**（ASP.NET Core gRPC Service） | `Protos/greet.proto` 和 `Services/GreeterService.cs` | 回应 gRPC 客户端 |
| **辅助角色服务**（Worker Service） | `Program.cs` 和 `Worker.cs`；没有网页 | 每秒记录一行日志 |

它们都能在 OpenDevelop 中生成和启动。下面每种类型有一节，之后是它们共有的功能。

### Web API {#web-api}

`Program.cs` 映射 `GET /weatherforecast`，它以 JSON 返回五条天气预报的列表。在开发环境中，模板还在 `/openapi/v1.json` 提供一个 OpenAPI 文档。项目中有一个带示例请求的 `.http` 文件。

### Razor Pages 和 MVC {#razor-pages-and-mvc}

两者都在服务器上生成页面。Razor Pages 项目把每个页面保存为一个 `.cshtml` 文件，旁边是 `.cshtml.cs` 类，共享布局在 `Pages/Shared` 中。MVC 项目在 `Controllers/` 中有 `HomeController`，在 `Views/Home` 中每个操作对应一个视图。

### Blazor {#blazor}

**Blazor Web 应用**在服务器上渲染它的组件，例如 `Counter.razor`。**Blazor WebAssembly 独立应用**本身没有服务器代码：浏览器下载 .NET 运行时并运行这些组件。两者的组件都是带有标记和 `@code` 块的 `.razor` 文件。编辑器把 `.razor` 文件当作 Razor，把 `.razor.css` 文件当作 CSS。

### gRPC {#grpc}

服务在 `Protos/greet.proto` 中描述，由 `Services/GreeterService.cs` 实现。浏览器向服务地址发送的普通请求会得到 `400 Bad Request`，因为该地址使用 gRPC 而不是普通 HTTP。请用 gRPC 客户端调用它。本页没有试过任何客户端。

### 辅助角色服务（Worker Service） {#worker-service}

辅助角色服务是在后台运行、没有网页的程序。`Worker.cs` 中有一个每秒记录一次时间的循环，`Program.cs` 启动它。用**调试 > 运行（不调试）**运行；日志行出现在程序的控制台输出中。

“新建项目”窗口可能列出两个名为**辅助角色服务**的模板。如果你的 .NET SDK 安装了 Microsoft 标识模板包，其中一个来自该包，是一个较旧的、不同的项目。请选择短名称为 `worker` 的那一项；窗口在模板说明下方显示短名称。

## 调试 Web 应用 {#debug-a-web-app}

在处理请求的代码中设置断点，例如在 Web API 项目的 `/weatherforecast` 处理程序中的某一行，然后选择**调试 > 运行**。应用启动后，从浏览器或 `.http` 文件发送请求。调试器停在该行，**局部变量**面板显示处理程序的变量。在试过的 Web API 项目中，面板列出了 `index` 和 `summaries`。继续操作请使用[调试](debugging.md)中说明的命令。

页面自身的代码在 Chrome、Edge 或 Chromium 中调试。不支持 Arc。要使用其他 Chromium 浏览器，请在启动 OpenDevelop 之前把变量 `CHROME_PATH` 设为它的程序路径。这一点我没有试过。

浏览器使用全新的空白配置文件启动，所以你在其中没有登录任何网站。Edge 以来宾身份打开，因为它原本会用 Windows 的工作账号登录并同步你的数据。调试结束时，OpenDevelop 会删除这个配置文件。这些来自源代码，我还没有试过。

## 在 Firefox 中调试 {#debug-in-firefox}

来自[扩展插件](extra-addins.md)的插件 **Firefox debugger** 用于调试 Firefox 及基于它的浏览器中的页面。它需要 [Node.js](https://nodejs.org/)。它适用于你带 `.vscode/launch.json` 文件打开的文件夹。添加一个包含 `"type": "firefox"` 和 `"request": "launch"` 的配置，磁盘上的页面用 `"file"`，来自服务器的页面用 `"url"` 和 `"webRoot"`。然后选择**调试 > 运行**。不支持 `attach` 配置。页面加载时运行的代码中的断点第一次可能错过，请重新加载页面。

在 Ubuntu 上，Firefox 是 snap 包，无法读取临时配置文件。调试会以“connect ECONNREFUSED”结束，而 Firefox 保持打开。请把配置中的 `"tmpDir"` 设置为工作区内的一个文件夹。

开发者在 macOS 上使用较早的构建在 Zen 中调试过一个页面。我没有试过。

## 编辑 Web 项目的文件 {#editing-the-files-of-a-web-project}

编辑器把 `.razor` 文件按 Razor 着色，`.razor.css` 文件按 CSS 着色，`.cs` 文件按 C# 着色。本页没有试过 `.razor` 和 `.cshtml` 文件内的代码补全，以及正在运行的 Web 应用的热重载。

## 发布 {#publish}

在**项目**面板中右键单击 Web 项目，选择**发布到文件夹...**。ASP.NET Core 项目有这个命令，其他程序使用[**发布…**](publishing.md)。根据它背后的代码，它会询问配置文件、配置和输出文件夹（默认是 `bin/Release/publish`），运行 `dotnet publish`，成功后打开该文件夹。它可以读取 `.pubxml` 配置文件。本页没有实际运行过发布。对于其他目标，例如容器或云服务，请在[终端](terminal.md)中用目标所需的选项运行 `dotnet publish`。

## 未涵盖的内容 {#not-covered}

“新建项目”窗口中的其他 Web 模板，例如带 Microsoft 标识、Angular 或 React 的模板，本页没有运行过。
