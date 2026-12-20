# 方案與其中的專案

`Extensibility.Workspaces()` 讀取已開啟的方案、變更它、建置它並啟動其中的專案。所有路徑都是完整路徑。

## 讀取 {#read}

`GetSolutionAsync` 回傳方案的副本。方案改變時，它不會跟著改變。

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

專案有它的檔案、資料夾、參考、套件、啟動設定檔和輸出群組。它的組態和平台是目前使用中的。用 `GetProjectPropertiesAsync` 可以讀取任何 MSBuild 屬性，並以使用中的組態求值。

檔案有它的項目中繼資料（例如 `CopyToOutputDirectory`），並說明它來自哪個共用專案。方案的 `SolutionConfigurations` 說明各方案組態建置每個專案的哪個組態。

`ExternalFiles` 列出專案資料夾之外的檔案，例如連結檔案。當組件參考的檔案能從提示路徑或在專案旁找到時，會有 `ResolvedPath`；只有建置流程找得到的架構組件則沒有。方案及其資料夾有自己的 `Guid`，方案的 `Properties` 保存其 `SolutionProperties` 和 `ExtensibilityGlobals` 區段的項目。組件參考說明它的 `Type`（組件、COM 型別程式庫或原生資訊清單），輸出群組則提供每個檔案的 `Details`：它是否為主要輸出，以及它在輸出資料夾下的路徑。

`PropertyPages` 描述設定頁面會顯示的屬性：每一頁有類別和屬性，每個屬性有型別、列舉允許的值、是否套用到每個組態，以及保存在專案檔還是 `.user` 檔案中。值本身來自 `GetProjectConfigurationAsync`：

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

這些頁面包括 OpenDevelop 自己的（應用程式、建置、建置事件、簽章、偵錯、參考路徑），以及專案的 SDK 所宣告的頁面，例如 Razor SDK 的頁面。

`GetProjectConfigurationAsync` 以另一個組態、平台或目標架構對專案求值。傳入 `null` 表示使用中的那個：

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` 也說明每個屬性是如何寫的、由哪個檔案設定：專案檔、它的 `.user` 檔案，或匯入的檔案。

`QueryProjectsAsync` 對專案執行 LINQ 查詢。`TrackProjectsAsync` 在專案、檔案、參考或屬性改變時重新執行查詢，並在結果不同時通知你。

## 變更 {#change}

`UpdateAsync` 接受一批變更。在進行第一個變更之前，會先檢查所有變更。

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

批次還可以：

- 重新命名和移除檔案、資料夾和專案；
- 以連結方式加入專案外的檔案，並設定項目中繼資料；
- 加入和移除對專案、共用專案、組件、COM 型別程式庫和原生資訊清單的參考，並指定是否複製到輸出；
- 加入專案、方案資料夾和方案組態；
- 加入和移除專案的組態與平台；
- 選擇啟始專案；
- 加入、重新命名、複製、變更和移除啟動設定檔。

`SetProperty` 套用到每個組態。`SetConfigurationProperty` 只變更一個組態或平台，其他保持原樣。除非傳入 `isExpression: true`（讓 MSBuild 展開 `$(...)`），否則值是純文字：

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

每個變更都是對照批次執行前的方案來檢查的。要變更第一個批次新增的東西，請使用第二個批次。

當套件或專案參考改變時，批次完成後會還原套件。

## 建置和執行 {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

傳入 `null` 表示整個方案或它的啟始專案。`DebugAsync` 會以偵錯工具啟動。`RebuildAsync` 和 `CleanAsync` 的運作方式與 `BuildAsync` 相同。

當建置或偵錯工作階段正在進行時，這些方法會擲回 `InvalidOperationException`；當使用者不信任該資料夾時，會擲回 `UnauthorizedAccessException`。
