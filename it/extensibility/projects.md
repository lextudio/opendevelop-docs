# La soluzione e i suoi progetti

`Extensibility.Workspaces()` legge la soluzione aperta, la modifica, la compila e ne avvia i progetti. Tutti i percorsi sono percorsi completi.

## Leggere {#read}

`GetSolutionAsync` restituisce una copia della soluzione. La copia non cambia quando cambia la soluzione.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Un progetto ha i suoi file, cartelle, riferimenti, pacchetti, profili di avvio e gruppi di output. La sua configurazione e la sua piattaforma sono quelle attive. Leggi qualsiasi proprietà di MSBuild, valutata per la configurazione attiva, con `GetProjectPropertiesAsync`.

Un file ha i metadati del proprio elemento, come `CopyToOutputDirectory`, e indica da quale progetto condiviso proviene. Le `SolutionConfigurations` della soluzione indicano quale configurazione di ciascun progetto compilano.

`ExternalFiles` elenca i file esterni alla cartella del progetto, come i file collegati. Un riferimento ad assembly ha `ResolvedPath` quando il file viene trovato dal suo percorso di suggerimento o accanto al progetto; un assembly del framework, che solo la compilazione trova, non lo ha. La soluzione e le sue cartelle hanno il proprio `Guid`, e le `Properties` della soluzione contengono le voci delle sue sezioni `SolutionProperties` ed `ExtensibilityGlobals`. Un riferimento ad assembly indica il proprio `Type` (un assembly, una libreria dei tipi COM o un manifesto nativo), e un gruppo di output fornisce i `Details` di ciascun file: se è l'output principale e il suo percorso sotto la cartella di output.

`PropertyPages` descrive le proprietà che una pagina di impostazioni mostrerebbe: ogni pagina ha categorie e proprietà, e ogni proprietà ha il suo tipo, i valori consentiti da un'enumerazione, se vale per ogni configurazione e se è conservata nel file di progetto o nel file `.user`. I valori veri e propri provengono da `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Le pagine sono quelle di OpenDevelop (Applicazione, Compilazione, Eventi di compilazione, Firma, Debug, Percorsi dei riferimenti) e quelle dichiarate dall'SDK del progetto, come quelle dell'SDK Razor.

`GetProjectConfigurationAsync` valuta un progetto in un'altra configurazione, piattaforma o framework di destinazione. Passa `null` per quello attivo:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` indica anche come è scritta ciascuna proprietà e quale file la imposta: il file di progetto, il suo file `.user` o un file importato.

`QueryProjectsAsync` esegue una query LINQ sui progetti. `TrackProjectsAsync` la riesegue quando cambiano progetti, file, riferimenti o proprietà, e ti avvisa quando il risultato è diverso.

## Modificare {#change}

`UpdateAsync` accetta un batch di modifiche. Vengono tutte controllate prima che venga apportata la prima.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Un batch può anche:

- rinominare e rimuovere file, cartelle e progetti;
- aggiungere file esterni al progetto come collegamenti e impostare i metadati degli elementi;
- aggiungere e rimuovere riferimenti a progetti, progetti condivisi, assembly, librerie dei tipi COM e manifesti nativi, e indicare se vengono copiati nell'output;
- aggiungere progetti, cartelle soluzione e configurazioni della soluzione;
- aggiungere e rimuovere le configurazioni e le piattaforme di un progetto;
- scegliere i progetti di avvio;
- aggiungere, rinominare, copiare, modificare e rimuovere profili di avvio.

`SetProperty` vale per ogni configurazione. `SetConfigurationProperty` modifica una sola configurazione o piattaforma e lascia le altre invariate. Il valore è testo normale a meno che tu non passi `isExpression: true`, che permette a MSBuild di espandere `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Ogni modifica viene controllata rispetto alla soluzione com'era prima del batch. Usa un secondo batch per modificare ciò che il primo aggiunge.

I pacchetti vengono ripristinati dopo il batch quando è cambiato un riferimento a un pacchetto o a un progetto.

## Compilare ed eseguire {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Passa `null` per l'intera soluzione o i suoi progetti di avvio. `DebugAsync` avvia con il debugger. `RebuildAsync` e `CleanAsync` funzionano come `BuildAsync`.

Questi metodi generano `InvalidOperationException` quando è in corso una compilazione o una sessione di debug, e `UnauthorizedAccessException` quando l'utente non considera attendibile la cartella.
