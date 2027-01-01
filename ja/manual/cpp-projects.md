---
description: Windows の OpenDevelop で C++ と C++/CLI のプロジェクトを開いてビルドします。何をインストールする必要があるか、どう確認するか、エラー メッセージの意味を説明します。
---

# C++ プロジェクト

Windows では、**C++ Binding** アドインが C++ プロジェクト (`.vcxproj`) を開いてビルドします。このページでは、そのためにインストールするもの、OpenDevelop がそれをどう見つけるか、プロジェクトが読み込めない、またはビルドできない場合の原因の調べ方を説明します。

OpenDevelop 6.0.0 以降と[アドイン](extra-addins.md)が必要です。macOS と Linux では C++ プロジェクトを開けません。

## 必要なもの {#what-you-need}

| ソリューションに含まれるもの | Visual Studio Installer でインストールするもの |
|---|---|
| C#、Visual Basic、F# のプロジェクトのみ | なし。.NET SDK で十分です |
| C++ プロジェクト | **Desktop development with C++** ワークロード |
| C++/CLI プロジェクト (`/clr` でビルド) | 同じワークロードと、お使いのバージョンの C++ ビルド ツール向けの個別コンポーネント **C++/CLI support** |

Visual Studio にも、より小さい **Build Tools for Visual Studio** にも含まれています。OpenDevelop には付属しません。Microsoft は両方を[ダウンロード ページ](https://visualstudio.microsoft.com/downloads/)で提供しており、それぞれ独自の[ライセンス条項](https://visualstudio.microsoft.com/license-terms/)があります。Build Tools だけで十分です。C++/CLI ライブラリを使う .NET 11 の C# プロジェクトでも同様です。後で何かを追加するには、[Visual Studio の変更](https://learn.microsoft.com/visualstudio/install/modify-visual-studio)を参照してください。

次に **[ファイル] > [新規作成] > [ソリューション]** を選び、`C++` を検索します。テンプレートは **C++ Console Program**、**C++ Static Library**、**C++/CLI Class Library** です。新しいプロジェクトは、ソース ファイル `main.cpp` または `MyClass.cpp` を開いた状態で表示されます。

C と C++ のファイルの色付けは、アドインから提供されます。入力候補と入力中の問題表示には、個別コンポーネント **C++ Clang tools for Windows** か LLVM もインストールしてください。アドインはその言語サーバー `clangd` を使います。その後、OpenDevelop を再起動してください。`clangd` がないと、入力候補はなく、エラーはビルド後にのみ表示され、OpenDevelop はその理由を示しません。

## しくみ {#how-it-works}

`.vcxproj` ファイルは、C++ ビルド ツールにのみ含まれるルール ファイルをインポートします。それがないと、OpenDevelop はプロジェクトを読み込むことさえできません。ビルドを開始していないのにプロジェクトが開かないのは、そのためです。

| プロジェクト | ビルドするもの |
|---|---|
| C++ プロジェクト | C++ ビルド ツールの `MSBuild.exe` |
| 直接または間接に C++ プロジェクトを参照する .NET プロジェクト | 同じ `MSBuild.exe` (ビルドは C++ プロジェクトも読み込むため) |
| その他の .NET プロジェクト (同じソリューション内のものも含む) | **[ツール] > [オプション] > [.NET SDK]** で選んだ .NET SDK、または[選択した場合](installation.md#build-tools)は Visual Studio の MSBuild |

そのため、C++ プロジェクトを参照する C# プロジェクトは、オプションの .NET SDK でビルドされるとは限りません。同じ理由で、`dotnet build` は失敗します。

OpenDevelop は、Visual Studio Installer のプログラムである `vswhere` に、コンピューター上のインストールを問い合わせます。既定では、必要なものがすべてそろった最新のものを使います。リリース版はプレビュー版より優先されます。**[ツール] > [オプション] > [.NET SDK]** で、特定のインストールやフォルダーを選ぶこともできます。[Windows のビルド ツール](installation.md#build-tools)を参照してください。アドインは、OpenDevelop 6.0.1 以降でこの選択に従います。

## 原因を調べる {#find-the-fault}

次のチェックを、この順に行ってください。コマンドは PowerShell 用です。

### 1. インストールはあるか? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

すべてのインストールのフォルダーを一覧表示します。一覧が空の場合や `vswhere.exe` が存在しない場合は、Visual Studio Installer でインストールされたものがありません。別のコンピューターからコピーしたフォルダーは見つかりません。

### 2. C++ ビルド ツールはあるか? {#check-the-tools}

一覧のフォルダーを 1 行目に指定してください。

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

少なくとも 1 つのインストールで、3 つすべてが `True` になる必要があります。そうでない場合は、Visual Studio Installer で **Desktop development with C++** ワークロードを追加してください。

### 3. C++/CLI はあるか? {#check-cpp-cli}

`/clr` でビルドするプロジェクトの場合のみ:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

他のプラットフォームでは、`x64` の代わりに `x86` または `arm64` と書きます。パスには C++ ビルド ツールのバージョンが含まれます。複数のバージョンがある場合は、プロジェクトをビルドするバージョンにこのファイルが必要です。

### 4. OpenDevelop の外でプロジェクトはビルドできるか? {#build-outside}

同じプログラムで同じプロジェクトをビルドします。

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

2 行目は、C++ プロジェクトを参照する C# プロジェクト用です。

- **ここでも失敗する場合:** 原因はプロジェクトかインストールしたツールにあります。メッセージは他のツールと同じなので、検索できます。
- **ここでは成功し、OpenDevelop では失敗する場合:** **[出力]** パッドのテキストを添えて、[報告](https://github.com/lextudio/OpenDevelop/issues)してください。

### 5. 何かをインストールした後 {#after-an-installation}

ソリューションを閉じて、開き直してください。OpenDevelop がそれまでツールを見つけていなかった場合は、再び探すため、再起動は不要です。すでにインストールを見つけていた場合は、それを使い続けます。後でインストールした新しい Visual Studio を使うには、OpenDevelop を再起動するか、[オプションで選択](installation.md#build-tools)してください。

## メッセージ {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

プロジェクトは読み込まれませんでした。OpenDevelop は、C++ コンパイラ、そのルール ファイル、`MSBuild.exe` を備えたインストールを見つけられませんでした。

1. Visual Studio Installer で **Desktop development with C++** ワークロードをインストールします。
2. ソリューションを開き直します。
3. メッセージが再び表示される場合は、[1 つ目](#check-the-installation)と[2 つ目のチェック](#check-the-tools)を行ってください。

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

C++ ビルド ツールはありますが、ビルドするプラットフォーム用の `/clr` の部分がありません。

1. Visual Studio Installer で **[変更]**、次に **[個別のコンポーネント]** を選びます。
2. `C++/CLI` を検索し、お使いの C++ ビルド ツールのバージョン向けのサポートを選びます。
3. もう一度ビルドします。メッセージが再び表示される場合は、[3 つ目のチェック](#check-cpp-cli)を行ってください。パスのバージョンを確認してください。

### MSB4278 {#msb4278}

インポートされたファイルが存在せず、Visual Studio コンポーネントの一部と思われる、というメッセージです。.NET SDK が C++ プロジェクトを読み込もうとしました。C++ プロジェクト、またはそれを参照するプロジェクトに `dotnet build` を使うと表示されます。[4 つ目のチェック](#build-outside)のとおり、`MSBuild.exe` を使ってください。

OpenDevelop 自体に表示される場合は、6.0.0 以降であることを確認してください。

### NETSDK1145 {#netsdk1145}

.NET SDK のパックが欠けている、というメッセージです。C++ プロジェクトでは、通常の原因はプラットフォームです。指定がないと C++ プロジェクトは Win32 向けとみなされ、.NET SDK にはそのパックがありません。たとえば `-p:Platform=x64` のようにプラットフォームを指定してください。

OpenDevelop はプラットフォームを自分で指定します。OpenDevelop でこのメッセージが表示される場合や、プラットフォームを指定しても消えない場合は、別の原因を調べてください。Microsoft によると、C++/CLI プロジェクトで、Visual Studio に含まれるものより新しい .NET SDK が原因となることがよくあります。対処は [NETSDK1145 のページ](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145)にあります。

## できないこと {#limits}

- C++ プロジェクトは Windows でのみ動作します。
- 純粋な C++ プログラムは F5 でデバッグできません。Ctrl+F5 で実行してください。[C# プログラムの C++ ライブラリ](debugging.md#native-code)はデバッグできます。
- 新しい C++ ソリューションは、以前のバージョンで作成されたと示すタブを開くことがあります。アップグレードするものはありません。タブを閉じてください。
- C++/CLI はライブラリ向けです。.NET は C++/CLI のプログラムに対応していません。
- C# エディターは、C++/CLI ライブラリを一度ビルドした後で、その型を入力候補に表示します。

開発者は、Windows で、Visual Studio なしで Build Tools 2026 18.11 と .NET SDK 11.0.100 を使い、C++/CLI プロジェクトを参照する .NET 11 の C# プロジェクトを試しました。ビルドして実行でき、F5 で C# コードのブレークポイントに停止し、C# エディターはライブラリの型を入力候補に表示しました。古いバージョンは試していません。また、コンソール プログラムと静的ライブラリを Debug と Release でビルドし、プログラムを実行し、**エラー一覧**のコンパイラ エラーをダブルクリックしました。リリース `v6.0.0-rc12` のアドインでは、`clangd` のないコンピューターでコンソール プログラムをビルドし、色付けと**エラー一覧**が動作しました。`clangd` 自体を含め、このページの残りの内容はアドインのソースによるもので、私自身は試していません。
