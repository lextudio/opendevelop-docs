# Lösningen och dess projekt

`Extensibility.Workspaces()` läser den öppna lösningen, ändrar den, bygger den och startar dess projekt. Alla sökvägar är fullständiga sökvägar.

## Läs {#read}

`GetSolutionAsync` returnerar en kopia av lösningen. Den ändras inte när lösningen ändras.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Ett projekt har sina filer, mappar, referenser, paket, startprofiler och utdatagrupper. Dess konfiguration och plattform är de aktiva. Läs valfri MSBuild-egenskap, utvärderad för den aktiva konfigurationen, med `GetProjectPropertiesAsync`.

En fil har sina objektmetadata, till exempel `CopyToOutputDirectory`, och anger vilket delat projekt den kommer från. Lösningens `SolutionConfigurations` anger vilken konfiguration av varje projekt de bygger.

`ExternalFiles` listar filerna utanför projektets mapp, till exempel länkade filer. En sammansättningsreferens har `ResolvedPath` när filen hittas via dess tipssökväg eller bredvid projektet; en ramverkssammansättning, som bara bygget hittar, har det inte. Lösningen och dess mappar har sitt `Guid`, och lösningens `Properties` innehåller posterna i avsnitten `SolutionProperties` och `ExtensibilityGlobals`. En sammansättningsreferens anger sin `Type` (en sammansättning, ett COM-typbibliotek eller ett inbyggt manifest), och en utdatagrupp ger varje fils `Details`: om den är den primära utdatan, och dess sökväg under utdatamappen.

`PropertyPages` beskriver de egenskaper som en inställningssida skulle visa: varje sida har kategorier och egenskaper, och varje egenskap har sin typ, de värden som en uppräkning tillåter, om den gäller varje konfiguration och om den sparas i projektfilen eller i `.user`-filen. Själva värdena kommer från `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Sidorna är OpenDevelops egna (Program, Bygg, Bygghändelser, Signering, Felsök, Referenssökvägar) och de som projektets SDK deklarerar, till exempel Razor SDK:s.

`GetProjectConfigurationAsync` utvärderar ett projekt i en annan konfiguration, plattform eller ett annat målramverk. Skicka `null` för det aktiva:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` anger också hur varje egenskap skrivs och vilken fil som anger den: projektfilen, dess `.user`-fil eller en importerad fil.

`QueryProjectsAsync` kör en LINQ-fråga över projekten. `TrackProjectsAsync` kör den igen när projekt, filer, referenser eller egenskaper ändras, och talar om när resultatet har blivit ett annat.

## Ändra {#change}

`UpdateAsync` tar en batch med ändringar. Alla kontrolleras innan den första görs.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

En batch kan också:

- byta namn på och ta bort filer, mappar och projekt;
- lägga till filer utanför projektet som länkar, och ange objektmetadata;
- lägga till och ta bort referenser till projekt, delade projekt, sammansättningar, COM-typbibliotek och inbyggda manifest, och ange om de kopieras till utdatan;
- lägga till projekt, lösningsmappar och lösningskonfigurationer;
- lägga till och ta bort konfigurationer och plattformar för ett projekt;
- välja startprojekt;
- lägga till, byta namn på, kopiera, ändra och ta bort startprofiler.

`SetProperty` gäller varje konfiguration. `SetConfigurationProperty` ändrar en konfiguration eller plattform och lämnar de andra som de är. Värdet är oformaterad text om du inte skickar `isExpression: true`, vilket låter MSBuild expandera `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Varje ändring kontrolleras mot lösningen som den var före batchen. Använd en andra batch för att ändra det som den första lägger till.

Paketen återställs efter batchen när en paket- eller projektreferens har ändrats.

## Bygg och kör {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Skicka `null` för hela lösningen eller dess startprojekt. `DebugAsync` startar med felsökaren. `RebuildAsync` och `CleanAsync` fungerar som `BuildAsync`.

Dessa metoder kastar `InvalidOperationException` när ett bygge eller en felsökningssession pågår, och `UnauthorizedAccessException` när användaren inte litar på mappen.
