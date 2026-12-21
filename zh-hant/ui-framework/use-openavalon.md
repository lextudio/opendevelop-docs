# 使用 OpenAvalon 套件

OpenAvalon 將版本一致的預覽開發套件發行於 GitHub Packages。`OpenAvalon.Sdk` 與專案直接參照的 `OpenAvalon.*` 套件應使用同一版本。

## 加入套件來源 {#add-the-package-source}

1. 建立只有 `read:packages` 權限的 [GitHub 個人存取權杖（傳統）](https://github.com/settings/tokens)。
2. 把套件來源加入使用者層級的 NuGet 設定：

   ```bash
   dotnet nuget add source https://nuget.pkg.github.com/lextudio/index.json --name lextudio_github --username YOUR_GITHUB_NAME --password YOUR_TOKEN --store-password-in-clear-text
   ```

3. 在 [OpenAvalon.Sdk 套件頁面](https://github.com/orgs/lextudio/packages/nuget/package/OpenAvalon.Sdk)選擇版本。例如，以下專案使用第 188 次發行的套件：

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
> 上述命令會將權杖以可讀文字存放在使用者資料夾中。不要授予其他權限，也不要將權杖寫進提交到存放庫的 `NuGet.config`。

桌面、iOS、Android 和瀏覽器的範例請見 [OpenAvalon samples](https://github.com/lextudio/openavalon/tree/main/samples)。行動裝置和瀏覽器需要對應的工作負載與工具。

## 開啟 XAML 原始碼產生器 {#turn-on-the-xaml-source-generator}

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## 回報問題 {#report-a-problem}

請在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue；請見 [OpenAvalon](openavalon.md#report-a-problem)。
