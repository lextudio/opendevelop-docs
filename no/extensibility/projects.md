# Løsningen og prosjektene i den

`Extensibility.Workspaces()` leser den åpne løsningen, endrer den, bygger den og starter prosjektene i den. Alle baner er fullstendige baner.

## Lese {#read}

`GetSolutionAsync` returnerer en kopi av løsningen. Den endres ikke når løsningen endres.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Et prosjekt har filer, mapper, referanser, pakker, startprofiler og utdatagrupper. Konfigurasjonen og plattformen er de aktive. Les en hvilken som helst MSBuild-egenskap, evaluert for den aktive konfigurasjonen, med `GetProjectPropertiesAsync`.

En fil har metadata for elementet, for eksempel `CopyToOutputDirectory`, og sier hvilket delt prosjekt den kommer fra. `SolutionConfigurations` i løsningen sier hvilken konfigurasjon av hvert prosjekt de bygger.

`ExternalFiles` lister opp filene utenfor mappen til prosjektet, for eksempel koblede filer. En assemblyreferanse har `ResolvedPath` når filen finnes ut fra tipsbanen eller ved siden av prosjektet; en rammeverksassembly, som bare byggingen finner, har ikke det. Løsningen og mappene i den har `Guid`, og `Properties` for løsningen inneholder oppføringene i seksjonene `SolutionProperties` og `ExtensibilityGlobals`. En assemblyreferanse oppgir `Type` (en assembly, et COM-typebibliotek eller et internt manifest), og en utdatagruppe gir `Details` for hver fil: om den er hovedutdataene, og banen under utdatamappen.

`PropertyPages` beskriver egenskapene en innstillingsside ville vise: Hver side har kategorier og egenskaper, og hver egenskap har sin type, verdiene en opplisting tillater, om den gjelder for alle konfigurasjoner, og om den lagres i prosjektfilen eller i `.user`-filen. Selve verdiene kommer fra `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Sidene er OpenDevelops egne (Program, Bygg, Bygghendelser, Signering, Feilsøking, Referansebaner) og de SDK-en til prosjektet deklarerer, for eksempel de fra Razor SDK.

`GetProjectConfigurationAsync` evaluerer et prosjekt i en annen konfigurasjon, plattform eller målplattform. Send inn `null` for den aktive:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` sier også hvordan hver egenskap er skrevet og hvilken fil som angir den: prosjektfilen, `.user`-filen til prosjektet eller en importert fil.

`QueryProjectsAsync` kjører en LINQ-spørring over prosjektene. `TrackProjectsAsync` kjører den på nytt når prosjekter, filer, referanser eller egenskaper endres, og sier fra når resultatet er et annet.

## Endre {#change}

`UpdateAsync` tar en sats med endringer. Alle kontrolleres før den første utføres.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

En sats kan også:

- gi nytt navn til og fjerne filer, mapper og prosjekter;
- legge til filer utenfor prosjektet som koblinger, og angi metadata for elementer;
- legge til og fjerne referanser til prosjekter, delte prosjekter, assemblyer, COM-typebiblioteker og interne manifester, og angi om de kopieres til utdataene;
- legge til prosjekter, løsningsmapper og løsningskonfigurasjoner;
- legge til og fjerne konfigurasjonene og plattformene til et prosjekt;
- velge oppstartsprosjektene;
- legge til, gi nytt navn til, kopiere, endre og fjerne startprofiler.

`SetProperty` gjelder for alle konfigurasjoner. `SetConfigurationProperty` endrer én konfigurasjon eller plattform og lar de andre være som de er. Verdien er ren tekst med mindre du sender inn `isExpression: true`, som lar MSBuild utvide `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Hver endring kontrolleres mot løsningen slik den var før satsen. Bruk en ny sats til å endre det den første legger til.

Pakkene gjenopprettes etter satsen når en pakke- eller prosjektreferanse er endret.

## Bygge og kjøre {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Send inn `null` for hele løsningen eller oppstartsprosjektene. `DebugAsync` starter med feilsøkeren. `RebuildAsync` og `CleanAsync` virker som `BuildAsync`.

Disse metodene kaster `InvalidOperationException` når en bygging eller en feilsøkingsøkt pågår, og `UnauthorizedAccessException` når brukeren ikke klarerer mappen.
