# OpenDecompile {#opendecompile}

OpenDecompile 打开 .NET 程序集，并把它们显示为 C#。它就是 OpenDevelop 的 ILSpy 插件，单独运行，不带 IDE。请先读[独立工具](README.md)了解它的状态：它只在 Apple 芯片的 macOS 上生成并试过，目前没有可下载的内容。图标来自 [Project Roma](https://github.com/lextudio/project-roma)（英文），使用 MIT 许可证。

## 可以做什么 {#what-you-can-do}

- 打开程序集，在**程序集**面板中浏览它。
- 在**搜索**面板中搜索，在**分析**面板中查找某项在哪里被使用。
- 在编辑器中阅读反编译后的代码。
- 使用 ILSpy 的**文件**、**视图**和**窗口**菜单。
- 选择界面语言。它像在 IDE 中一样跟随系统，语言也相同。

它的用法与 ILSpy 相同：程序集以树的形式列在单独的面板中。在 IDE 里，程序集则显示为项目，但功能相同，参见[用 OpenDevelop 代替 ILSpy](../manual/ilspy.md)。

## 没有的功能 {#what-it-does-not-have}

没有项目、没有生成，也没有调试器。文本编辑器只用来显示代码。

## 没有试过的内容 {#not-tried}

- Windows 和 Linux。
- [那一页](../manual/ilspy.md#not-tried)列为没有试过的所有内容。
