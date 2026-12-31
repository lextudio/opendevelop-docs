# Řešení a jeho projekty

`Extensibility.Workspaces()` čte otevřené řešení, mění ho, sestavuje a spouští jeho projekty. Všechny cesty jsou úplné.

## Čtení {#read}

`GetSolutionAsync` vrací kopii řešení. Ta se nemění, když se změní řešení.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Projekt má své soubory, složky, odkazy, balíčky, spouštěcí profily a skupiny výstupů. Jeho konfigurace a platforma jsou ty aktivní. Libovolnou vlastnost nástroje MSBuild vyhodnocenou pro aktivní konfiguraci přečtete pomocí `GetProjectPropertiesAsync`.

Soubor má metadata položky, například `CopyToOutputDirectory`, a říká, ze kterého sdíleného projektu pochází. `SolutionConfigurations` řešení říká, kterou konfiguraci každého projektu sestavují.

`ExternalFiles` uvádí soubory mimo složku projektu, například propojené soubory. Odkaz na sestavení má `ResolvedPath`, když se soubor najde podle jeho cesty nápovědy nebo vedle projektu; sestavení z frameworku, které najde jen sestavování, ji nemá. Řešení a jeho složky mají svůj `Guid` a `Properties` řešení obsahují položky jeho sekcí `SolutionProperties` a `ExtensibilityGlobals`. Odkaz na sestavení uvádí svůj `Type` (sestavení, knihovna typů COM nebo nativní manifest) a skupina výstupů uvádí `Details` každého souboru: zda jde o klíčový výstup a jeho cestu pod výstupní složkou.

`PropertyPages` popisuje vlastnosti, které by zobrazila stránka nastavení: každá stránka má kategorie a vlastnosti a každá vlastnost má svůj typ, hodnoty, které dovoluje výčet, informaci, zda platí pro každou konfiguraci a zda se ukládá do souboru projektu, nebo do souboru `.user`. Samotné hodnoty pocházejí z `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Stránky jsou vlastní stránky OpenDevelopu (Aplikace, Sestavení, Události sestavení, Podepisování, Ladění, Cesty odkazů) a ty, které deklaruje sada SDK projektu, například sada Razor SDK.

`GetProjectConfigurationAsync` vyhodnotí projekt v jiné konfiguraci, platformě nebo cílovém frameworku. Pro aktivní předejte `null`:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` také uvádí, jak je každá vlastnost zapsána a který soubor ji nastavuje: soubor projektu, jeho soubor `.user`, nebo importovaný soubor.

`QueryProjectsAsync` spouští nad projekty dotaz LINQ. `TrackProjectsAsync` ho spustí znovu, když se změní projekty, soubory, odkazy nebo vlastnosti, a řekne vám, když se výsledek liší.

## Změny {#change}

`UpdateAsync` přijímá dávku změn. Všechny se zkontrolují dříve, než se provede první.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Dávka také může:

- přejmenovávat a odebírat soubory, složky a projekty;
- přidávat soubory mimo projekt jako propojení a nastavovat metadata položek;
- přidávat a odebírat odkazy na projekty, sdílené projekty, sestavení, knihovny typů COM a nativní manifesty a určovat, zda se kopírují do výstupu;
- přidávat projekty, složky řešení a konfigurace řešení;
- přidávat a odebírat konfigurace a platformy projektu;
- volit spouštěné projekty;
- přidávat, přejmenovávat, kopírovat, měnit a odebírat spouštěcí profily.

`SetProperty` platí pro každou konfiguraci. `SetConfigurationProperty` změní jednu konfiguraci nebo platformu a ostatní ponechá, jak jsou. Hodnota je prostý text, pokud nepředáte `isExpression: true`, které nástroji MSBuild umožní rozvinout `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Každá změna se kontroluje proti řešení ve stavu před dávkou. Chcete-li změnit to, co první dávka přidá, použijte druhou.

Balíčky se po dávce obnoví, pokud se změnil odkaz na balíček nebo projekt.

## Sestavení a spuštění {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Pro celé řešení nebo jeho spouštěné projekty předejte `null`. `DebugAsync` spouští s ladicím programem. `RebuildAsync` a `CleanAsync` fungují jako `BuildAsync`.

Tyto metody vyvolají `InvalidOperationException`, když běží sestavení nebo relace ladění, a `UnauthorizedAccessException`, když uživatel složce nedůvěřuje.
