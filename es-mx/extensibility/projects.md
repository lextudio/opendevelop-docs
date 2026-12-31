# La solución y sus proyectos

`Extensibility.Workspaces()` lee la solución abierta, la cambia, la compila e inicia sus proyectos. Todas las rutas son rutas completas.

## Leer {#read}

`GetSolutionAsync` devuelve una copia de la solución. No cambia cuando cambia la solución.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Un proyecto tiene sus archivos, carpetas, referencias, paquetes, perfiles de inicio y grupos de salida. Su configuración y plataforma son las activas. Lea cualquier propiedad de MSBuild, evaluada para la configuración activa, con `GetProjectPropertiesAsync`.

Un archivo tiene sus metadatos de elemento, como `CopyToOutputDirectory`, e indica de qué proyecto compartido procede. Las `SolutionConfigurations` de la solución indican qué configuración de cada proyecto compilan.

`ExternalFiles` enumera los archivos situados fuera de la carpeta del proyecto, como los archivos vinculados. Una referencia de ensamblado tiene `ResolvedPath` cuando el archivo se encuentra a partir de su ruta de sugerencia o junto al proyecto; un ensamblado del marco, que solo encuentra la compilación, no la tiene. La solución y sus carpetas tienen su `Guid`, y las `Properties` de la solución contienen las entradas de sus secciones `SolutionProperties` y `ExtensibilityGlobals`. Una referencia de ensamblado indica su `Type` (un ensamblado, una biblioteca de tipos COM o un manifiesto nativo), y un grupo de salida da los `Details` de cada archivo: si es la salida principal y su ruta bajo la carpeta de salida.

`PropertyPages` describe las propiedades que mostraría una página de configuración: cada página tiene categorías y propiedades, y cada propiedad tiene su tipo, los valores que permite una enumeración, si se aplica a todas las configuraciones y si se guarda en el archivo de proyecto o en el archivo `.user`. Los valores en sí proceden de `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Las páginas son las propias de OpenDevelop (Aplicación, Compilación, Eventos de compilación, Firma, Depuración, Rutas de referencia) y las que declara el SDK del proyecto, como las del SDK de Razor.

`GetProjectConfigurationAsync` evalúa un proyecto en otra configuración, plataforma o plataforma de destino. Pase `null` para la activa:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` indica además cómo está escrita cada propiedad y qué archivo la establece: el archivo de proyecto, su archivo `.user` o uno importado.

`QueryProjectsAsync` ejecuta una consulta LINQ sobre los proyectos. `TrackProjectsAsync` la vuelve a ejecutar cuando cambian los proyectos, archivos, referencias o propiedades, y le avisa cuando el resultado es distinto.

## Cambiar {#change}

`UpdateAsync` acepta un lote de cambios. Todos se comprueban antes de hacer el primero.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Un lote también puede:

- cambiar el nombre y quitar archivos, carpetas y proyectos;
- agregar archivos de fuera del proyecto como vínculos y establecer metadatos de elementos;
- agregar y quitar referencias a proyectos, proyectos compartidos, ensamblados, bibliotecas de tipos COM y manifiestos nativos, e indicar si se copian a la salida;
- agregar proyectos, carpetas de solución y configuraciones de solución;
- agregar y quitar las configuraciones y plataformas de un proyecto;
- elegir los proyectos de inicio;
- agregar, cambiar de nombre, copiar, cambiar y quitar perfiles de inicio.

`SetProperty` se aplica a todas las configuraciones. `SetConfigurationProperty` cambia una configuración o plataforma y deja las demás como están. El valor es texto sin formato, a menos que pase `isExpression: true`, que permite que MSBuild expanda `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Cada cambio se comprueba contra la solución tal como estaba antes del lote. Use un segundo lote para cambiar lo que agrega el primero.

Los paquetes se restauran después del lote cuando ha cambiado una referencia de paquete o de proyecto.

## Compilar y ejecutar {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Pase `null` para toda la solución o sus proyectos de inicio. `DebugAsync` inicia con el depurador. `RebuildAsync` y `CleanAsync` funcionan como `BuildAsync`.

Estos métodos lanzan `InvalidOperationException` cuando hay una compilación o una sesión de depuración en curso, y `UnauthorizedAccessException` cuando el usuario no confía en la carpeta.
