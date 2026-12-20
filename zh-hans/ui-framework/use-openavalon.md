# 使用 OpenAvalon 包

本页把 LibreWPF 或 LibreWinForms 项目从 nuget.org 上的包切换到 OpenAvalon 的包。为什么可能想这样做，见 [OpenAvalon](openavalon.md)。

## 添加包源 {#add-the-package-source}

这些包在 GitHub Packages 上，不在 nuget.org 上。即使是公共包，GitHub 也要求账号，所以需要一些设置：

1. 在 GitHub 上创建一个只带 `read:packages` 权限范围的[个人访问令牌（经典）](https://github.com/settings/tokens)（英文）。
2. 把包源添加到你用户账户的 NuGet 设置中：

   ```bash
   dotnet nuget add source https://nuget.pkg.github.com/lextudio/index.json --name lextudio_github --username YOUR_GITHUB_NAME --password YOUR_TOKEN --store-password-in-clear-text
   ```

3. 在[包页面](https://github.com/orgs/lextudio/packages/nuget/package/LibreWPF.Sdk)上找一个版本号。它比 nuget.org 上的版本号长，例如 `0.1.0-preview.69.136.1`。
4. 在项目文件的第一行使用该版本号。

> [!WARNING]
> 这会把令牌以可读文本的形式保存在你的用户文件夹中。不要给它其他权限范围，也绝不要把它写进存储库里的 `NuGet.config`。

所有包都要取自同一版本的 OpenAvalon。不要与 nuget.org 上的包混用。

要切换回去，把项目文件中的版本号改回 nuget.org 上的版本即可。

## 启用 XAML 源生成器 {#turn-on-the-xaml-source-generator}

源生成器是只有 OpenAvalon 才有的功能之一。在项目文件中添加：

```xml
<PropertyGroup>
  <UseLibreWpfXamlSourceGenerator>true</UseLibreWpfXamlSourceGenerator>
</PropertyGroup>
```

## 报告问题 {#report-a-problem}

请在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue；见 [OpenAvalon](openavalon.md#report-a-problem)。
