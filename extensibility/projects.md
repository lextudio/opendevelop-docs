# The solution and its projects

`Extensibility.Workspaces()` reads the open solution, changes it, builds it and starts its projects. All paths are full paths.

## Read

`GetSolutionAsync` returns a copy of the solution. It does not change when the solution does.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

A project has its files, folders, references, packages, launch profiles and output groups. Its configuration and platform are
the active ones. Read any MSBuild property, evaluated for the active configuration, with `GetProjectPropertiesAsync`.

A file has its item metadata, such as `CopyToOutputDirectory`. The solution's `SolutionConfigurations` say which configuration
of each project they build.

`GetProjectConfigurationAsync` evaluates a project in another configuration, platform or target framework. Pass `null` for the
active one:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`QueryProjectsAsync` runs a LINQ query over the projects. `TrackProjectsAsync` runs it again when projects, files, references or
properties change, and tells you when the result is different.

## Change

`UpdateAsync` takes a batch of changes. All of them are checked before the first one is made.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

A batch can also:

- rename and remove files, folders and projects;
- add and remove project and assembly references;
- add projects, solution folders and solution configurations;
- choose the startup projects;
- add, rename, copy, change and remove launch profiles.

The packages are restored after the batch when a package or project reference changed.

## Build and run

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Pass `null` for the whole solution or its startup projects. `DebugAsync` starts with the debugger. `RebuildAsync` and
`CleanAsync` work like `BuildAsync`.

These methods throw `InvalidOperationException` when a build or a debug session is running, and
`UnauthorizedAccessException` when the user does not trust the folder.
