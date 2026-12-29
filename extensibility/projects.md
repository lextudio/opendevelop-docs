# The solution and its projects

`Extensibility.Workspaces()` reads the open solution, changes it, builds it and starts its projects. All paths are full paths.

## Read {#read}

`GetSolutionAsync` returns a copy of the solution. It does not change when the solution does.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

A project has its files, folders, references, packages, launch profiles and output groups. Its configuration and platform are
the active ones. Read any MSBuild property, evaluated for the active configuration, with `GetProjectPropertiesAsync`.

A file has its item metadata, such as `CopyToOutputDirectory`, and says which shared project it comes from. The solution's `SolutionConfigurations` say which configuration
of each project they build.

`ExternalFiles` lists the files outside the project's folder, such as linked files. An assembly reference has `ResolvedPath`
when the file is found from its hint path or beside the project; a framework assembly, which only the build finds, is not.
The solution and its folders have their `Guid`, and the solution's `Properties` hold the entries of its
`SolutionProperties` and `ExtensibilityGlobals` sections. An assembly reference says its `Type` (an assembly, a COM type
library or a native manifest), and an output group gives each file's `Details`: whether it is the key output, and its
path below the output folder.

`PropertyPages` describes the properties a settings page would show: each page has categories and properties, and each
property has its type, the values an enumeration allows, whether it applies to every configuration, and whether it is kept in
the project file or the `.user` file. The values themselves come from `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

The pages are OpenDevelop's own (Application, Build, Build events, Signing, Debug, Reference paths) and those the project's
SDK declares, such as the Razor SDK's.

`GetProjectConfigurationAsync` evaluates a project in another configuration, platform or target framework. Pass `null` for the
active one:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` also says how each property is written and which file sets it: the project file, its `.user` file, or
an imported one.

`QueryProjectsAsync` runs a LINQ query over the projects. `TrackProjectsAsync` runs it again when projects, files, references or
properties change, and tells you when the result is different.

## Change {#change}

`UpdateAsync` takes a batch of changes. All of them are checked before the first one is made.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

A batch can also:

- rename and remove files, folders and projects;
- add files from outside the project as links, and set item metadata;
- add and remove references to projects, shared projects, assemblies, COM type libraries and native manifests, and say
  whether they are copied to the output;
- add projects, solution folders and solution configurations;
- add and remove the configurations and platforms of a project;
- choose the startup projects;
- add, rename, copy, change and remove launch profiles.

`SetProperty` applies to every configuration. `SetConfigurationProperty` changes one configuration or platform and leaves the
others as they are. The value is plain text unless you pass `isExpression: true`, which lets MSBuild expand `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Each change is checked against the solution as it was before the batch. Use a second batch to change what the first one adds.

The packages are restored after the batch when a package or project reference changed.

## Build and run {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Pass `null` for the whole solution or its startup projects. `DebugAsync` starts with the debugger. `RebuildAsync` and
`CleanAsync` work like `BuildAsync`.

These methods throw `InvalidOperationException` when a build or a debug session is running, and
`UnauthorizedAccessException` when the user does not trust the folder.
