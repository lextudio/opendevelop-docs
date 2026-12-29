# 使用 OpenAvalon 套件

OpenAvalon 在 [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.227) 發行版本一致的預覽套件。`OpenAvalon.Sdk` 與專案直接參照的 `OpenAvalon.*` 套件應使用同一版本。

## 設定套件來源 {#add-the-package-source}

請在 NuGet 設定中啟用 nuget.org；標準 .NET 安裝通常已預設啟用。使用公開套件不需要 GitHub 權杖。在 [OpenAvalon.Sdk 套件頁面](https://www.nuget.org/packages/OpenAvalon.Sdk)選擇版本，例如：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.227">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

桌面、iOS、Android 和瀏覽器的範例請見 [OpenAvalon samples](https://github.com/lextudio/openavalon/tree/main/samples)。行動裝置和瀏覽器需要對應的工作負載與工具。

## 開啟 XAML 原始碼產生器 {#turn-on-the-xaml-source-generator}

若要用 OpenAvalon 原始碼產生器編譯 XAML，請加入：

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## 回報問題 {#report-a-problem}

請在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue；請見 [OpenAvalon](openavalon.md#report-a-problem)。
