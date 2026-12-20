# 命令

命令是用户可以从菜单、工具栏或键盘运行的操作。从 `Command` 派生，给类标记 `[Contribution]`，并在 `CommandConfiguration` 里描述它。

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

完整代码见 [InsertGuid](../../extensibility/samples/InsertGuid) 示例。

## 命令出现在哪里 {#where-a-command-appears}

`CommandPlacement.KnownPlacements` 列出了 IDE 的菜单、上下文菜单和工具栏。一个命令可以放在多个位置。

| 要做什么 | 使用 |
|---|---|
| 在菜单里给你的命令排序 | `Order`，以及在上方加分隔线的 `SeparatorBefore` |
| 把命令放在 IDE 某个菜单项旁边 | `InsertBefore` 或 `InsertAfter`，并给出该项的 id |
| 只在某一个位置使用不同的顺序 | `placement.WithPriority(...)` 或 `placement.WithInsertPosition(...)` |
| 创建子菜单 | `CommandPlacement.Submenu(...)`，或带子项的 `MenuConfiguration` |

## 命令的外观 {#how-it-looks}

- `Icon` 接受 `ImageMoniker.KnownValues` 中的某个值，或 IDE 里某个图像资源的名称。
- `IconSettings` 用来选择只显示图标，还是图标加文字。
- `TooltipText` 是工具提示。

## 快捷键 {#shortcuts}

一个 `CommandShortcut` 是一个带修饰键的按键，或者依次按下的两个按键组成的组合键，例如 `Ctrl+K, Ctrl+C`。按键名称与 WPF 的 `Key` 枚举一致：`G`、`F8`、`D1`、`OemPlus`。快捷键只是默认值，用户可以在**工具 > 选项 > 常规 > 键盘**里修改。

如果按键只应在某些场合运行该命令，请给快捷键设置 `ActivationConstraint`。约束不成立时，其他命令可以使用这个按键。用户自己选定的快捷键总是有效。

## 命令何时可用 {#when-it-is-available}

对于 IDE 自己就能判断的条件，使用 `EnabledWhen` 和 `VisibleWhen`；见[扩展的工作方式](concepts.md#5-constraints-are-data)。如果只有你的代码知道答案，请调用 `SetEnabledState` 或 `SetVisibilityState`。这两个方法都会覆盖约束，直到你传入 `null`。

设置 `DisableDuringExecution`，可以在命令仍在运行时忽略它的再次触发。

## 用户当时在看什么 {#what-the-user-was-looking-at}

`IClientContext` 描述了用户运行命令那一刻的状态：

| 调用 | 结果 |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | 活动文档 |
| `context.GetSelectedPathAsync(...)` | 被点击的项，例如解决方案资源管理器里的某个文件 |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | 活动编辑器的文本、选区和插入点 |

如果没有对应的对象，它们都返回 `null`，所以请检查返回值。

## 其他类型的命令 {#other-kinds-of-commands}

- **复选框：** 从 `ToggleCommand` 派生，并设置 `IsChecked`。
- **每次启动时运行：** 设置 `RunAtStartup`。这会让 IDE 每次都启动你的进程，请谨慎使用。
- **运行时才能确定的列表：** 见 `DynamicCommandAnchor`。

详细说明见[参考（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md)。
