# A megoldás és a projektjei

Az `Extensibility.Workspaces()` beolvassa a megnyitott megoldást, módosítja, összeállítja és elindítja a projektjeit. Minden elérési út teljes elérési út.

## Olvasás {#read}

A `GetSolutionAsync` a megoldás másolatát adja vissza. Ez nem változik, amikor a megoldás változik.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Egy projektnek fájljai, mappái, hivatkozásai, csomagjai, indítási profiljai és kimeneti csoportjai vannak. A konfigurációja és a platformja az aktív. Bármely MSBuild-tulajdonságot az aktív konfigurációra kiértékelve olvashat be a `GetProjectPropertiesAsync` segítségével.

Egy fájlnak vannak elemmetaadatai, például `CopyToOutputDirectory`, és megadja, melyik megosztott projektből származik. A megoldás `SolutionConfigurations` tulajdonsága megadja, hogy az egyes projektek melyik konfigurációját állítják össze.

Az `ExternalFiles` a projekt mappáján kívüli fájlokat, például a csatolt fájlokat sorolja fel. A szerelvényhivatkozásnak van `ResolvedPath` értéke, ha a fájl megtalálható a javasolt elérési útja alapján vagy a projekt mellett; a keretrendszer szerelvényének, amelyet csak az összeállítás talál meg, nincs. A megoldásnak és mappáinak van `Guid` értéke, a megoldás `Properties` tulajdonsága pedig a `SolutionProperties` és az `ExtensibilityGlobals` szakaszok bejegyzéseit tartalmazza. A szerelvényhivatkozás megadja a `Type` értékét (szerelvény, COM-típustár vagy natív jegyzékfájl), a kimeneti csoport pedig minden fájl `Details` adatait: hogy az-e a kulcskimenet, és mi az elérési útja a kimeneti mappán belül.

A `PropertyPages` leírja azokat a tulajdonságokat, amelyeket egy beállítási lap megjelenítene: minden lapnak kategóriái és tulajdonságai vannak, minden tulajdonságnak pedig típusa, a felsorolás által megengedett értékei, valamint az, hogy minden konfigurációra vonatkozik-e, és hogy a projektfájlban vagy a `.user` fájlban tárolják-e. Magukat az értékeket a `GetProjectConfigurationAsync` adja:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

A lapok az OpenDevelop saját lapjai (Alkalmazás, Összeállítás, Összeállítási események, Aláírás, Hibakeresés, Hivatkozási útvonalak), valamint azok, amelyeket a projekt SDK-ja deklarál, például a Razor SDK-é.

A `GetProjectConfigurationAsync` egy projektet más konfigurációban, platformon vagy cél-keretrendszerben értékel ki. Az aktívhoz adjon át `null` értéket:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

A `release.PropertyDetails` azt is megadja, hogyan van leírva az egyes tulajdonság, és melyik fájl állítja be: a projektfájl, annak `.user` fájlja vagy egy importált fájl.

A `QueryProjectsAsync` LINQ-lekérdezést futtat a projekteken. A `TrackProjectsAsync` újra futtatja, amikor projektek, fájlok, hivatkozások vagy tulajdonságok változnak, és jelzi, ha az eredmény eltér.

## Módosítás {#change}

Az `UpdateAsync` módosítások kötegét fogadja. Mindegyiket ellenőrzi, mielőtt az elsőt végrehajtaná.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Egy köteg még a következőket is elvégezheti:

- fájlok, mappák és projektek átnevezése és eltávolítása;
- projekten kívüli fájlok hozzáadása hivatkozásként, és elemmetaadatok beállítása;
- projektekre, megosztott projektekre, szerelvényekre, COM-típustárakra és natív jegyzékfájlokra mutató hivatkozások hozzáadása és eltávolítása, valamint annak megadása, hogy a kimenetbe másolja-e őket;
- projektek, megoldásmappák és megoldáskonfigurációk hozzáadása;
- egy projekt konfigurációinak és platformjainak hozzáadása és eltávolítása;
- az indítási projektek kiválasztása;
- indítási profilok hozzáadása, átnevezése, másolása, módosítása és eltávolítása.

A `SetProperty` minden konfigurációra vonatkozik. A `SetConfigurationProperty` egyetlen konfigurációt vagy platformot módosít, a többit változatlanul hagyja. Az érték egyszerű szöveg, hacsak nem ad át `isExpression: true` értéket, amely lehetővé teszi, hogy az MSBuild kifejtse a `$(...)` kifejezéseket:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Minden módosítást a köteg előtti állapotú megoldáson ellenőriz. Ha azt szeretné módosítani, amit az első hozzáad, használjon második köteget.

Ha egy csomag- vagy projekthivatkozás megváltozott, a köteg után a csomagok visszaállítása következik.

## Összeállítás és futtatás {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

A teljes megoldáshoz vagy annak indítási projektjeihez adjon át `null` értéket. A `DebugAsync` a hibakeresővel indít. A `RebuildAsync` és a `CleanAsync` a `BuildAsync` módjára működik.

Ezek a metódusok `InvalidOperationException` kivételt dobnak, ha összeállítás vagy hibakeresési munkamenet fut, és `UnauthorizedAccessException` kivételt, ha a felhasználó nem bízik meg a mappában.
