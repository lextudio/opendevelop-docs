# 扩展性

`OpenDevelop.Extensibility` 的文档和示例。它是为 [OpenDevelop](https://github.com/lextudio/OpenDevelop) 编写插件所用的 API。

这套 API 从头到尾都是异步的，而且扩展默认运行在自己的进程里，所以它无法让 IDE 崩溃或卡死。它的设计沿用了微软 VisualStudio.Extensibility 的模型，但它是一套独立的 API：[从 Visual Studio 转过来](from-visual-studio.md)说明了两者的区别。

这套 API 从 OpenDevelop 6.0.0 起提供。该版本同时弃用了从 SharpDevelop 继承来的 AddIn 树 API（`AbstractMenuCommand`、`IConditionEvaluator`、`IDoozer` 等）。如果你有这样的插件，请阅读[从 AddIn 树 API 迁移](from-addin-tree.md)。

## 指南 {#guides}

### 教程 {#tutorial}

- [入门](getting-started.md)：创建、运行并调试你的第一个扩展。

### 操作指南 {#how-to-guides}

- [命令](commands.md)：菜单、工具栏、快捷键和上下文。
- [解决方案及其项目](projects.md)：读取和修改解决方案，生成和运行。
- [编辑器和文档](editor.md)：读取和修改文本。
- [工具窗口和对话框](tool-windows.md)：显示你自己的用户界面。
- [设置](settings.md)：由 OpenDevelop 替你存储和显示的选项。
- [打包和发布](publishing.md)：发布 `.odaddin` 包。
- [从 AddIn 树 API 迁移](from-addin-tree.md)：移植现有的 SharpDevelop 或 OpenDevelop 插件。
- [从 Visual Studio 转过来](from-visual-studio.md)：名称对照和区别。

### 原理说明 {#explanation}

- [扩展的工作方式](concepts.md)：贡献、进程、快照和约束。

### 参考 {#reference}

[API 参考（英文）](../../extensibility/reference/README.md)列出了每一个公共类型。它还涵盖了一些尚无指南的领域，例如语言服务器、调试器可视化工具、编辑器边距、代码镜头（code lens）、自定义编辑器和项目查询。

## 示例 {#samples}

| 示例 | 演示内容 |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | “工具”菜单里的一个命令、一个提示框和一个设置 |
| [InsertGuid](../../extensibility/samples/InsertGuid) | 编辑活动文档、一个快捷键和一个启用约束 |
| [WordCount](../../extensibility/samples/WordCount) | 一个带数据上下文和按钮的工具窗口 |

用 .NET 11 SDK，针对已安装的 OpenDevelop 生成这些示例：

```bash
dotnet build extensibility/samples/Samples.slnx
```

如果 OpenDevelop 不在默认位置，请先把 `OPENDEVELOP_APP_PATH` 设为它的可执行文件路径。
