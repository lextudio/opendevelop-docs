# 入门

本指南创建一个带一个命令的扩展，运行它，并告诉你接下来看什么。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[编写一个简单的插件](../manual/walkthroughs/first-extension.md)。
<!-- /walkthroughs -->

## 开始之前 {#before-you-start}

你需要：

- OpenDevelop 6.0.0 或更高版本，它包含这套 API 和相应的生成工具；
- .NET 11 SDK。

不需要 OpenDevelop 的源代码。

## 创建项目 {#create-the-project}

在 OpenDevelop 里选择**文件 > 新建 > 解决方案**，并选用 **OpenDevelop Extension** 模板。它会创建三个文件：

| 文件 | 用途 |
|---|---|
| 项目文件 | 设置 `OpenDevelopUseExtensibility`，并找到已安装的 OpenDevelop 用于生成 |
| `ExtensionEntryPoint.cs` | 给出扩展的名称、版本和发布者 |
| `HelloCommand.cs` | **工具**菜单里的一个命令 |

你也可以从 [HelloCommand](../../extensibility/samples/HelloCommand) 示例的副本开始。示例把公共的项目设置放在 [Directory.Build.props](../../extensibility/samples/Directory.Build.props) 里，所以也要复制这个文件。

## 看看这个命令 {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` 告诉生成过程：这个类向 IDE 添加了某些内容。
- `CommandConfiguration` 说明命令叫什么、出现在哪里。
- `ExecuteCommandAsync` 在用户选择该命令时运行。
- `Extensibility` 是访问 API 各部分的入口。`Shell()` 是其中一个领域。

无需编写清单。生成过程根据你的 `[Contribution]` 类创建 `.addin` 文件。

## 运行和调试 {#run-and-debug-it}

在 OpenDevelop 里按 **F5**。会启动第二个 OpenDevelop，它加载了你的扩展并使用自己的配置，所以你的正常设置不受影响。选择**工具 > Say Hello**；模板生成的命令名称与此类似。

不使用 IDE 时，先生成项目，再带上输出文件夹启动 OpenDevelop：

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

在 Windows 和 Linux 上，请使用你自己的 OpenDevelop 路径。

## 如果出了问题 {#if-something-does-not-work}

| 现象 | 原因 |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop 不在默认位置。把 `OPENDEVELOP_APP_PATH` 设为它的可执行文件路径。 |
| 生成过程找到了 OpenDevelop，但找不到 `OpenDevelop.Extensibility` | 这个 OpenDevelop 版本太旧。请安装 6.0.0 或更高版本。 |
| 菜单里没有该命令 | 类缺少 `[Contribution]` 特性，或者它的配置没有指定位置。 |

## 下一步 {#next}

阅读[扩展的工作方式](concepts.md)，然后阅读你需要的部分的指南。
