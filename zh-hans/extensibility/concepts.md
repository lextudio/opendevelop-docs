# 扩展的工作方式

理解五个概念，就能理解这套 API 的大部分内容。

## 1. 贡献是声明出来的，而不是注册的 {#1-contributions-are-declared-not-registered}

扩展由标记了 `[Contribution]` 的类和静态属性组成：命令、工具窗口、设置等。其中恰好有一个类从 `Extension` 派生，用来描述整个扩展：

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

第一个参数是扩展的标识。所有版本都要保持不变，因为 OpenDevelop 靠它识别更新。

生成过程会读取这些配置并写入 `.addin` 清单。因此 OpenDevelop 不必加载你的代码就能显示你的菜单项。这带来一个后果：配置是在生成时求值的，所以它不能依赖任何只有运行时才知道的东西。

## 2. 扩展运行在自己的进程里 {#2-an-extension-runs-in-its-own-process}

默认情况下，当扩展的某个贡献第一次被使用时，OpenDevelop 会在单独的进程里启动你的扩展。如果扩展崩溃，IDE 会继续运行。

只有当你需要某些只能在 IDE 进程里工作的功能时（例如项目类型或设计器视图），才在 `ExtensionConfiguration` 里设置 `RequiresInProcessHosting = true`。这样做就放弃了上述保护。

两种情况下 API 是一样的。

## 3. 一切都是异步的 {#3-everything-is-asynchronous}

每一次对 IDE 的调用都返回一个 `Task`，并以 `CancellationToken` 作为最后一个参数。你的代码在后台线程上运行，从不在 IDE 的 UI 线程上运行。

- 把收到的 token 继续往下传。
- 不要用 `.Result` 或 `.Wait()` 阻塞。

## 4. 你拿到的是快照，修改则按批次进行 {#4-you-get-snapshots-and-you-change-things-in-batches}

API 从不给你 IDE 里的实时对象。你读到的是*快照*，即某一时刻文档或项目的一份不会变化的副本。要修改内容，你发送一个引用该快照的*批次*：

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

如果在你取得快照之后用户又输入了内容，整个批次会失败，什么都不改。请检查 `response.Succeeded`，取一个新快照，在合理的情况下重试。

## 5. 约束是数据 {#5-constraints-are-data}

`EnabledWhen` 和 `VisibleWhen` 决定命令何时可用。它们是由 IDE 自己求值的描述，而不是你的代码，所以你的扩展不必被加载：

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

用 `&`、`|` 和 `!` 组合约束。`ClientContextKey` 列出了可以测试的值。

## API 的各个领域 {#the-areas-of-the-api}

在贡献内部，通过 `Extensibility` 进入以下领域：

| 领域 | 用途 |
|---|---|
| `Shell()` | 提示框、对话框、文件选择器、进度、剪贴板、工具窗口 |
| `Documents()` | 打开、保存和关闭文件，以及文档事件 |
| `Editor()` | 已打开编辑器的文本、选区和选项，以及编辑操作 |
| `Workspaces()` | [解决方案及其项目](projects.md) |
| `Views()` | “输出”面板的通道 |
| `Languages()` | 诊断和语言服务器 |
| `Settings()` | 读写设置 |
| `Configuration()` | 你的扩展为自己存储的数据 |

## 你自己的服务 {#your-own-services}

在 `Extension` 类里重写 `InitializeServices` 来注册服务。贡献通过构造函数接收它们：

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## 版本 {#versions}

API 有自己的版本号，即*契约版本*，它与 OpenDevelop 的版本无关。新的次版本只会向 API 添加内容。新的主版本可能删除或修改其中的部分内容。扩展可以在任何主版本相同、且次版本不低于其生成时所用版本的 OpenDevelop 上运行。否则 OpenDevelop 会禁用它并告诉用户原因。所以，请针对你希望支持的最旧版本的 OpenDevelop 生成。

这一承诺不包括：

- 下文的[实验性 API](#experimental-api)
- IDE 自身的类，例如 `HostContribution` 指定的类。它们供使用 `RequiresInProcessHosting` 的扩展使用，并且可能在每个 OpenDevelop 版本中变化。
- 以文本形式写出的名称：`CommandPlacement.AtPath` 的路径，以及像 `Icons.16x16.FindIcon` 这样的图像资源。能用 `CommandPlacement.KnownPlacements` 和 `ImageMoniker.KnownValues` 时，请使用它们。

### 实验性 API {#experimental-api}

有些类型和成员不提供兼容性保证。使用它们时编译器会报错，[API 参考（英文）](../../extensibility/reference/README.md)会把它们列出并标上 **Experimental**：

| 错误 | 标记的内容 |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`，用于添加可视化设计器。目前只有 OpenDevelop 自己的设计器使用它，因为它的形态仍在变化。 |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` 和其他一些成员，由 IDE 自身实现和调用。扩展不需要它们。 |
| `ODEXT003` | OpenDevelop 自有的 API，VisualStudio.Extensibility 中没有对应的部分。它的形式还没有定下来。 |

它们在任何版本中都可能变化或消失，包括次版本。如果你想发布一个设计器，请[提交 issue](https://github.com/lextudio/OpenDevelop/issues)，告诉我们你需要什么。
