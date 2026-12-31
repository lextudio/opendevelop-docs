# Die Projektmappe und ihre Projekte

`Extensibility.Workspaces()` liest die geöffnete Projektmappe, ändert sie, erstellt sie und startet ihre Projekte. Alle Pfade sind vollständige Pfade.

## Lesen {#read}

`GetSolutionAsync` gibt eine Kopie der Projektmappe zurück. Sie ändert sich nicht, wenn sich die Projektmappe ändert.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Ein Projekt hat seine Dateien, Ordner, Verweise, Pakete, Startprofile und Ausgabegruppen. Seine Konfiguration und Plattform sind die aktiven. Lesen Sie mit `GetProjectPropertiesAsync` beliebige MSBuild-Eigenschaften, ausgewertet für die aktive Konfiguration.

Eine Datei hat ihre Elementmetadaten, etwa `CopyToOutputDirectory`, und gibt an, aus welchem freigegebenen Projekt sie stammt. Die `SolutionConfigurations` der Projektmappe geben an, welche Konfiguration jedes Projekts sie erstellen.

`ExternalFiles` listet die Dateien außerhalb des Projektordners auf, etwa verknüpfte Dateien. Ein Assemblyverweis hat `ResolvedPath`, wenn die Datei über ihren Hinweispfad oder neben dem Projekt gefunden wird; eine Framework-Assembly, die nur der Build findet, hat ihn nicht. Die Projektmappe und ihre Ordner haben ihre `Guid`, und die `Properties` der Projektmappe enthalten die Einträge ihrer Abschnitte `SolutionProperties` und `ExtensibilityGlobals`. Ein Assemblyverweis nennt seinen `Type` (eine Assembly, eine COM-Typbibliothek oder ein natives Manifest), und eine Ausgabegruppe gibt die `Details` jeder Datei an: ob sie die Hauptausgabe ist, und ihren Pfad unterhalb des Ausgabeordners.

`PropertyPages` beschreibt die Eigenschaften, die eine Einstellungsseite zeigen würde: Jede Seite hat Kategorien und Eigenschaften, und jede Eigenschaft hat ihren Typ, die Werte, die eine Enumeration zulässt, ob sie für jede Konfiguration gilt und ob sie in der Projektdatei oder in der `.user`-Datei gespeichert wird. Die Werte selbst kommen von `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Die Seiten sind die eigenen von OpenDevelop (Anwendung, Erstellen, Build-Ereignisse, Signieren, Debuggen, Referenzpfade) sowie jene, die das SDK des Projekts deklariert, etwa die des Razor SDK.

`GetProjectConfigurationAsync` wertet ein Projekt in einer anderen Konfiguration, Plattform oder einem anderen Zielframework aus. Übergeben Sie `null` für das aktive:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` gibt außerdem an, wie jede Eigenschaft geschrieben ist und welche Datei sie setzt: die Projektdatei, ihre `.user`-Datei oder eine importierte Datei.

`QueryProjectsAsync` führt eine LINQ-Abfrage über die Projekte aus. `TrackProjectsAsync` führt sie erneut aus, wenn sich Projekte, Dateien, Verweise oder Eigenschaften ändern, und benachrichtigt Sie, wenn das Ergebnis anders ist.

## Ändern {#change}

`UpdateAsync` nimmt einen Stapel von Änderungen entgegen. Alle werden geprüft, bevor die erste vorgenommen wird.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Ein Stapel kann außerdem:

- Dateien, Ordner und Projekte umbenennen und entfernen;
- Dateien von außerhalb des Projekts als Verknüpfungen hinzufügen und Elementmetadaten setzen;
- Verweise auf Projekte, freigegebene Projekte, Assemblys, COM-Typbibliotheken und native Manifeste hinzufügen und entfernen und angeben, ob sie in die Ausgabe kopiert werden;
- Projekte, Projektmappenordner und Projektmappenkonfigurationen hinzufügen;
- die Konfigurationen und Plattformen eines Projekts hinzufügen und entfernen;
- die Startprojekte wählen;
- Startprofile hinzufügen, umbenennen, kopieren, ändern und entfernen.

`SetProperty` gilt für jede Konfiguration. `SetConfigurationProperty` ändert eine Konfiguration oder Plattform und lässt die anderen unverändert. Der Wert ist reiner Text, sofern Sie nicht `isExpression: true` übergeben, womit MSBuild `$(...)` expandiert:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Jede Änderung wird gegen die Projektmappe geprüft, wie sie vor dem Stapel war. Verwenden Sie einen zweiten Stapel, um zu ändern, was der erste hinzufügt.

Die Pakete werden nach dem Stapel wiederhergestellt, wenn sich ein Paket- oder Projektverweis geändert hat.

## Erstellen und ausführen {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Übergeben Sie `null` für die gesamte Projektmappe oder ihre Startprojekte. `DebugAsync` startet mit dem Debugger. `RebuildAsync` und `CleanAsync` funktionieren wie `BuildAsync`.

Diese Methoden lösen `InvalidOperationException` aus, wenn ein Build oder eine Debugsitzung läuft, und `UnauthorizedAccessException`, wenn der Benutzer dem Ordner nicht vertraut.
