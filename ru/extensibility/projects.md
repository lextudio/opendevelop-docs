# Решение и его проекты

`Extensibility.Workspaces()` читает открытое решение, изменяет его, собирает и запускает его проекты. Все пути — полные.

## Чтение {#read}

`GetSolutionAsync` возвращает копию решения. Она не меняется, когда меняется решение.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

У проекта есть его файлы, папки, ссылки, пакеты, профили запуска и группы выходных файлов. Его конфигурация и платформа — активные. Любое свойство MSBuild, вычисленное для активной конфигурации, читается с помощью `GetProjectPropertiesAsync`.

У файла есть метаданные элемента, например `CopyToOutputDirectory`, и указано, из какого общего проекта он берётся. `SolutionConfigurations` решения указывают, какую конфигурацию каждого проекта они собирают.

`ExternalFiles` перечисляет файлы вне папки проекта, например связанные файлы. У ссылки на сборку есть `ResolvedPath`, когда файл найден по пути-подсказке или рядом с проектом; у сборки платформы, которую находит только сборка проекта, его нет. У решения и его папок есть `Guid`, а `Properties` решения содержит записи его разделов `SolutionProperties` и `ExtensibilityGlobals`. Ссылка на сборку указывает свой `Type` (сборка, библиотека типов COM или собственный манифест), а группа выходных файлов даёт `Details` каждого файла: является ли он ключевым выходным файлом и каков его путь внутри выходной папки.

`PropertyPages` описывает свойства, которые показала бы страница настроек: на каждой странице есть категории и свойства, а у каждого свойства — тип, допустимые значения перечисления, признак, применяется ли оно ко всем конфигурациям, и хранится ли оно в файле проекта или в файле `.user`. Сами значения берутся из `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Страницы — это собственные страницы OpenDevelop («Приложение», «Сборка», «События сборки проекта», «Подписывание», «Отладка», «Пути для ссылок») и те, что объявляет SDK проекта, например Razor SDK.

`GetProjectConfigurationAsync` вычисляет проект в другой конфигурации, для другой платформы или целевой платформы. Для активной передайте `null`:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` также показывает, как записано каждое свойство и какой файл его задаёт: файл проекта, его файл `.user` или импортированный.

`QueryProjectsAsync` выполняет LINQ-запрос по проектам. `TrackProjectsAsync` выполняет его снова, когда меняются проекты, файлы, ссылки или свойства, и сообщает, когда результат стал другим.

## Изменение {#change}

`UpdateAsync` принимает пакет изменений. Все они проверяются до того, как будет выполнено первое.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Пакет может также:

- переименовывать и удалять файлы, папки и проекты;
- добавлять файлы вне проекта как ссылки и задавать метаданные элементов;
- добавлять и удалять ссылки на проекты, общие проекты, сборки, библиотеки типов COM и собственные манифесты и указывать, копируются ли они в выходную папку;
- добавлять проекты, папки решения и конфигурации решения;
- добавлять и удалять конфигурации и платформы проекта;
- выбирать запускаемые проекты;
- добавлять, переименовывать, копировать, изменять и удалять профили запуска.

`SetProperty` действует на все конфигурации. `SetConfigurationProperty` изменяет одну конфигурацию или платформу и не затрагивает остальные. Значение — обычный текст, если не передать `isExpression: true`, что позволяет MSBuild раскрыть `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Каждое изменение проверяется относительно решения, каким оно было до пакета. Чтобы изменить то, что добавляет первый пакет, используйте второй.

После пакета пакеты NuGet восстанавливаются, если изменилась ссылка на пакет или проект.

## Сборка и запуск {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Передайте `null` для всего решения или его запускаемых проектов. `DebugAsync` запускает с отладчиком. `RebuildAsync` и `CleanAsync` работают так же, как `BuildAsync`.

Эти методы выбрасывают `InvalidOperationException`, когда идёт сборка или сеанс отладки, и `UnauthorizedAccessException`, когда пользователь не доверяет папке.
