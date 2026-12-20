# 解决方案及其项目

`Extensibility.Workspaces()` 用于读取打开的解决方案、修改它、生成它并启动其中的项目。所有路径都是完整路径。

## 读取 {#read}

`GetSolutionAsync` 返回解决方案的一份副本。解决方案变化时，副本不会跟着变。

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

项目包含它的文件、文件夹、引用、包、启动配置文件和输出组。它的配置和平台是当前活动的那一组。用 `GetProjectPropertiesAsync` 可以读取任意 MSBuild 属性，按活动配置求值。

文件带有它的项元数据（例如 `CopyToOutputDirectory`），并说明它来自哪个共享项目。解决方案的 `SolutionConfigurations` 说明各解决方案配置分别生成每个项目的哪个配置。

`ExternalFiles` 列出项目文件夹之外的文件，例如链接文件。如果能根据提示路径或在项目旁找到程序集引用的文件，该引用就有 `ResolvedPath`；框架程序集只有生成过程才能找到，因此没有。解决方案及其文件夹有各自的 `Guid`，解决方案的 `Properties` 保存其 `SolutionProperties` 和 `ExtensibilityGlobals` 节中的条目。程序集引用会说明它的 `Type`（程序集、COM 类型库或本机清单），输出组给出每个文件的 `Details`：它是否为主要输出，以及它在输出文件夹下的路径。

`PropertyPages` 描述设置页会显示的属性：每个页面有分类和属性，每个属性有类型、枚举允许的取值、是否适用于所有配置，以及保存在项目文件还是 `.user` 文件中。属性值本身来自 `GetProjectConfigurationAsync`：

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

这些页面包括 OpenDevelop 自己的页面（Application、Build、Build events、Signing、Debug、Reference paths），以及项目的 SDK 声明的页面，例如 Razor SDK 的页面。

`GetProjectConfigurationAsync` 在另一个配置、平台或目标框架下对项目求值。传入 `null` 表示使用当前活动的那个：

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` 还说明每个属性是怎样书写的、由哪个文件设置：项目文件、它的 `.user` 文件，或某个导入的文件。

`QueryProjectsAsync` 对项目执行 LINQ 查询。`TrackProjectsAsync` 在项目、文件、引用或属性变化时重新执行查询，并在结果不同时通知你。

## 修改 {#change}

`UpdateAsync` 接收一批更改。所有更改都会在执行第一个之前先经过检查。

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

批次还可以：

- 重命名和移除文件、文件夹和项目；
- 把项目之外的文件作为链接添加，并设置项元数据；
- 添加和移除对项目、共享项目、程序集、COM 类型库和本机清单的引用，并说明它们是否复制到输出目录；
- 添加项目、解决方案文件夹和解决方案配置；
- 添加和移除项目的配置与平台；
- 选择启动项目；
- 添加、重命名、复制、修改和移除启动配置文件。

`SetProperty` 作用于所有配置。`SetConfigurationProperty` 只修改某一个配置或平台，其余保持不变。除非传入 `isExpression: true`（让 MSBuild 展开 `$(...)`），否则值按纯文本处理：

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

每项更改都是对照批次执行前的解决方案来检查的。要修改第一个批次添加的内容，请再发送第二个批次。

当包引用或项目引用发生变化时，批次完成后会还原包。

## 生成和运行 {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

传入 `null` 表示整个解决方案或其启动项目。`DebugAsync` 带调试器启动。`RebuildAsync` 和 `CleanAsync` 的用法与 `BuildAsync` 相同。

当生成或调试会话正在进行时，这些方法会抛出 `InvalidOperationException`；当用户不信任该文件夹时，会抛出 `UnauthorizedAccessException`。
