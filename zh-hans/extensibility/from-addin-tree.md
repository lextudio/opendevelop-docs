# 从 AddIn 树 API 迁移

在 5.9.8 版本及之前，OpenDevelop 插件使用从 SharpDevelop 继承来的 API：一个手写的 `.addin` 文件，把 `AbstractMenuCommand` 之类的类放进 AddIn 树。OpenDevelop 6.0.0 用 `OpenDevelop.Extensibility` 取代它，并将其弃用。

弃用意味着这些类在 6.0.0 中仍然存在，但在你使用它们的地方编译器会报告警告 `OD0001`。不要用它们开始开发新插件，并计划迁移现有插件。

另一些旧类型已被移除。下一个候选版本 6.0.0 RC8 从 `ICSharpCode.SharpDevelop` 程序集中移除了 49 个公共类型，OpenDevelop 和它自己的插件都没有使用它们，例如一套未使用的 NuGet 引擎和旧类模型的一部分。使用了其中某个类型的插件，将无法针对 RC8 编译。它们没有直接的替代品，请在下面的表格中按要完成的任务查找。

## 对应关系 {#what-replaces-what}

| AddIn 树 API | OpenDevelop.Extensibility |
|---|---|
| 手写的 `.addin` 文件 | `[Contribution]` 类；由生成过程创建该文件 |
| `AbstractCommand`、`AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`、`ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` 和 `<Condition>` | 配合 `ClientContextKey` 的 [`ActivationConstraint`](concepts.md#5-constraints-are-data) |
| `IDoozer` | 没有直接对应物。`HostContribution` 覆盖了 IDE 的部分扩展点，仅限进程内。 |
| 随 IDE 启动的命令 | `CommandConfiguration` 中的 `RunAtStartup` |
| 面板（pad） | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`、`IViewContent` | [`DocumentEditor`（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| 选项面板 | [设置](settings.md)，或用 `OptionsPage` 实现你自己的页面 |

静态服务类也已弃用。`Extensibility` 在两种托管模型下都可用。运行在 IDE 进程里、手头又没有 `Extensibility` 的代码，可以使用 `SD` 的服务对象，它们没有被弃用。

| 静态类 | 在扩展部件中 | 进程内、没有 `Extensibility` 时 |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | 一个 `Setting`，通过 `Extensibility.Settings()` 读取 | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`、`Build` 和其他生成命令 | `Workspaces().BuildAsync`、`RebuildAsync` 或 `CleanAsync` | `SD.BuildService` |
| `Execute`、`ExecuteWithoutDebugger` | `Workspaces().DebugAsync` 或 `RunAsync` | `SD.Debugger` |

## 分两步迁移 {#move-in-two-steps}

不必一次全部重写。

1. **先改贡献部分。** 替换 `.addin` 文件和命令类，并在 `ExtensionConfiguration` 中设置 `RequiresInProcessHosting = true`。这样扩展仍在 IDE 进程里运行，现有代码可以继续使用 IDE 的服务。
2. **然后离开 IDE 进程。** 把对 IDE 服务的调用换成 `Extensibility`，并删除 `RequiresInProcessHosting`。如果你需要某些只能在进程内工作的功能，就跳过这一步。

## 需要留意的地方 {#what-to-watch-for}

- **线程：** `ExecuteCommandAsync` 在后台线程上运行。旧命令在 UI 线程上运行。需要操作 IDE 自身对象的进程内命令可以从 `MainThreadCommand` 派生。
- **用户快捷键：** 用户改过的快捷键是按命令的完整类名记录的。保留类名即可保留快捷键。
- **菜单项 id：** 如果其他插件把它们的项放在你的项旁边，请用 `ItemId` 保留旧 id。
- **标识：** 把旧清单的标识保留为 `ExtensionMetadata` 的第一个参数，这样用户得到的是更新，而不是又一个插件。
- **旧版本 IDE：** 移植后的插件无法在 5.9.8 或更早版本上运行。请为这些用户保留最后一个旧版发布。
