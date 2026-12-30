# 使用 OpenAvalon 包

OpenAvalon 在 [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242) 发布版本配套的预览包。`OpenAvalon.Sdk` 与项目直接引用的 `OpenAvalon.*` 包应使用同一版本。

## 配置包源 {#add-the-package-source}

请在 NuGet 配置中启用 nuget.org；标准 .NET 安装通常已默认启用。使用公开包不需要 GitHub 令牌。在 [OpenAvalon.Sdk 包页面](https://www.nuget.org/packages/OpenAvalon.Sdk)选择版本，例如：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

桌面、iOS、Android 和浏览器的示例见 [OpenAvalon samples](https://github.com/lextudio/openavalon/tree/main/samples)。移动端和浏览器需要对应的工作负载和工具。

## 启用 XAML 源生成器 {#turn-on-the-xaml-source-generator}

要用 OpenAvalon 源生成器编译 XAML，请添加：

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## 报告问题 {#report-a-problem}

请在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue；见 [OpenAvalon](openavalon.md#report-a-problem)。
