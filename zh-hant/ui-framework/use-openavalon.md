# 使用 OpenAvalon 套件

本頁把 LibreWPF 或 LibreWinForms 專案從 nuget.org 上的套件切換到 OpenAvalon 的套件。為什麼你可能想這麼做，請見 [OpenAvalon](openavalon.md)。

## 加入套件來源 {#add-the-package-source}

套件在 GitHub Packages 上，不在 nuget.org 上。即使是公開套件，GitHub 也要求帳戶，所以需要做一些設定：

1. 在 GitHub 上建立只有 `read:packages` 範圍的 [personal access token (classic)](https://github.com/settings/tokens)（英文）。
2. 把套件來源加到你使用者帳戶的 NuGet 設定中：

   ```bash
   dotnet nuget add source https://nuget.pkg.github.com/lextudio/index.json --name lextudio_github --username YOUR_GITHUB_NAME --password YOUR_TOKEN --store-password-in-clear-text
   ```

3. 在[套件頁面](https://github.com/orgs/lextudio/packages/nuget/package/LibreWPF.Sdk)（英文）上找一個版本。它比 nuget.org 上的版本號長，例如 `0.1.0-preview.69.136.1`。
4. 在專案檔的第一行使用該版本。

> [!WARNING]
> 這會把權杖以可讀文字存放在你的使用者資料夾中。不要給它其他範圍，也絕不要把它寫進存放庫中的 `NuGet.config`。

所有套件都要取自同一個 OpenAvalon 版本。不要與 nuget.org 上的套件混用。

要換回去，把 nuget.org 上的版本重新寫進專案檔即可。

## 開啟 XAML 原始碼產生器 {#turn-on-the-xaml-source-generator}

原始碼產生器是只有 OpenAvalon 才有的功能之一。在專案檔中加入：

```xml
<PropertyGroup>
  <UseLibreWpfXamlSourceGenerator>true</UseLibreWpfXamlSourceGenerator>
</PropertyGroup>
```

## 回報問題 {#report-a-problem}

請在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose)（英文）開 issue；請見 [OpenAvalon](openavalon.md#report-a-problem)。
