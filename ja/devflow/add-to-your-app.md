# アプリケーションに DevFlow を追加する

このページでは、[OpenAvalon](../ui-framework/openavalon.md) のプログラムにエージェントを追加し、呼び出します。使うプログラムは、[プログラムの移行](../ui-framework/migrating.md)の TipCalculator サンプルです。他の UI フレームワークでは、パッケージと 1 行のコードが異なります。このページの末尾を参照してください。

## パッケージを追加する {#add-the-package}

プロジェクトのフォルダーで実行します。

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

このページの作成時、このコマンドはバージョン 0.4.1 を追加しました。

## エージェントを起動する {#start-the-agent}

アプリケーションの起動時にエージェントを登録します。`App.xaml.cs` に次のように書きます。

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Wpf;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        this.AddWpfDevFlowAgent(new AgentOptions { Port = 9500 });
    }
}
```

`AgentOptions` は名前空間 `Microsoft.Maui.DevFlow.Agent.Core` にあります。この名前空間は、エージェント パッケージが上流の DevFlow プロジェクトから取り込んでいるものです。オプションを指定しない場合、エージェントはポート 9223 で待ち受けます。これはエージェントのソースにある既定値です。リリース ビルドにサーバーを含めたくない場合は、登録をデバッグ専用のコードに入れてください。

## 実行して問い合わせる {#run-it-and-ask}

プログラムをビルドして実行してから、別のシェルで次を実行します。

```bash
curl http://localhost:9500/api/v1/agent/status
```

応答は、フレームワーク、バージョン、ポート、機能を示す JSON ドキュメントです。このプログラムでは、`"framework": "wpf"`、`"port": 9500`、`"running": true` と返りました。

```bash
curl http://localhost:9500/api/v1/ui/tree
```

ツリーには、ウィンドウと、その下のコントロールが、`id`、`type`、テキスト、境界とともに一覧表示されます。このサンプルでは、`MainWindow` と、その中の `TextBlock`、`TextBox`、`Button` の各コントロールが表示されました。以後の要求では、コントロールの `id` を使います。

## 独自のアクションを公開する {#offer-your-own-actions}

**アクション**とは、`[DevFlowAction]` を付けた静的メソッドです。エージェントはそれを見つけて一覧に載せます。呼び出しが UI スレッドで実行されるように、`[DevFlowUIThread]` を付けたクラスに置きます。

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Core;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

[DevFlowUIThread]
public static class TipActions
{
    [DevFlowAction("tip.title", Description = "Returns the title of the main window")]
    public static string Title() => Application.Current.MainWindow.Title;

    [DevFlowAction("tip.rename", Description = "Sets the title of the main window")]
    public static string Rename(string title)
    {
        Application.Current.MainWindow.Title = title;
        return Application.Current.MainWindow.Title;
    }
}
```

`GET /api/v1/invoke/actions` は、アクションの一覧を、各パラメーターの型と必須かどうかとともに返します。本文 `{"args":["New title"]}` を指定した `POST /api/v1/invoke/actions/tip.rename` で、アクションを呼び出します。アクションを呼び出すには、毎回、先にリースが必要です。[HTTP API](http-api.md#lease) を参照してください。

## 画像を撮る {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

応答は、タイトル バーを含むメイン ウィンドウの PNG 画像です。

## 他の UI フレームワーク {#other-ui-frameworks}

OpenAvalon を使う Windows フォーム プログラムでは、パッケージ `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` を使います。エージェントは、`Program.cs` の `Main` メソッドで、アプリケーション コンテキストとともに起動します。

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

各パッケージの README に、そのフレームワーク向けの呼び出し方が載っています。Uno、MewUI、Jalium 向けのパッケージにも、同様の呼び出しがあります。

このページの内容は、バージョン 0.4.1 を使い、Apple シリコン搭載の macOS と .NET 11 で試しました。WPF プログラムではすべての手順を、Windows フォーム用の Notes サンプルでは状態、ツリー、画像の取得を確認しました。Windows、Linux、その他のフレームワークは試していません。
