# 使用 OpenAvalon 包

OpenAvalon 将版本配套的预览开发包发布在 GitHub Packages。`OpenAvalon.Sdk` 与项目直接引用的 `OpenAvalon.*` 包应使用同一版本。

## 添加包源 {#add-the-package-source}

1. 创建一个只带 `read:packages` 权限的 [GitHub 个人访问令牌（经典）](https://github.com/settings/tokens)。
2. 把包源添加到用户级 NuGet 设置：

   ```bash
   dotnet nuget add source https://nuget.pkg.github.com/lextudio/index.json --name lextudio_github --username YOUR_GITHUB_NAME --password YOUR_TOKEN --store-password-in-clear-text
   ```

3. 在 [OpenAvalon.Sdk 包页面](https://github.com/orgs/lextudio/packages/nuget/package/OpenAvalon.Sdk)选择版本。例如，以下项目使用第 188 次发布的包：

   ```xml
   <Project Sdk="OpenAvalon.Sdk/12.0.0-preview.188">
     <PropertyGroup>
       <OutputType>WinExe</OutputType>
       <TargetFramework>net10.0</TargetFramework>
       <UseWPF>true</UseWPF>
     </PropertyGroup>
   </Project>
   ```

> [!WARNING]
> 上述命令会把令牌以可读文本保存在用户文件夹中。不要授予其他权限，也不要把令牌写进提交到存储库的 `NuGet.config`。

桌面、iOS、Android 和浏览器的示例见 [OpenAvalon samples](https://github.com/lextudio/openavalon/tree/main/samples)。移动端和浏览器需要对应的工作负载和工具。

## 启用 XAML 源生成器 {#turn-on-the-xaml-source-generator}

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## 报告问题 {#report-a-problem}

请在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue；见 [OpenAvalon](openavalon.md#report-a-problem)。
