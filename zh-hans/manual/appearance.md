# 字体、颜色和主题

## IDE 主题 {#theme-of-the-ide}

在**工具 > 选项 > 常规 > IDE 主题**中选择窗口和菜单的主题：Visual Studio 浅色、深色或蓝色。

从 6.0.0 RC11 起，在 Windows 上，窗口和对话框的标题栏会跟随主题；在 Windows 10 上只区分浅色和深色。在 Linux 上，如果桌面环境允许程序自己决定，标题栏也会跟随主题。这一点我没有试过。

从 6.0.0 RC12 起，macOS 上对话框的标题栏也按主题显示为浅色或深色。以前它跟随系统。

在 macOS 上，**工具 > 选项 > 常规 > 在 macOS 上**决定菜单是否放在 macOS 菜单栏中，以及窗口是否半透明。

## 提问和警告 {#message-boxes}

从 6.0.0 RC12 起，提问和警告的对话框会跟随主题。按 Y 或 N 可以回答“是”或“否”，按 Ctrl+C 可以复制文字，例如用于报告问题。按 Esc 表示取消，但只有**是**和**否**的提问会保持打开。这一点我还没有试过。

## 编辑器字体 {#editor-font}

在**工具 > 选项 > 文本编辑器 > 常规**中选择字体和字号。同一页还可以启用连字。编辑器字体不会改变菜单和面板。

默认字体是 OpenMono，它随 OpenDevelop 一起提供，无需安装。终端有自己的字体，在**工具 > 选项 > 常规 > 终端**中设置。

在 6.0.0 RC7 及更早版本中，如果计算机上的字体很多，打开带有字体列表的页面可能占用数 GB 内存。从 RC8 起，占用会少得多。

要使用其他字体，请先在操作系统中安装：

- Windows：在字体文件的右键菜单中选择**安装**。
- macOS：用“字体册”打开该文件。
- Linux：把文件复制到 `~/.local/share/fonts`，然后运行 `fc-cache`。

如果字体没有出现在列表中，请重新启动 OpenDevelop。请选择等宽字体，否则代码的列无法对齐。字体中没有的字符（例如中文或表情符号）会用另一种字体显示。

请注意：

- 在 Windows 上，OpenDevelop 使用 ClearType。
- 在 macOS 上，OpenDevelop 对编辑器、菜单和面板中的小号文字使用 Core Text。
- 在 Linux 上，OpenDevelop 使用 FreeType。如果系统缺少 FreeType 库，OpenDevelop 使用内置渲染器。

## 代码颜色 {#colors-of-the-code}

**工具 > 选项 > 文本编辑器 > 语法主题**为所有带颜色的文件（包括 C#）选择代码颜色。浅色 IDE 主题和深色 IDE 主题各选一个。编辑器随 IDE 在两者之间切换，新的选择立即生效。

| 用于 | 主题 |
|---|---|
| 浅色 IDE 主题 | AtomOneLight、HighContrastLight、Light、LightPlus（默认）、QuietLight、SolarizedLight、VisualStudioLight |
| 深色 IDE 主题 | Abbys、AtomOneDark、Dark、DarkPlus（默认）、DimmedMonokai、Dracula、HighContrastDark、KimbieDark、Monokai、OneDark、Red、SolarizedDark、TomorrowNightBlue、VisualStudioDark |

主题还会为语言服务识别的名称着色，例如类、方法、参数和字段。

### 自定义语法主题 {#your-own-syntax-themes}

自定义语法主题是 6.0.0 RC3 的新功能，位于**工具 > 选项 > 文本编辑器 > 自定义语法主题**页面。每个主题都有名称，并一直保留到你删除它。它以“*名称* (custom)”的形式出现在**语法主题**下的浅色或深色一侧。

要修改你喜欢的主题中的某些颜色：

1. 在**语法主题**下选择该主题。
2. 在**自定义语法主题**页中选择**复制当前主题...**，给副本命名。
3. 选择**编辑颜色...**。每一项（例如注释、关键字或类名）都有颜色（`#RRGGBB`）、**粗体**复选框和**重置**。颜色留空则沿用主题的颜色。
4. 在**语法主题**下选择这个副本。

要从其他编辑器引入主题，在**自定义语法主题**页中选择**导入...**，给主题命名。每次导入都会创建一个新主题。可导入的文件：

| 文件 | 说明 |
|---|---|
| Visual Studio `.vssettings` | 代码颜色。“纯文本”的背景决定是浅色还是深色。设为自动的颜色取自 Visual Studio 浅色或深色主题。 |
| Visual Studio `.vstheme` | 仅文本编辑器颜色。该格式没有粗体，所以没有任何内容加粗。 |
| VS Code 颜色主题 `.json` | 由其 `type` 决定浅色或深色。主题未指定颜色的代码种类使用 Light+ 或 Dark+ 的颜色，而不是纯文本颜色。 |

不读取 VS Code 扩展（`.vsix`）。请解包后导入其 `themes` 文件夹中的 `.json` 文件。也不读取 `.tmTheme` 文件。

同一页上有**重命名**和**删除**；删除前会询问。如果删除正在使用的主题，编辑器会回到 LightPlus 或 DarkPlus。

以上步骤是在 macOS 上的 6.0.0 RC3 中通过 IDE 的自动化接口检查的，不是手工操作。**编辑颜色**窗口本身没有打开过。

**工具 > 选项 > 文本编辑器 > 高亮设置**更改代码周围的颜色：背景和普通文字、选区、行号、标记和列标尺。它的导入按钮从 Visual Studio `.vssettings` 文件读取这些颜色，并忽略代码颜色。该导入功能没有试过。

这些设置只改变颜色。补全、错误提示和导航不依赖它们。

## 如果文件没有颜色 {#if-a-file-has-no-colors}

文件的语言按扩展名识别，请先检查扩展名。受限模式下的解决方案只有基本着色；参见[你的第一个项目](first-project.md#open-a-project-you-already-have)。
