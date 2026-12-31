# .NET ランタイムと .NET SDK

OpenDevelop は、.NET を 2 つの別々の役割で使います。このページでは、問題がどちらのインストールから来ているかがわかるように、その役割を説明します。SDK の選び方は、[OpenDevelop のインストール](installation.md#choose-the-net-sdk)を参照してください。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## ランタイムは IDE を動かす {#the-runtime-runs-the-ide}

OpenDevelop 自体が .NET のプログラムです。.NET 11 ランタイムが必要で、起動時にそのランタイムを選びます。この選択は IDE の動作にのみ影響します。プロジェクトのビルド方法は決まりません。

## SDK はプロジェクトをビルドする {#the-sdk-builds-your-projects}

復元、ビルド、実行、デバッグ、テストには、**[ツール] > [オプション] > [全般] > [.NET SDK]** で選んだ SDK を使います。何も選んでいない場合、OpenDevelop は起動に使った .NET インストールの SDK を使います。

ビルドが失敗しても、OpenDevelop は別の SDK を探しに行きません。プロジェクトに新しい SDK が必要な場合は、オプションで選んでください。選択できるのはそこだけです。`DOTNET_ROOT` などの環境変数もこれを上書きしません。

## 2 つを分ける理由 {#why-the-two-are-kept-apart}

1 回のビルドは、最初から最後まで 1 つの SDK を使います。1 回のビルドに 2 つのインストールの部品が混ざると、`MSB4018` や `MSB4216` のように、原因とはかけ離れたエラーで MSBuild が失敗することがあります。ビルドを選んだ SDK に限定すればこれを避けられ、OpenDevelop のビルドは同じ SDK の `dotnet build` と同じように動作します。
