# De oplossing en haar projecten

`Extensibility.Workspaces()` leest de geopende oplossing, wijzigt haar, bouwt haar en start haar projecten. Alle paden zijn volledige paden.

## Lezen {#read}

`GetSolutionAsync` geeft een kopie van de oplossing terug. Die verandert niet wanneer de oplossing verandert.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Een project heeft zijn bestanden, mappen, verwijzingen, pakketten, startprofielen en uitvoergroepen. De configuratie en het platform zijn de actieve. Lees elke MSBuild-eigenschap, geëvalueerd voor de actieve configuratie, met `GetProjectPropertiesAsync`.

Een bestand heeft zijn itemmetagegevens, zoals `CopyToOutputDirectory`, en vermeldt uit welk gedeeld project het komt. De `SolutionConfigurations` van de oplossing vermelden welke configuratie van elk project ze bouwen.

`ExternalFiles` somt de bestanden buiten de map van het project op, zoals gekoppelde bestanden. Een assemblyverwijzing heeft `ResolvedPath` wanneer het bestand via het hintpad of naast het project wordt gevonden; een framework-assembly, die alleen de build vindt, niet. De oplossing en haar mappen hebben hun `Guid`, en de `Properties` van de oplossing bevatten de vermeldingen van de secties `SolutionProperties` en `ExtensibilityGlobals`. Een assemblyverwijzing vermeldt haar `Type` (een assembly, een COM-typebibliotheek of een systeemeigen manifest), en een uitvoergroep geeft van elk bestand de `Details`: of het de sleuteluitvoer is, en het pad onder de uitvoermap.

`PropertyPages` beschrijft de eigenschappen die een instellingenpagina zou tonen: elke pagina heeft categorieën en eigenschappen, en elke eigenschap heeft haar type, de waarden die een opsomming toestaat, of ze voor elke configuratie geldt en of ze in het projectbestand of in het `.user`-bestand wordt bewaard. De waarden zelf komen van `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

De pagina’s zijn die van OpenDevelop zelf (Toepassing, Bouwen, Build-gebeurtenissen, Ondertekenen, Foutopsporing, Verwijzingspaden) en de pagina’s die de SDK van het project declareert, zoals die van de Razor SDK.

`GetProjectConfigurationAsync` evalueert een project in een andere configuratie, een ander platform of een ander doelframework. Geef `null` door voor de actieve:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` vermeldt ook hoe elke eigenschap is geschreven en welk bestand haar instelt: het projectbestand, het `.user`-bestand of een geïmporteerd bestand.

`QueryProjectsAsync` voert een LINQ-query uit over de projecten. `TrackProjectsAsync` voert deze opnieuw uit wanneer projecten, bestanden, verwijzingen of eigenschappen veranderen, en laat u weten wanneer het resultaat anders is.

## Wijzigen {#change}

`UpdateAsync` neemt een batch wijzigingen. Ze worden allemaal gecontroleerd voordat de eerste wordt uitgevoerd.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Een batch kan ook:

- bestanden, mappen en projecten hernoemen en verwijderen;
- bestanden van buiten het project als koppelingen toevoegen en itemmetagegevens instellen;
- verwijzingen naar projecten, gedeelde projecten, assembly’s, COM-typebibliotheken en systeemeigen manifesten toevoegen en verwijderen, en aangeven of ze naar de uitvoer worden gekopieerd;
- projecten, oplossingsmappen en oplossingsconfiguraties toevoegen;
- de configuraties en platforms van een project toevoegen en verwijderen;
- de startprojecten kiezen;
- startprofielen toevoegen, hernoemen, kopiëren, wijzigen en verwijderen.

`SetProperty` geldt voor elke configuratie. `SetConfigurationProperty` wijzigt één configuratie of platform en laat de andere ongewijzigd. De waarde is gewone tekst, tenzij u `isExpression: true` doorgeeft, waardoor MSBuild `$(...)` uitvouwt:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Elke wijziging wordt gecontroleerd aan de hand van de oplossing zoals die vóór de batch was. Gebruik een tweede batch om te wijzigen wat de eerste toevoegt.

De pakketten worden na de batch hersteld als een pakket- of projectverwijzing is gewijzigd.

## Bouwen en uitvoeren {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Geef `null` door voor de hele oplossing of haar startprojecten. `DebugAsync` start met de debugger. `RebuildAsync` en `CleanAsync` werken zoals `BuildAsync`.

Deze methoden werpen `InvalidOperationException` wanneer er een build of foutopsporingssessie actief is, en `UnauthorizedAccessException` wanneer de gebruiker de map niet vertrouwt.
