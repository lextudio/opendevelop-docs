# Soluția și proiectele ei

`Extensibility.Workspaces()` citește soluția deschisă, o modifică, o compilează și îi pornește proiectele. Toate căile sunt căi complete.

## Citiți {#read}

`GetSolutionAsync` returnează o copie a soluției. Ea nu se schimbă când se schimbă soluția.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Un proiect are fișierele, folderele, referințele, pachetele, profilurile de lansare și grupurile de ieșire. Configurația și platforma lui sunt cele active. Citiți orice proprietate MSBuild, evaluată pentru configurația activă, cu `GetProjectPropertiesAsync`.

Un fișier are metadatele sale de element, cum ar fi `CopyToOutputDirectory`, și spune din ce proiect partajat provine. `SolutionConfigurations` ale soluției spun ce configurație a fiecărui proiect compilează.

`ExternalFiles` listează fișierele din afara folderului proiectului, cum ar fi fișierele legate. O referință de ansamblu are `ResolvedPath` când fișierul este găsit din calea indicată sau lângă proiect; un ansamblu de framework, pe care îl găsește numai compilarea, nu are. Soluția și folderele ei au `Guid`-ul lor, iar `Properties` ale soluției conțin intrările din secțiunile sale `SolutionProperties` și `ExtensibilityGlobals`. O referință de ansamblu își spune `Type`-ul (un ansamblu, o bibliotecă de tipuri COM sau un manifest nativ), iar un grup de ieșire dă `Details` pentru fiecare fișier: dacă este ieșirea principală și calea lui sub folderul de ieșire.

`PropertyPages` descrie proprietățile pe care le-ar arăta o pagină de setări: fiecare pagină are categorii și proprietăți, iar fiecare proprietate are tipul ei, valorile pe care le permite o enumerare, dacă se aplică fiecărei configurații și dacă este păstrată în fișierul de proiect sau în fișierul `.user`. Valorile în sine provin din `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Paginile sunt cele proprii ale OpenDevelop (Aplicație, Compilare, Evenimente de compilare, Semnare, Depanare, Căi de referință) și cele pe care le declară SDK-ul proiectului, cum ar fi cele ale SDK-ului Razor.

`GetProjectConfigurationAsync` evaluează un proiect în altă configurație, platformă sau framework țintă. Transmiteți `null` pentru cea activă:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` spune și cum este scrisă fiecare proprietate și ce fișier o setează: fișierul de proiect, fișierul lui `.user` sau unul importat.

`QueryProjectsAsync` rulează o interogare LINQ asupra proiectelor. `TrackProjectsAsync` o rulează din nou când se schimbă proiecte, fișiere, referințe sau proprietăți și vă anunță când rezultatul este diferit.

## Modificați {#change}

`UpdateAsync` primește un lot de modificări. Toate sunt verificate înainte de a se face prima.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Un lot poate, de asemenea:

- să redenumească și să elimine fișiere, foldere și proiecte;
- să adauge fișiere din afara proiectului ca legături și să seteze metadate de element;
- să adauge și să elimine referințe la proiecte, proiecte partajate, ansambluri, biblioteci de tipuri COM și manifeste native și să spună dacă sunt copiate în ieșire;
- să adauge proiecte, foldere de soluție și configurații de soluție;
- să adauge și să elimine configurațiile și platformele unui proiect;
- să aleagă proiectele de pornire;
- să adauge, să redenumească, să copieze, să modifice și să elimine profiluri de lansare.

`SetProperty` se aplică fiecărei configurații. `SetConfigurationProperty` modifică o singură configurație sau platformă și le lasă pe celelalte așa cum sunt. Valoarea este text simplu, cu excepția cazului în care transmiteți `isExpression: true`, ceea ce permite MSBuild să expandeze `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Fiecare modificare este verificată față de soluția așa cum era înaintea lotului. Folosiți un al doilea lot pentru a modifica ceea ce adaugă primul.

Pachetele sunt restaurate după lot când s-a schimbat o referință de pachet sau de proiect.

## Compilați și rulați {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Transmiteți `null` pentru întreaga soluție sau pentru proiectele ei de pornire. `DebugAsync` pornește cu depanatorul. `RebuildAsync` și `CleanAsync` funcționează ca `BuildAsync`.

Aceste metode aruncă `InvalidOperationException` când rulează o compilare sau o sesiune de depanare și `UnauthorizedAccessException` când utilizatorul nu are încredere în folder.
