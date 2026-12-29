---
description: 不用安装，直接在 Chrome 或 Edge 里使用免费的 OpenDevelop IDE。介绍哪些功能可用、哪些不可用，文件保存在哪里，以及怎样避免丢失文件。
---

# 网页版 OpenDevelop

网页版就是在网页里运行的 IDE：[ide.opendevelop.net](https://ide.opendevelop.net/)。什么都不用安装，连 .NET 也不用。编辑器、编译器和你的程序都在你电脑上的浏览器里运行。有了想法，随时可以[新建项目](#make-a-project)来试验。你还可以用网址直接[打开 GitHub 仓库](#open-a-repository)。

::: warning 这是预览版
它是开发版，可能比最新发布的版本更新，不如桌面版稳定。请把重要的项目放在[电脑的文件夹](#where-your-files-are)里，或推送到 GitHub。日常工作请[安装 OpenDevelop](installation.md)。
:::

## 什么时候用桌面版 {#desktop-version}

网页版适合随时新建项目试验想法、查看仓库和编写小程序。如果你想做下面这些事，请[安装桌面版](installation.md)：

- 运行 ASP.NET Core 程序，或运行单元测试
- 用热重载在程序运行时修改代码
- 发布程序
- 在**聊天**面板里使用编程代理，或安装插件
- 使用 GitHub 以外的 Git 服务器

[这张表](../features/mobile-and-web.md#at-a-glance)比较了所有版本，[下面的列表](#what-does-not-work)有详细说明。

## 完全开源，没有隐藏的后台 {#open-source}

- **任何人都可以获取代码。** OpenDevelop 以 MIT 许可证开源，网页版也一样：这里是[它的源代码](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)，这里是[做好的网站](https://github.com/lextudio/opendevelop-web)。你可以阅读、生成和修改它，也可以[放到自己的服务器上](web-server.md)。网站仓库的提交历史写明了每次更新是用 OpenDevelop 的哪个提交生成的。
- **在一个网页里完成开发。** 创建或克隆项目，编辑、设计、生成、运行和调试程序，再推送你的修改，都在这里进行。每种项目能做什么，见[下面的表格](#project-types)。
- **一切都在浏览器的沙盒里运行。** IDE、编译器和你的程序都是 WebAssembly，运行在 Chrome 或 Edge 里。不需要在我们这里注册账号。
- **服务器只做两件事。** 一是发送网站的文件；二是在你通过 Git 使用 GitHub 时转发 Git 的请求，因为 GitHub 不响应其他网站的网页。这时，你克隆或推送的内容会经过它，但它没有保存这些内容的代码。Cloudflare 可能记录什么，见[隐私页面](../privacy.md#opendevelop-in-the-browser)。[它的程序](https://github.com/lextudio/opendevelop-web/blob/master/server.js)你也可以阅读。

这些你都可以自己检查：打开浏览器的开发者工具，查看**网络**选项卡。除了网站本身，IDE 只在搜索或还原包时联系 nuget.org 和你添加的包源。Git 的请求发给网站本身，地址以 `/github/` 开头。你运行的程序可以自己联系其他服务器。参见[隐私页面](../privacy.md#opendevelop-in-the-browser)。

## 需要准备什么 {#what-you-need}

- 电脑上较新的 Chrome 或 Edge，并启用图形加速。Firefox、Safari 和手机都不能用。
- 屏幕至少 1440 × 900；使用设计器时，1920 × 1080 更合适。这是系统缩放后的尺寸，例如 2880 × 1800 的屏幕缩放到 200% 时，相当于 1440 × 900。如果屏幕较短的一边小于 500，网页不会启动。
- 第一次访问需要较好的网络：窗口出现之前大约要下载 90 MB；第一次打开项目时，还要为 .NET SDK、生成过程和 C# 服务再下载大约 130 MB。这两个数字是根据网站的文件计算的。浏览器会保存这些文件，以后启动会更快。

屏幕较小时，可以给设计器腾出空间：把**输出**和 **Git 更改**等面板设为[自动隐藏](windows.md)，或关闭它们。

如果浏览器或屏幕不能运行 OpenDevelop，网页会在开始大量下载之前说明缺少什么，并给出桌面版的链接。

## 新建项目，试验想法 {#make-a-project}

想试点什么，就新建一个项目：不用登录，不用安装，也不用选择电脑上的文件夹。按你的想法选择模板：

| 想试验 | 模板 |
|---|---|
| 一段代码、一个算法或一个 NuGet 包 | **Console App** |
| 用 XAML 编写的窗口 | **OpenAvalon WPF Application** |
| 带控件的窗体 | **OpenAvalon Windows Forms App** |
| 供多个程序共用的代码 | **Class Library** |

每种模板都有 C#、Visual Basic 和 F# 版本。各自能做什么，见[这张表](#project-types)。

下面以控制台程序为例，步骤与[桌面版](first-project.md)不同。

1. 选择**文件 > 新建 > 解决方案**，选中 **Console App**，然后选择 **Next**。如果列表很短，说明它只显示你用过的模板，请选择 **All project types**。
2. 输入名称 `HelloWorld`。位置可以保留 `/home/OpenDevelop Projects`，它在浏览器里；也可以填 `/folders` 下面你电脑上的文件夹，参见[下文](#open-a-folder-of-your-computer)。
3. 保持**创建解决方案的目录**选中，然后选择**创建**。直接放在 `/home` 或 `/folders` 里的项目不能生成。
4. 第一次创建项目时，网页会下载 .NET SDK，并显示 **Loading the .NET SDK…**。请等到项目出现在**项目**面板里，随后会打开它的主要源文件。
5. 按 Ctrl+F5。程序生成后会在**终端**面板里运行，因为这里没有控制台窗口。
6. 按 F5 调试。这个调试器是专为浏览器制作的，功能[比桌面版少](#what-does-not-work)。

Chrome 和 Edge 会保留一些快捷键，例如 Ctrl+N、Ctrl+T 和 Ctrl+W。这些命令请用菜单执行。

WPF 和 Windows 窗体项目的创建步骤相同。它们的窗口或窗体会在设计器里打开（F# 窗体除外），[程序在单独的标签页里运行](#run-a-wpf-program)。

想试用某个包，请选择**项目 > 管理包...**。想保留项目，请[复制到自己的磁盘或推送到 GitHub](#where-your-files-are)。

### 如果你正在学 C# {#learn-csharp}

不用先配置电脑，就能写出并运行第一个程序。你不需要 Visual Studio、Visual Studio Code、.NET SDK，也不需要账号：打开网页，新建一个 **Console App**，再按 Ctrl+F5。代码补全、错误提示和带断点的调试器一开始就有。如果电脑不允许你安装程序，只要有 Chrome 或 Edge，也可以这样学。

Visual Studio Code 也有网页版，但它主要用来阅读和编辑代码。它的[文档](https://code.visualstudio.com/docs/setup/vscode-web)说明，网页版没有终端和调试器；要运行代码，建议改用桌面版、GitHub Codespaces，或通过隧道连接另一台电脑。OpenDevelop 直接在网页里生成、运行和调试你的程序，背后没有另一台电脑。

开始之前请注意：第一次访问的[下载量很大](#what-you-need)；你的程序只保存在这个浏览器里，直到你把它们[保存到别处](#where-your-files-are)。

## 试试示例 {#try-a-sample}

1. 选择**文件 > 打开 > 项目/解决方案**。窗口一开始就在 `samples` 文件夹里。
2. 打开 `Menu`，选择 `Menu.csproj`。OpenDevelop 会问你是否信任这个文件夹，请选择**信任此文件夹**。
3. 按 Ctrl+F5。程序生成后会在**终端**面板里运行，并询问你的名字。
4. 要调试它，请在 `Program.cs` 中设置断点，然后按 F5。参见[调试](debugging.md)。

其他示例是 `FSharp`、`VisualBasic` 和 `Mouse`。

## 打开 GitHub 仓库 {#open-a-repository}

### 从 IDE 打开 {#from-the-ide}

1. 选择**文件 > 打开 GitHub 仓库**，或使用起始页上的按钮。
2. [登录](#github-sign-in)。之后窗口会列出你的仓库。
3. 选中一个仓库，或在**仓库**里输入 `所有者/名称` 或 github.com 上的地址。你可以选择其他分支。
4. 选择**克隆**。OpenDevelop 会克隆仓库和它的子模块，然后打开它。

### 用地址打开 {#by-an-address}

在 `https://ide.opendevelop.net/open/` 后面写上仓库的所有者和名称：

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. 在 Chrome 或 Edge 里打开这个地址。IDE 加载时，网页会请你登录 GitHub。选择**登录**，然后在打开的窗口里允许 **OpenDevelop Web** 这个应用。参见[登录 GitHub](#github-sign-in)。
2. 仓库会连同子模块一起克隆，网页显示进度。选择**取消**可以停止。
3. OpenDevelop 会问你是否信任这个文件夹，然后打开解决方案。如果没有解决方案，就打开项目或 README。

克隆的仓库在浏览器里的 `/home/repos/<owner>/<repository>`。再次打开同一个地址时，OpenDevelop 会直接打开它，你的修改都在，不会重新下载。要获取新的提交，请用 `git pull`。

### 链接到你自己的仓库 {#link-to-your-repository}

把这样的地址写进 README，别人不用安装任何东西就能打开你的项目。复制下面这一行，填上仓库的所有者和名称：

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- 访问者需要使用电脑上的 Chrome 或 Edge，并登录 GitHub，公开仓库也一样。请在链接旁边说明这一点。
- 请先自己打开这个链接，并在那里生成项目。[不是所有项目都能用](#project-types)。

## 使用 Git {#git}

[Git 更改和 Git Workbench](git.md) 的用法与桌面版相同：暂存、提交、比较文件和查看历史都可以在那里完成。你也可以在**终端**面板里输入 `git` 命令。网页里运行的就是 [Git 本身](https://github.com/lextudio/web-git)，版本为 2.98。第一次提交之前，请告诉 Git 你是谁，填写希望在提交里显示的姓名和邮箱：

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

然后在仓库的文件夹里：

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

分支、`merge`、`rebase`、`stash`、`tag`、`submodule` 和带 `--depth` 的克隆也能用。需要启动其他程序的功能不能用：钩子、SSH、Git LFS、分页器和编辑器。因此，提交说明请用 `-m` 填写。

如果你和别人都有新的提交，`git pull` 会要求你指定合并方式。请用 `git pull --rebase` 或 `git pull --no-rebase`。

要在新项目里使用 Git，请在项目的文件夹里输入 `git init`。新项目没有 `.gitignore`，请在第一次 `git add .` 之前创建一个，写入 `bin/`、`obj/` 和 `.od/` 三行。

- 只支持 github.com 上的仓库，通过 HTTPS 访问。GitHub 的 SSH 地址会当作 HTTPS 地址使用。
- [电脑上的文件夹](#open-a-folder-of-your-computer)里不能使用 Git，因为其中的 `.git` 不会进入网页。在那里请使用电脑上的 Git。
- 整个仓库必须能放进浏览器的内存，一次推送最多约 100 MB。
- 能打开的仓库不一定能生成。有一个 Uno Platform 项目，还原包时内存不足。

### 登录 GitHub {#github-sign-in}

所有要连接 GitHub 的操作都需要登录：克隆（包括公开的仓库）、`git pull` 和 `git push`。需要时网页会提示你，登录在 GitHub 自己的网页上进行。你也可以自己登录：选择菜单行最右边的**登录**。一个表格会说明登录前后各能做什么。登录后，那里会显示你的头像和名字，菜单里可以管理访问权限和退出登录。

**OpenDevelop Web** 是一个 GitHub App，网站不保存账号和密码。登录信息只在网页的内存里，关闭或重新加载网页后就没有了，最长保留八小时。

| 要做什么 | 需要什么 |
|---|---|
| 克隆公开的仓库 | 登录 |
| 克隆私有的仓库 | 登录，并为这个仓库安装该应用 |
| 推送 | 登录，为这个仓库安装该应用，并且你有写入权限 |

如果没有为仓库安装该应用，请在你名字下面的菜单里选择**管理仓库访问权限**。`git` 的错误信息里也会给出地址。你可以在 GitHub 上选择允许它使用哪些仓库。要修改别人的仓库，请先在 GitHub 上复刻（fork）它，再打开你的复刻。

新建项目、使用电脑上的文件夹、提交，以及编辑、生成、运行和调试，都不需要登录。

开发者用一个模拟 GitHub 的程序测试了**登录**和**打开 GitHub 仓库**，还没有用真正的 GitHub 测试过。

## 能使用哪些项目 {#project-types}

**文件 > 新建 > 解决方案**里提供下表中除最后两种以外的所有项目。新建的控制台程序和类库面向 .NET 11；新建的 WPF 程序面向 .NET 10，除非你选择了别的 **Framework**。两种都能运行。

| 项目 | 编辑 | 生成 | 设计 | 运行 | 调试 |
|---|---|---|---|---|---|
| **Console App**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 可以，在**终端**面板里 | 可以 |
| **Class Library**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 由使用它的程序运行 | 通过使用它的控制台程序调试 |
| **OpenAvalon WPF Application**（C# 或 Visual Basic） | 可以 | 可以 | 可以 | 可以，在[单独的标签页](#run-a-wpf-program)里 | [可以](#debug-a-wpf-program) |
| **OpenAvalon WPF Application**（F#） | 可以 | 可以 | 没有试过 | 可以，在[单独的标签页](#run-a-wpf-program)里 | [可以](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App**（C# 或 Visual Basic） | 可以 | 可以 | [可以](#design-a-form) | 可以，在[单独的标签页](#run-a-wpf-program)里 | [可以](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App**（F#） | 可以 | 可以 | 不可以，请用代码编写窗体 | 可以，在[单独的标签页](#run-a-wpf-program)里 | [可以](#debug-a-wpf-program) |
| 测试项目（xUnit、NUnit、MSTest） | 可以 | 可以 | | 不可以 | 不可以 |
| ASP.NET Core 和 Node.js | 以文本形式 | 不可以 | | 不可以 | 不可以 |

后两种项目可以打开已有的，但要运行它们，请用[桌面版](installation.md)。

## 设计 Windows 窗体 {#design-a-form}

新建的 Windows 窗体项目会在[设计器](designers.md#windows-forms-programs)里打开窗体，下方是源代码。从**工具箱**面板把控件拖到窗体上，在**属性**面板里修改，双击按钮可以编写它的点击事件处理程序。

- **请先生成一次新项目。**在此之前，窗体下方可能有一行提示，说找不到类型 `System.ComponentModel.Container`。生成后它就会消失。
- 你自己项目里的控件，也要生成之后才会显示在窗体上。

## 运行 WPF 或 Windows 窗体程序 {#run-a-wpf-program}

按 Ctrl+F5，或选择**调试 > 运行（不调试）**。程序会在浏览器的新标签页里打开。

- 如果没有打开标签页，说明浏览器拦截了它。这时 IDE 的网页里会出现一个 **Show** 加程序名称的链接，点击它即可。
- 程序的所有窗口都在这一个标签页里。关闭最后一个窗口或关闭标签页，程序就会结束。
- 程序这样结束时，它修改过的文件会回到 IDE。如果从 IDE 里停止程序，这些修改会丢失。
- 后台的标签页会暂停，所以查看 IDE 时，没有在调试的程序会停在原处。
- 窗口由网页自带的 OpenAvalon 绘制，而不是项目中指定的版本。
- 对 Windows 窗体程序来说，标签页就是屏幕：每个窗体在里面都有自己的标题栏，可以移动、调整大小、最大化和最小化，但不能移到标签页外面。拖放只能在程序内部使用，不能与其他窗口互相拖放。

### 调试 WPF 或 Windows 窗体程序 {#debug-a-wpf-program}

按 F5。程序会在单独的浏览器窗口里打开，方便你把它放在 IDE 旁边。断点、局部变量和单步执行的用法与控制台程序相同。程序停下时，它的窗口不接受输入。按 Shift+F5 会结束程序并关闭它的窗口。

**调试 > 中断**只有在程序的窗口里发生了什么时才会让这类程序停下，例如你点击了一个按钮。

在 F# 的 WPF 项目里，XAML 的错误只出现在生成的输出里，**错误列表**面板只会说生成失败。

## 打开电脑上的文件夹 {#open-a-folder-of-your-computer}

1. 选择**文件 > 打开 > 项目/解决方案**，然后选择 **Open a folder of this computer...**。也可以把文件夹拖到网页上。
2. 浏览器会询问是否允许网页查看和修改这些文件，请选择允许。
3. 文件夹会出现在 `/folders` 里，名称不变。从那里打开你的项目。

你保存的内容会写入磁盘，其他程序在那里做的修改也会进入网页。如果两边都改了同一个文件，OpenDevelop 会询问保留哪一个。如果你删除了十个以上的文件，它会先询问，再从磁盘上删除。

- `bin`、`obj`、`.git` 和 `node_modules` 不同步，所以在这样的文件夹里[不能使用 Git](#git)。
- 一个文件夹最多可以有 20,000 个文件，总大小不超过 1 GB。超过 100 MB 的文件会被略过。
- 下次访问时，浏览器可能会再次请求许可。

## 文件保存在哪里 {#where-your-files-are}

| 文件 | 位置 | 什么时候会丢失 |
|---|---|---|
| 你打开的电脑文件夹 | 在你的磁盘上 | 与其他程序的文件一样 |
| 其他所有内容：新建的项目、克隆的仓库、包、设置 | 在这台电脑的这个浏览器里，只属于这个地址 | 删除浏览器中 `ide.opendevelop.net` 的数据，或关闭无痕窗口时 |

**清除网站数据会删除你的项目和克隆的仓库，包括所有还没有推送的提交。** 我们的服务器上不保存任何内容，所以丢失的文件谁也找不回来，在其他浏览器或电脑上也看不到它们。请及时用 `git push` 推送提交，或把项目复制到磁盘。要把项目从浏览器移到磁盘，请先打开电脑上的一个文件夹，再在**终端**面板里复制项目，例如 `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`。

请只用一个标签页。在第二个标签页里，网页会提示 OpenDevelop 已在另一个标签页中打开，那里的修改不会保存。

## 可以使用的功能 {#what-works}

- 编辑 C# 和 Visual Basic，有补全和错误提示。F# 只有语法着色。
- 生成、运行和调试 C#、Visual Basic 和 F# 控制台程序，可以使用条件断点、单步执行、调用堆栈、变量和异常。
- 设计 WPF 窗口，适用于使用 [OpenAvalon](../ui-framework/use-openavalon.md) 的项目；用 C#、Visual Basic 和 F# 编写的程序都可以[运行和调试](#run-a-wpf-program)。没有用 F# 项目试过设计器。
- [设计 Windows 窗体](#design-a-form)，支持 C# 和 Visual Basic；用 C#、Visual Basic 和 F# 编写的程序都可以[运行和调试](#run-a-wpf-program)。项目需要使用 OpenAvalon。
- [克隆 GitHub 仓库](#open-a-repository)，并在 IDE 和**终端**面板里[使用 Git](#git)。
- 从 nuget.org 还原 NuGet 包。其他包源只有允许网页读取（CORS）时才能用。
- 用[反编译器](assemblies.md)查看程序集。要取得代码，请右键单击程序集的**源代码**文件夹，选择**下载源代码 (.zip)**。文件里有全部 C# 文件，但没有项目文件和资源，所以不能直接生成。
- 使用**终端**面板里的一小组命令，包括 `dotnet build` 和 `dotnet run`。输入 `help` 可以查看其他命令。

## 与桌面版相比缺少什么 {#what-does-not-work}

- **你的程序：** 不能运行 ASP.NET Core 程序；程序不能启动其他程序，也不能打开网络套接字。没有 `dotnet publish`，发布程序请用桌面版。不能运行没有项目的 C# 文件。
- **调试器：** 没有热重载，不能附加到程序，没有内存转储，不能设置下一条语句，监视表达式中不能使用 lambda，也不能进入没有符号的代码，例如 .NET 本身。
- **测试：** “单元测试”面板不能运行测试。
- **Git：** 服务器只支持 [GitHub](#git)，没有钩子、SSH 和 Git LFS。
- **工具：** 没有聊天、C# 和 F# Interactive、Android 和 iOS 工具，以及其他语言的语言服务器。不能安装插件。
- **SDK：** 网页自带一个 .NET 11 SDK，不能选择其他 SDK。

## 判断操作系统的项目文件 {#msbuild}

项目文件里可以有针对操作系统的条件，也可以有启动其他程序的步骤。在网页版里，MSBuild 看到的是：

| 表达式 | 值 |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`，换成 `'Linux'` 或 `'OSX'` 也一样 | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

目录分隔符是 `/`。在这里请不要依赖 `$(NETCoreSdkRuntimeIdentifier)`：它的值与浏览器无关，而且可能会变。

因此，`'$(OS)' != 'Windows_NT'` 这样的条件会成立，但网页里没有 shell，也没有系统命令。`Exec` 任务，或者其他要启动 Git、npm 等程序的任务，会失败并报错 MSB6003，提示无法运行 `sh`。如果设置了 `ContinueOnError="true"`，它只是一条警告，生成会继续。

如果只想在网页版里跳过这样的步骤，可以判断是否在浏览器里：

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

在桌面版里，这个步骤照常运行。上面的值、这个条件和这个错误，我于 2026 年 12 月 26 日在公开的网站上用 .NET SDK 11.0.101 核实过；这个条件我也在 macOS 上试过，步骤会运行。

## 只运行你信任的代码 {#only-run-code-that-you-trust}

程序只能得到当前打开的解决方案的文件。但它和 IDE 使用同一个地址，其中如果有直接使用浏览器功能的代码，就能读取和修改浏览器为这个地址保存的所有内容，包括你在那里的其他项目和设置。所以运行别人的项目之前，请先看看它的代码，和在桌面版里一样。参见[为什么 OpenDevelop 会询问是否信任文件夹](workspace-trust.md)。

## 如果它停止运行 {#if-it-stops}

- 如果 OpenDevelop 因错误而停止，网页会自动重新启动。如果三分钟内发生两次，它会提供 **Start again** 和 **Start with nothing open** 两个按钮。
- 已保存的文件会保留。没有保存的文字也会恢复，关闭标签页后再打开也一样。无法恢复的文字会放在 `/home/unsaved-` 开头、后面带时间的文件夹里。
- 网站有新版本时，网页会告诉你。选择 **Load it now** 会保留你的文件。

## 使用自己的服务器 {#use-your-own-server}

你可以[把网页版放到自己的服务器上](web-server.md)，例如由自己决定何时更换版本。

## 许可证和隐私 {#licenses-and-privacy}

请看网页所含全部内容的[许可证（英文）](https://ide.opendevelop.net/licenses/)。Git 有自己的许可证 GPL 2，[它的源代码](https://github.com/lextudio/web-git)也是公开的。另见[隐私页面](../privacy.md#opendevelop-in-the-browser)。

## 试过什么 {#what-was-tried}

2026 年 12 月 23 日，我在 macOS 上用 Chrome 试过一个开发版：示例，三种语言的生成、运行和断点，电脑上的文件夹，反编译器，更新包，重新加载后已保存的文件，以及第二个标签页。2026 年 12 月 26 日，我在 macOS 上用另一个程序里内嵌的浏览器（基于 Chromium）试过公开的网站：C# 示例的断点和单步，新建控制台项目，**终端**面板里的命令，以及新建 C# 的 WPF 项目。我在 XAML 里修改了它的窗口，在设计器里看到了变化，运行了程序，并在按钮的点击事件处理程序里设置断点调试。重新加载后，文件都还在。这个浏览器不能打开电脑上的文件夹，也没有自动打开程序的标签页，所以这两项我没有在公开的网站上试过。

开发者也用 Ardia（另一个基于 Chromium 的浏览器）在公开的网站上运行并调试过 C# 的 WPF 程序。F# 的 WPF 程序，他们是在网站发布之前，用做好的网站运行和调试的。他们没有调试过 Visual Basic 的 WPF 程序。本页的其他内容来自网页版的源代码及其开发者，他们的自动测试也包括 WPF 设计器和运行 WPF 程序。没有试过 Edge、Windows 和 Linux。2026 年 12 月 27 日，我用同一个浏览器在公开的网站上试了新版本：用网址打开公开的仓库，`git status`、`git log`、`git pull`（当时还不需要登录），`dotnet build` 和 `dotnet run`，以及新建一个 C# 的 Windows 窗体项目，它可以生成并显示窗体。当天晚些时候，登录 GitHub 的功能开通了，我看到网页要求登录，但没有登录。

当天晚上，我在公开的网站上试了带有 Windows 窗体设计器和 Git 本身的版本：新建 C# 和 Visual Basic 的 Windows 窗体项目各一个，从**工具箱**面板拖入按钮，并在 Visual Basic 项目里生成按钮的点击事件处理程序。在浏览器里新建的仓库中，我在**终端**面板里试了提交、标签、`git stash` 和 `git rebase`，在 **Git 更改**里试了提交，还打开了 **Git Workbench**。`git push`、子模块、窗体里的图片、窗体里的项目自有控件、调试 Windows 窗体程序、下载反编译代码和完整的登录过程，我还没有试过，这些内容根据源代码和开发者的测试写成。登录和推送，开发者只用模拟的 GitHub 试过。

屏幕尺寸来自开发者 2026 年 12 月 28 日的测试：在 Ardia 里打开公开的网站，新建 WPF 项目，并打开所有面板。Windows 窗体设计器，以及单独打开 C# 文件的情况，没有在不同尺寸下测试。
