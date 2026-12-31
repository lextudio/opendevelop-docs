# ソリューションとそのプロジェクト

`Extensibility.Workspaces()` は、開いているソリューションを読み取り、変更し、ビルドし、そのプロジェクトを起動します。パスはすべて完全パスです。

## 読み取る {#read}

`GetSolutionAsync` はソリューションのコピーを返します。ソリューションが変わっても、コピーは変化しません。

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

プロジェクトには、ファイル、フォルダー、参照、パッケージ、起動プロファイル、出力グループがあります。構成とプラットフォームはアクティブなものです。アクティブな構成で評価した任意の MSBuild プロパティは、`GetProjectPropertiesAsync` で読み取ります。

ファイルには、`CopyToOutputDirectory` などの項目メタデータがあり、どの共有プロジェクトに由来するかもわかります。ソリューションの `SolutionConfigurations` は、各プロジェクトのどの構成をビルドするかを示します。

`ExternalFiles` は、リンク ファイルなど、プロジェクトのフォルダーの外にあるファイルを一覧します。アセンブリ参照は、ヒント パスまたはプロジェクトの隣でファイルが見つかった場合に `ResolvedPath` を持ちます。ビルドだけが見つけるフレームワーク アセンブリは持ちません。ソリューションとそのフォルダーには `Guid` があり、ソリューションの `Properties` には `SolutionProperties` と `ExtensibilityGlobals` セクションのエントリが含まれます。アセンブリ参照は `Type` (アセンブリ、COM タイプ ライブラリ、ネイティブ マニフェスト) を示し、出力グループは各ファイルの `Details` (キー出力かどうかと、出力フォルダーからの相対パス) を示します。

`PropertyPages` は、設定ページに表示されるプロパティを記述します。各ページにはカテゴリとプロパティがあり、各プロパティには型、列挙で許される値、すべての構成に適用されるか、プロジェクト ファイルと `.user` ファイルのどちらに保存されるかが含まれます。値そのものは `GetProjectConfigurationAsync` から取得します。

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

ページは、OpenDevelop 独自のもの (アプリケーション、ビルド、ビルド イベント、署名、デバッグ、参照パス) と、Razor SDK などプロジェクトの SDK が宣言するものです。

`GetProjectConfigurationAsync` は、別の構成、プラットフォーム、ターゲット フレームワークでプロジェクトを評価します。アクティブなものを使う場合は `null` を渡します。

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` は、各プロパティがどう書かれているか、どのファイルが設定しているか (プロジェクト ファイル、その `.user` ファイル、インポートされたファイル) も示します。

`QueryProjectsAsync` は、プロジェクトに対して LINQ クエリを実行します。`TrackProjectsAsync` は、プロジェクト、ファイル、参照、プロパティが変わるとクエリを再実行し、結果が変わったことを通知します。

## 変更する {#change}

`UpdateAsync` は変更のバッチを受け取ります。最初の変更を行う前に、すべての変更がチェックされます。

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

バッチでは、次のこともできます。

- ファイル、フォルダー、プロジェクトの名前を変更し、削除する
- プロジェクトの外のファイルをリンクとして追加し、項目メタデータを設定する
- プロジェクト、共有プロジェクト、アセンブリ、COM タイプ ライブラリ、ネイティブ マニフェストへの参照を追加、削除し、出力にコピーするかどうかを指定する
- プロジェクト、ソリューション フォルダー、ソリューション構成を追加する
- プロジェクトの構成とプラットフォームを追加、削除する
- スタートアップ プロジェクトを選択する
- 起動プロファイルを追加、名前変更、コピー、変更、削除する

`SetProperty` はすべての構成に適用されます。`SetConfigurationProperty` は 1 つの構成またはプラットフォームを変更し、他はそのままにします。`isExpression: true` を渡さない限り、値はプレーン テキストです。これを渡すと、MSBuild が `$(...)` を展開します。

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

各変更は、バッチの前の状態のソリューションに対してチェックされます。最初のバッチで追加したものを変更するには、2 つ目のバッチを使います。

パッケージ参照またはプロジェクト参照が変わった場合は、バッチの後でパッケージが復元されます。

## ビルドと実行 {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

ソリューション全体、またはそのスタートアップ プロジェクトを対象にするには `null` を渡します。`DebugAsync` はデバッガーで起動します。`RebuildAsync` と `CleanAsync` は `BuildAsync` と同じように動作します。

これらのメソッドは、ビルドやデバッグ セッションの実行中には `InvalidOperationException` を、ユーザーがフォルダーを信頼していない場合には `UnauthorizedAccessException` をスローします。
