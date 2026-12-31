# La solution et ses projets

`Extensibility.Workspaces()` lit la solution ouverte, la modifie, la génère et démarre ses projets. Tous les chemins sont des chemins complets.

## Lire {#read}

`GetSolutionAsync` renvoie une copie de la solution. Elle ne change pas quand la solution change.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Un projet a ses fichiers, dossiers, références, packages, profils de lancement et groupes de sortie. Sa configuration et sa plateforme sont celles qui sont actives. Lisez n'importe quelle propriété MSBuild, évaluée pour la configuration active, avec `GetProjectPropertiesAsync`.

Un fichier a ses métadonnées d'élément, telles que `CopyToOutputDirectory`, et indique de quel projet partagé il provient. Les `SolutionConfigurations` de la solution indiquent quelle configuration de chaque projet elles génèrent.

`ExternalFiles` répertorie les fichiers situés hors du dossier du projet, comme les fichiers liés. Une référence d'assembly a un `ResolvedPath` quand le fichier est trouvé à partir de son chemin d'indication ou à côté du projet ; un assembly du framework, que seule la génération trouve, n'en a pas. La solution et ses dossiers ont leur `Guid`, et les `Properties` de la solution contiennent les entrées de ses sections `SolutionProperties` et `ExtensibilityGlobals`. Une référence d'assembly indique son `Type` (un assembly, une bibliothèque de types COM ou un manifeste natif), et un groupe de sortie donne les `Details` de chaque fichier : s'il s'agit de la sortie principale, et son chemin sous le dossier de sortie.

`PropertyPages` décrit les propriétés qu'une page de paramètres afficherait : chaque page a des catégories et des propriétés, et chaque propriété a son type, les valeurs qu'autorise une énumération, le fait qu'elle s'applique ou non à toutes les configurations, et le fait qu'elle soit conservée dans le fichier projet ou dans le fichier `.user`. Les valeurs elles-mêmes proviennent de `GetProjectConfigurationAsync` :

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Les pages sont celles d'OpenDevelop (Application, Construire, Événements de construction, Signature, Débogage, Chemins de référence) et celles que déclare le SDK du projet, comme celles du SDK Razor.

`GetProjectConfigurationAsync` évalue un projet dans une autre configuration, plateforme ou version cible du framework. Passez `null` pour celle qui est active :

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` indique également comment chaque propriété est écrite et quel fichier la définit : le fichier projet, son fichier `.user` ou un fichier importé.

`QueryProjectsAsync` exécute une requête LINQ sur les projets. `TrackProjectsAsync` la réexécute quand des projets, des fichiers, des références ou des propriétés changent, et vous avertit quand le résultat diffère.

## Modifier {#change}

`UpdateAsync` prend un lot de modifications. Toutes sont vérifiées avant que la première ne soit effectuée.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Un lot peut aussi :

- renommer et supprimer des fichiers, des dossiers et des projets ;
- ajouter en tant que liens des fichiers extérieurs au projet et définir des métadonnées d'élément ;
- ajouter et supprimer des références à des projets, des projets partagés, des assemblys, des bibliothèques de types COM et des manifestes natifs, et indiquer s'ils sont copiés vers la sortie ;
- ajouter des projets, des dossiers de solution et des configurations de solution ;
- ajouter et supprimer les configurations et les plateformes d'un projet ;
- choisir les projets de démarrage ;
- ajouter, renommer, copier, modifier et supprimer des profils de lancement.

`SetProperty` s'applique à toutes les configurations. `SetConfigurationProperty` modifie une configuration ou une plateforme et laisse les autres en l'état. La valeur est du texte brut, sauf si vous passez `isExpression: true`, ce qui permet à MSBuild de développer `$(...)` :

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Chaque modification est vérifiée par rapport à la solution telle qu'elle était avant le lot. Utilisez un second lot pour modifier ce que le premier ajoute.

Les packages sont restaurés après le lot lorsqu'une référence de package ou de projet a changé.

## Générer et exécuter {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Passez `null` pour la solution entière ou ses projets de démarrage. `DebugAsync` démarre avec le débogueur. `RebuildAsync` et `CleanAsync` fonctionnent comme `BuildAsync`.

Ces méthodes lèvent `InvalidOperationException` quand une génération ou une session de débogage est en cours, et `UnauthorizedAccessException` quand l'utilisateur n'approuve pas le dossier.
