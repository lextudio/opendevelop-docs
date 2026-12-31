# 1 つのソリューションに複数のプロジェクト

実際のプログラムは、多くの場合、アプリとそれが使うクラス ライブラリのように、複数のプロジェクトで構成されます。このページでは、まさにそれを作って実行します。**[プロジェクト]** パッドのその他のコマンドは、[プロジェクトとソリューション](projects.md)を参照してください。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Work with several projects](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## アプリから始める {#start-with-the-app}

[はじめてのプロジェクト](first-project.md)と同じように、`App` という名前の **Console App** を作成します。そのソリューションは `App.slnx` です。

## クラス ライブラリを追加する {#add-a-class-library}

**[プロジェクト]** パッドでソリューションを右クリックし、**[追加] > [新しいプロジェクト...]** を選んで 2 つ目のプロジェクトを追加します。たとえば `Lib` という名前の **Class Library** です。**[追加] > [既存のプロジェクト...]** は、ディスク上にあるプロジェクトを追加します。このページでは、ライブラリは IDE の外で作成して `App.slnx` に追加しました。**[新しいプロジェクト]** の手順は実行していません。

ライブラリにクラスを追加します。

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

ライブラリは、アプリと同じか、それより古い .NET のバージョンをターゲットにする必要があります。新しいバージョンをターゲットにすると、`NU1201: Project Lib is not compatible with net10.0` でビルドが停止します。ライブラリのプロジェクト ファイルの `TargetFramework` をアプリのバージョンに変更してください。コンソール アプリのテンプレートは、ランタイムがインストールされていれば .NET 10 を提示し、Class Library テンプレートは .NET 11 を提示することがあるため、確認してください。

## 参照を追加する {#add-the-reference}

1. プロジェクト `App` を右クリックして **[参照の追加]** を選ぶか、選択して **[プロジェクト] > [参照の追加]** を選びます。
2. **Add Reference - App** ウィンドウの **[プロジェクト]** タブには、ソリューションのその他のプロジェクトが一覧表示されます。`Lib` のチェック ボックスを選択します。
3. **[追加]** を選びます。

`App.csproj` に `<ProjectReference Include="../Lib/Lib.csproj" />` の行が追加されます。**[参照]** タブは、代わりにディスク上のアセンブリを追加します。ソリューションに他のプロジェクトがない場合は、**[プロジェクト]** タブにその旨が表示されます。

## 使って実行する {#use-it-and-run}

`Program.cs` のコードを置き換えます。

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

**[ビルド] > [ソリューションのビルド]** を選びます。`App` が参照するため、ビルドは最初に `Lib`、次に `App` を作ります。**[デバッグ] > [デバッグなしで実行]** で `App` を実行します。プログラムは `Hello, OpenDevelop!` と出力します。

## 起動するプロジェクト {#which-project-starts}

実行とデバッグは、スタートアップ プロジェクト (ここでは `App`) を起動します。ライブラリは起動できません。スタートアップ プロジェクトを変更する、または複数のプログラムを同時に起動するには、[スタートアップ プロジェクト](projects.md#the-startup-project)を参照してください。
