# Rozwiązanie i jego projekty

`Extensibility.Workspaces()` odczytuje otwarte rozwiązanie, zmienia je, buduje i uruchamia jego projekty. Wszystkie ścieżki są pełnymi ścieżkami.

## Odczyt {#read}

`GetSolutionAsync` zwraca kopię rozwiązania. Nie zmienia się ona, gdy zmienia się rozwiązanie.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Projekt ma swoje pliki, foldery, odwołania, pakiety, profile uruchamiania i grupy wyjściowe. Jego konfiguracja i platforma to te aktywne. Dowolną właściwość MSBuild, obliczoną dla aktywnej konfiguracji, odczytasz za pomocą `GetProjectPropertiesAsync`.

Plik ma metadane elementu, takie jak `CopyToOutputDirectory`, i informuje, z którego projektu współdzielonego pochodzi. `SolutionConfigurations` rozwiązania mówią, którą konfigurację każdego projektu budują.

`ExternalFiles` wymienia pliki spoza folderu projektu, takie jak pliki połączone. Odwołanie do zestawu ma `ResolvedPath`, gdy plik zostaje znaleziony na podstawie ścieżki podpowiedzi lub obok projektu; zestaw platformy, który znajduje tylko kompilacja, go nie ma. Rozwiązanie i jego foldery mają swoje `Guid`, a `Properties` rozwiązania zawierają wpisy z jego sekcji `SolutionProperties` i `ExtensibilityGlobals`. Odwołanie do zestawu podaje swój `Type` (zestaw, biblioteka typów COM lub manifest natywny), a grupa wyjściowa podaje `Details` każdego pliku: czy jest to kluczowy wynik oraz jego ścieżkę poniżej folderu wyjściowego.

`PropertyPages` opisuje właściwości, które pokazałaby strona ustawień: każda strona ma kategorie i właściwości, a każda właściwość ma swój typ, wartości dopuszczane przez wyliczenie, informację, czy dotyczy każdej konfiguracji i czy jest przechowywana w pliku projektu, czy w pliku `.user`. Same wartości pochodzą z `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Strony są własne OpenDevelop (Aplikacja, Budowanie, Zdarzenia budowania, Podpisywanie, Debugowanie, Ścieżki odwołań) oraz te, które deklaruje zestaw SDK projektu, na przykład zestaw Razor SDK.

`GetProjectConfigurationAsync` oblicza projekt w innej konfiguracji, platformie lub platformie docelowej. Dla aktywnej przekaż `null`:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` informuje także, jak zapisana jest każda właściwość i który plik ją ustawia: plik projektu, jego plik `.user` czy plik importowany.

`QueryProjectsAsync` wykonuje zapytanie LINQ na projektach. `TrackProjectsAsync` wykonuje je ponownie, gdy zmieniają się projekty, pliki, odwołania lub właściwości, i informuje, gdy wynik jest inny.

## Zmiany {#change}

`UpdateAsync` przyjmuje partię zmian. Wszystkie są sprawdzane, zanim zostanie wprowadzona pierwsza z nich.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Partia może też:

- zmieniać nazwy i usuwać pliki, foldery i projekty;
- dodawać pliki spoza projektu jako łącza i ustawiać metadane elementów;
- dodawać i usuwać odwołania do projektów, projektów współdzielonych, zestawów, bibliotek typów COM i manifestów natywnych oraz określać, czy są kopiowane do danych wyjściowych;
- dodawać projekty, foldery rozwiązania i konfiguracje rozwiązania;
- dodawać i usuwać konfiguracje i platformy projektu;
- wybierać projekty startowe;
- dodawać, zmieniać nazwy, kopiować, zmieniać i usuwać profile uruchamiania.

`SetProperty` dotyczy każdej konfiguracji. `SetConfigurationProperty` zmienia jedną konfigurację lub platformę i pozostawia pozostałe bez zmian. Wartość jest zwykłym tekstem, chyba że przekażesz `isExpression: true`, co pozwala MSBuild rozwinąć `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Każda zmiana jest sprawdzana względem rozwiązania w stanie sprzed partii. Aby zmienić to, co dodaje pierwsza partia, użyj drugiej.

Pakiety są przywracane po partii, jeśli zmieniło się odwołanie do pakietu lub projektu.

## Budowanie i uruchamianie {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Przekaż `null` dla całego rozwiązania lub jego projektów startowych. `DebugAsync` uruchamia z debugerem. `RebuildAsync` i `CleanAsync` działają jak `BuildAsync`.

Te metody zgłaszają `InvalidOperationException`, gdy trwa budowanie lub sesja debugowania, oraz `UnauthorizedAccessException`, gdy użytkownik nie ufa folderowi.
