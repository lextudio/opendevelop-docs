# OpenDevelop 用户手册

本手册面向用 OpenDevelop 编写程序的人，介绍的是 6.0.2 版。[官方支持的系统](installation.md#supported-systems)是 Windows、macOS 和 Ubuntu，对其他 Linux 发行版只是尽力而为。

## 从这里开始 {#start-here}

1. [安装 OpenDevelop](installation.md)：下载、启动并选择 .NET SDK。
2. [你的第一个项目](first-project.md)：创建、生成并运行一个控制台程序。
3. [项目和解决方案](projects.md)：打开解决方案、添加文件和引用、选择启动项目。

下面的页面按你的需要分组：教程让你边做边学，操作指南帮你完成某项任务，参考页列出可查阅的事实。

## 教程 {#tutorials}

- [你的第一个项目](first-project.md)：创建、生成并运行一个控制台程序。
- [一个解决方案里的多个项目](several-projects.md)：添加类库、引用它并运行。
- [学习导览](walkthroughs.md)：C#、桌面、Web 和移动程序，调试、Git、聊天和插件的简短指南。

## 操作指南 {#everyday-work}

### 设置 {#setting-up-the-ide}

- [安装 OpenDevelop](installation.md)：下载、启动并选择 .NET SDK。
- [网页版 OpenDevelop](web.md)：不用安装，在 Chrome 或 Edge 里使用 IDE（预览版），以及文件保存在哪里。
- [把网页版放到自己的服务器上](web-server.md)：用自己的地址提供网页版。
- [字体、颜色和主题](appearance.md)：IDE 主题、编辑器字体和代码颜色。
- [窗口、面板和布局](windows.md)：显示和隐藏面板，保存和应用布局，以及布局保存在哪里。
- [插件](addins.md)：用插件管理器安装、更新和移除插件。
- [扩展插件（预览）](extra-addins.md)：opendevelop-addins 仓库里的插件。
- [HTML IntelliSense](html-intellisense.md)：为 HTML 文件安装语言服务器。
- [Dockerfile 高亮和补全](dockerfile.md)：为 Dockerfile 着色并安装其语言服务器。

### 编写代码 {#write-code}

- [项目和解决方案](projects.md)：打开解决方案、添加文件和引用、选择启动项目。
- [编辑代码](editor.md)：补全、导航、搜索、重构和格式化。
- [书签](bookmarks.md)：标记代码行并在它们之间跳转。
- [聊天和 AI 代码补全](chat.md)：使用你自己安装的编程代理。
- [翻译 .resx 文件](translator.md)：编辑并检查译文。
- [一起翻译多个文件](translation-projects.md)：应用的所有文件在一个列表里，使用同一套术语。
- [搜索](search.md)：在文件中查找文本，阅读“搜索结果”面板。
- [NuGet 包](packages.md)：添加、移除和还原项目的包。
- [文本模板（T4）](text-templates.md)：运行生成代码或文本的 `.tt` 模板。
- [可视化设计器](designers.md)：XAML 文件和窗体的设计视图。
- [F# 项目](fsharp.md)：F# 有哪些功能可用、文件的顺序、脚本、测试和调试。
- [在 WPF 和 Windows Forms 中使用 Visual Basic 和 F#](vb-fsharp-desktop.md)：模板、设计器和一项生成限制。
- [C++ 项目](cpp-projects.md)：在 Windows 上需要安装什么，以及错误信息的含义。
- [Python](python.md)：Python 的代码补全、运行、调试和测试（预览版插件）。
- [PowerShell](powershell.md)：编写、运行和调试脚本及 Pester 测试（预览版插件）。
- [.NET MAUI 设计器](maui-designer.md)：在 macOS、Windows 和 Linux 上设计 MAUI 页面（预览版插件）。

### 生成、运行和测试 {#build-run-and-test}

- [生成](building.md)：生成命令、配置、错误和包。
- [错误和任务](problems.md)：“错误列表”和“任务列表”面板。
- [调试](debugging.md)：断点、单步执行、变量和启动配置文件。
- [单元测试](unit-testing.md)：用“单元测试”面板查找、运行和调试测试。
- [Web 项目](web-projects.md)：创建并运行 ASP.NET Core 项目：Web API、Razor Pages、MVC、Blazor、gRPC。
- [Android SDK 和模拟器](android.md)：Android SDK 管理器和设备管理器。
- [Android 应用](android-apps.md)：生成 Android 应用并在模拟器中运行，包括从命令行和用调试方式运行。
- [iOS 应用](ios-apps.md)：生成 iOS 应用并在 iOS 模拟器中运行，包括从命令行和用调试方式运行。
- [发布程序](publishing.md)：生成磁盘映像、安装包、Android 应用或用于 Web 服务器的文件夹。
- [阅读没有源代码的程序集](assemblies.md)：把 .dll 或 .exe 作为由 C# 文件组成的只读项目打开。
- [用 OpenDevelop 代替 ILSpy](ilspy.md)：搜索、分析、元数据、IL、比较和 PDB 文件。

### 其他工具 {#other-tools}

- [Git](git.md)：查看改动的文件和行，提交、比较并阅读历史记录。
- [GitHub](github.md)：登录，以及克隆并打开仓库。
- [终端](terminal.md)：IDE 内置的命令行。
- [C# 和 F# 交互窗口](interactive.md)：不需要项目，输入代码就能运行。
- [Google Cloud](google-cloud.md)：查看 Cloud Run 服务和日志，并用 `gcloud` 部署到 Cloud Run（预览插件）。
- [AWS Lambda](aws-lambda.md)：查看 Lambda 函数和日志，并用 `dotnet lambda` 部署到 Lambda（预览插件）。
- [Azure Functions](azure-functions.md)：用 Core Tools 在本地创建并运行 Azure Functions 项目（预览插件）。

### 解决问题 {#fix-problems}

- [故障排除](troubleshooting.md)：生成、设计器、测试或编辑器不工作时怎么办。

## 参考 {#reference}

- [项目类型和语言](templates.md)：“新建项目”窗口，以及哪种模板适合哪种工作。
- [键盘快捷键](shortcuts.md)：菜单快捷键汇总。
- [“选项”窗口](options.md)：**工具 > 选项**的每一页有什么用，并链接到相应的说明页。
- [起始页和“帮助”菜单](start-page.md)：重新打开最近的解决方案、网页链接和“关于”窗口。

## 原理说明 {#explanation}

- [.NET 运行时和 .NET SDK](dotnet-sdks.md)：哪个 .NET 运行 IDE，哪个生成你的项目。
- [为什么 OpenDevelop 会询问是否信任某个文件夹](workspace-trust.md)：受限模式会阻止什么，以及原因。
- [代码如何着色](coloring.md)：语法定义、语言服务以及各自的设置。

## 编写页面 {#write-a-page}

如果缺少某个页面或页面有误，请参阅 [CONTRIBUTING.md（英文）](../../CONTRIBUTING.md)。

## 获取帮助 {#getting-help}

欢迎通过 [GitHub issues](https://github.com/lextudio/OpenDevelop/issues)（英文）提问题、提建议和报告错误。请说明你使用的版本（见**帮助 > 关于**）和操作系统。

## 约定 {#conventions}

**生成 > 生成解决方案**的意思是：打开**生成**菜单，选择**生成解决方案**。**工具 > 选项**打开选项窗口；后面的名称是该窗口中的类别和页面。

快捷键按 Windows 和 Linux 书写。在 macOS 上可以用 Command 代替 Ctrl，所以 Ctrl+S 也就是 Command+S。有些快捷键由 macOS 自己占用，因此少数命令在那里使用另一个键：**运行（不调试）**是 Alt+F5。任何快捷键都可以在**工具 > 选项 > 常规 > 键盘**中修改。

从 6.0.1 起，按键与 Visual Studio 相同，除非你另选一种[键盘方案](shortcuts.md)。
