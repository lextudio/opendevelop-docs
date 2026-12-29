# Keystone Shell：建立在 OpenDevelop 宿主上的产品 {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell 是一项实验，它把 OpenDevelop 裁剪成独立的产品。一个产品就是 OpenDevelop 的窗口和插件加载器，带有自己的名称和图标、只含它需要的 IDE 部分，以及一个或多个扩展。Visual Studio 的隔离 Shell 也是同样的想法。“Keystone Shell”是代号，和 Keystone 本身一样。

本页说明它如何工作，以及为什么这样设计。它不说明如何构建产品，因为目前还没有相应的 SDK。

::: warning 状态
这个标准是草案，在 6.x 期间是实验性的。目前有三个产品（[OpenWharf](../tools/openwharf.md)、[OpenDecompile](../tools/opendecompile.md) 和 [OpenProbe](../tools/openprobe.md)），我只在本机 Apple 芯片的 macOS 上生成并试过它们。没有可下载的内容，Windows 和 Linux 没有试过。
:::

## 想法 {#the-idea}

OpenDevelop 的一部分功能不需要 IDE 也有用：管理容器、阅读已编译的库、分析程序性能。与其为每一项另写一个应用，不如让做这件事的扩展就是 IDE 加载的同一个扩展。产品只增加一个名称、一个图标和一份清单。

由此得出四条规则：

- **一个扩展，两个归宿。**产品不含任何功能代码。它的功能都在扩展里，这些扩展也原样在 IDE 中加载，而且扩展从不问自己运行在哪个产品里，只问某项能力是否存在。
- **只用 Keystone。**产品里的扩展只使用 [Keystone API](concepts.md)。旧的插件系统暴露宿主的内部结构，建立在它之上的标准会把这些内部结构固定下来。
- **按需选用的部分。**产品只显示它列出的宿主窗口，别的都不显示。以后宿主新增的部分，在现有产品里默认是关闭的，所以更新宿主不会给它们多出一个菜单。
- **不共享状态。**产品有自己的设置文件夹、单实例标识、临时文件夹和 macOS 包标识符。它从不读写 OpenDevelop 的设置，所以两者可以同时运行。

## 产品是什么 {#what-a-product-is}

产品是应用根目录里带有 `product.json` 文件的文件夹。宿主在其他一切之前读取它，启动画面也在内。没有它，宿主就是 OpenDevelop。

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` 是反向域名。设置文件夹、单实例标识和包标识符都由它派生，所以它永远不变。
- `name`、`version`、`publisher` 和 `icon` 用在标题栏、macOS 菜单、消息框和“关于”对话框中。没有备用名称：缺少名称的产品无法生成。
- `extensions` 恰好列出要加载的扩展。文件夹里的其他内容会被忽略。
- `workspace` 是产品能打开的最大工作区：`none`、`folder` 或 `solution`。宿主目前还不接受 `solution`。
- `updates` 是可选的。没有它，产品从不检查更新，也从不使用 OpenDevelop 的更新源。

## 部分 {#parts}

“部分”是宿主自己窗口中有名字的一块。产品只写部分的名称，不写菜单路径或类名，所以宿主可以随意调整菜单和面板。第一版有这些：

| 部分 | 增加什么 |
|---|---|
| （总是有） | 窗口、状态栏，以及菜单“文件 > 退出”、“视图”、“窗口”和“帮助 > 关于” |
| `options` | 工具 > 选项 |
| `themes` | 主题选择。没有它，产品跟随系统 |
| `terminal` | 终端面板 |
| `output` | 输出面板 |
| `editor` | 文本文档，以及“编辑”、“格式”和“搜索”菜单 |
| `folders` | 打开文件夹、文件夹视图和工作区信任。需要 `editor` |
| `decompiler` | ILSpy 插件的程序集浏览器和反编译器，带 ILSpy 自己的菜单项。需要 `editor` |

标准里还命名了 `properties`、`errors`、`projects` 和 `debugger`，但宿主还没有实现它们。宿主不认识的名称会让启动停下，并给出一条消息。

没有菜单项的菜单不显示。列出的扩展向其添加了菜单项的菜单会显示，即使它是产品本来没有的宿主菜单，例如 OpenProbe 中的“分析”。

## 宿主加载什么 {#what-the-host-loads}

宿主只加载所列部分背后的插件和所列的扩展。宿主自己的三个插件按部分过滤。扩展添加什么，由扩展自己决定。

扩展可能依赖一个属于产品省去的部分的插件。例如性能探查器的**分析选定的测试**命令依赖单元测试插件。这时宿主在没有该插件的情况下加载扩展，并去掉对它的引用。这称为豁免依赖。需要缺失部分的命令必须隐藏。

## 询问某个部分 {#asking-for-a-part}

使用缺失部分的扩展会得到 `ExtensibilityUnavailableException`，其中写明该部分。它不会悄悄地什么都不发生。要在缺少某个部分的产品里隐藏命令，请使用激活约束：

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

它读取上下文值 `Shell.AbsentParts`，其中列出产品省去的部分。在 IDE 中每个部分都在，所以命令照常显示。`ShellPart` 是 OpenDevelop 自己的 API，在 Visual Studio 的扩展模型中没有对应物，所以它是实验性的，并带有诊断 `ODEXT003`。

## 为什么它们这么大 {#why-they-are-big}

目前生成的产品解压后是 180 到 200 MB，打包后约 50 MB。其中约 24 MB 是产品带的 .NET 运行时。OpenDevelop 本身是 922 MB。

| 应用 | 部分 | 解压后 | 打包后 |
|---|---|---|---|
| OpenWharf | `terminal`、`options`、`themes`、`editor`、`folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`、`editor`、`options`、`themes` | 199 MB | 51 MB |
| OpenProbe | `options`、`themes`，以及性能探查器 | 180 MB | 48 MB |

这些是 Apple 芯片 macOS 上、由宿主的 Debug 构建得到的版本。节省的大部分来自从不加载的内容：.NET 只在编译用到某个程序集的方法时才加载它，所以没有项目的宿主不需要 Roslyn、MSBuild 或 NuGet，只要启动路径不碰它们。程序集内部没有被裁剪。宿主通过清单和 XAML 按名称查找类型，所以 IL 链接器和 Native AOT 都不适用。

## 还没有完成的 {#what-is-not-done}

- Windows 和 Linux。打包脚本已为它们写好，但还没有在那里运行过。
- 产品的 SDK：带生成检查、F5、打包和一致性检查的项目类型。现在产品用 OpenDevelop 仓库里的脚本打包。
- 标准里只有名称的那些部分。
- 目前没有发布版会生成产品，架构也没有冻结。在它之上再生成第二个不同的产品之后，才会冻结。

## 另请参阅 {#see-also}

- [扩展的工作方式](concepts.md)
- [独立工具](../tools/README.md)：这三个产品做什么。
- OpenDevelop 仓库中的设计说明 [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md)（英文），它是权威文本。
