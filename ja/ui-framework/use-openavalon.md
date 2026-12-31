# OpenAvalon パッケージを使う

OpenAvalon は、バージョンを揃えたプレビュー パッケージを [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242) で公開しています。`OpenAvalon.Sdk` と、直接参照する `OpenAvalon.*` パッケージは、同じバージョンを使ってください。

## パッケージ ソースを設定する {#add-the-package-source}

NuGet の構成で nuget.org を有効にします。標準の .NET インストールでは既定で有効です。公開パッケージに GitHub トークンは不要です。[OpenAvalon.Sdk のパッケージ ページ](https://www.nuget.org/packages/OpenAvalon.Sdk)からバージョンを選びます。たとえば次のようにします。

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

デスクトップ、iOS、Android、ブラウザーを対象とする例は、[OpenAvalon のサンプル](https://github.com/lextudio/openavalon/tree/main/samples)を参照してください。モバイルとブラウザーのターゲットには、プラットフォームのワークロードと追加のツールが必要です。

## XAML ソース ジェネレーターを有効にする {#turn-on-the-xaml-source-generator}

OpenAvalon のソース ジェネレーターで XAML をコンパイルするには、次を追加します。

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## 問題を報告する {#report-a-problem}

[OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) で issue を作成してください。[OpenAvalon](openavalon.md#report-a-problem) を参照してください。
