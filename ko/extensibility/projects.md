# 솔루션과 프로젝트

`Extensibility.Workspaces()`는 열려 있는 솔루션을 읽고, 변경하고, 빌드하고, 프로젝트를 시작합니다. 모든 경로는 전체 경로입니다.

## 읽기 {#read}

`GetSolutionAsync`는 솔루션의 복사본을 반환합니다. 솔루션이 바뀌어도 복사본은 바뀌지 않습니다.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

프로젝트에는 파일, 폴더, 참조, 패키지, 시작 프로필, 출력 그룹이 있습니다. 구성과 플랫폼은 활성화된 것입니다. 활성 구성에 대해 평가된 MSBuild 속성은 `GetProjectPropertiesAsync`로 읽습니다.

파일에는 `CopyToOutputDirectory` 같은 항목 메타데이터가 있으며, 어느 공유 프로젝트에서 왔는지도 알려 줍니다. 솔루션의 `SolutionConfigurations`는 각 프로젝트의 어느 구성을 빌드하는지 알려 줍니다.

`ExternalFiles`는 연결된 파일처럼 프로젝트 폴더 밖에 있는 파일을 나열합니다. 어셈블리 참조는 힌트 경로나 프로젝트 옆에서 파일을 찾으면 `ResolvedPath`를 가집니다. 빌드만 찾을 수 있는 프레임워크 어셈블리는 그렇지 않습니다. 솔루션과 솔루션 폴더에는 `Guid`가 있고, 솔루션의 `Properties`는 `SolutionProperties`와 `ExtensibilityGlobals` 섹션의 항목을 담습니다. 어셈블리 참조는 `Type`(어셈블리, COM 형식 라이브러리 또는 네이티브 매니페스트)을 알려 주고, 출력 그룹은 각 파일의 `Details`(주 출력인지 여부와 출력 폴더 아래의 경로)를 제공합니다.

`PropertyPages`는 설정 페이지에 표시될 속성을 설명합니다. 페이지마다 범주와 속성이 있고, 속성마다 형식, 열거형이 허용하는 값, 모든 구성에 적용되는지, 프로젝트 파일과 `.user` 파일 중 어디에 저장되는지가 있습니다. 값 자체는 `GetProjectConfigurationAsync`에서 가져옵니다.

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

페이지는 OpenDevelop 자체의 것(애플리케이션, 빌드, 빌드 이벤트, 서명, 디버그, 참조 경로)과 Razor SDK 같은 프로젝트의 SDK가 선언한 것입니다.

`GetProjectConfigurationAsync`는 다른 구성, 플랫폼 또는 대상 프레임워크에서 프로젝트를 평가합니다. 활성 항목을 사용하려면 `null`을 전달합니다.

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails`는 각 속성이 어떻게 작성되었고 어느 파일에서 설정되는지(프로젝트 파일, `.user` 파일 또는 가져온 파일)도 알려 줍니다.

`QueryProjectsAsync`는 프로젝트에 대해 LINQ 쿼리를 실행합니다. `TrackProjectsAsync`는 프로젝트, 파일, 참조, 속성이 바뀌면 쿼리를 다시 실행하고 결과가 달라지면 알려 줍니다.

## 변경 {#change}

`UpdateAsync`는 변경 사항의 배치를 받습니다. 첫 번째 변경을 하기 전에 모든 변경을 검사합니다.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

배치로는 다음도 할 수 있습니다.

- 파일, 폴더, 프로젝트의 이름 변경 및 제거
- 프로젝트 밖의 파일을 링크로 추가하고 항목 메타데이터 설정
- 프로젝트, 공유 프로젝트, 어셈블리, COM 형식 라이브러리, 네이티브 매니페스트에 대한 참조를 추가 및 제거하고, 출력으로 복사할지 지정
- 프로젝트, 솔루션 폴더, 솔루션 구성 추가
- 프로젝트의 구성과 플랫폼 추가 및 제거
- 시작 프로젝트 선택
- 시작 프로필 추가, 이름 변경, 복사, 수정, 제거

`SetProperty`는 모든 구성에 적용됩니다. `SetConfigurationProperty`는 한 구성이나 플랫폼만 변경하고 나머지는 그대로 둡니다. `isExpression: true`를 전달하지 않으면 값은 일반 텍스트이며, 전달하면 MSBuild가 `$(...)`를 확장합니다.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

각 변경은 배치 이전의 솔루션을 기준으로 검사합니다. 첫 번째 배치가 추가한 것을 변경하려면 두 번째 배치를 사용하세요.

패키지나 프로젝트 참조가 바뀌면 배치 후에 패키지를 복원합니다.

## 빌드 및 실행 {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

솔루션 전체 또는 시작 프로젝트를 대상으로 하려면 `null`을 전달합니다. `DebugAsync`는 디버거와 함께 시작합니다. `RebuildAsync`와 `CleanAsync`는 `BuildAsync`처럼 작동합니다.

이 메서드들은 빌드나 디버그 세션이 실행 중이면 `InvalidOperationException`을, 사용자가 폴더를 신뢰하지 않으면 `UnauthorizedAccessException`을 던집니다.
