# OpenAvalon 패키지 사용

OpenAvalon은 [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242)에 버전이 맞춰진 미리 보기 패키지를 게시합니다. `OpenAvalon.Sdk`와 직접 참조하는 `OpenAvalon.*` 패키지에는 같은 버전을 사용하세요.

## 패키지 소스 구성 {#add-the-package-source}

NuGet 구성에서 nuget.org를 사용하도록 설정합니다. 표준 .NET 설치에서는 기본적으로 사용하도록 설정되어 있습니다. 공개 패키지에는 GitHub 토큰이 필요 없습니다. [OpenAvalon.Sdk 패키지 페이지](https://www.nuget.org/packages/OpenAvalon.Sdk)에서 버전을 선택합니다. 예:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

데스크톱, iOS, Android, 브라우저를 대상으로 하는 예제는 [OpenAvalon 샘플](https://github.com/lextudio/openavalon/tree/main/samples)을 참조하세요. 모바일과 브라우저 대상에는 플랫폼 워크로드와 추가 도구가 필요합니다.

## XAML 소스 생성기 켜기 {#turn-on-the-xaml-source-generator}

OpenAvalon 소스 생성기로 XAML을 컴파일하려면 다음을 추가합니다.

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## 문제 보고 {#report-a-problem}

[OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose)에 이슈를 여세요. [OpenAvalon](openavalon.md#report-a-problem)을 참조하세요.
