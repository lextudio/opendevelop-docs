# プロジェクトの種類と言語

**[ファイル] > [新規作成] > [ソリューション]** は [新しいプロジェクト] ウィンドウを開きます。テンプレートは **[ツール] > [オプション] > [全般] > [.NET SDK]** で選んだ .NET SDK から取得するため、一覧はその SDK の `dotnet new list` が表示するものです。`dotnet new install` で追加したテンプレートも表示されます。

ウィンドウは 2 段階です。まずテンプレートを選び、次にプロジェクトの名前と設定を指定します。このページは、macOS の OpenDevelop 6.0 のウィンドウを説明しています。古いバージョンは 1 ページでした。

## 手順 1: テンプレートを選ぶ {#step-1-choose-a-template}

![検索を Console App に絞り込んだ [新しいプロジェクト] ウィンドウの最初の手順](../../manual/images/new-project.png)

各テンプレートは、アイコン、説明、`C# · F# · VB · Common · Console` のような言語とタグの行とともに一覧表示されます。一覧の下の行には、表示されているテンプレートの数が示されます。

- **検索ボックス。** `console` や `blazor` のように、名前、短い名前、説明、タグの一部を入力します。ボックスにはショートカット Ctrl+E が表示されていますが、試していません。`console` では、行に "1 of 238 template(s) match." と表示されました。IDE を別の言語で実行している場合、SDK にその言語があれば、SDK のテンプレートの名前はその言語になります。その場合、ボックスは英語の名前を見つけませんが、`console`、`classlib`、`xunit`、`webapi` のような短い名前は見つけます。
- **左側。** **[プロジェクトの種類]** は、一覧を **[コンソール]**、**[デスクトップ]**、**[Web]**、**[モバイル]**、**[ライブラリ]**、**[テスト]**、**[クラウドとサービス]**、**[AI]**、**[その他]** の 1 グループに絞り込みます。**[プラットフォーム]** は、**Windows**、**macOS**、**Linux**、**Android**、**iOS**、**Mac Catalyst**、**Browser**、**Tizen** 向けのテンプレートに絞り込みます。**[すべてのプロジェクトの種類]** はすべてを表示します。このページに使ったビルドでは 55 項目でした。プロジェクトを作成すると、上部の **[最近使用]** 項目に使ったテンプレートが一覧表示されます。ウィンドウは最後に選んだグループも記憶します。
- **言語ボックス。** 検索欄の横のボックスは言語で絞り込みます。初期値は **[すべての言語]** です。テスト ツールは開いた一覧を読めないため、どの選択肢があるかは確認できませんでした。

テンプレートを選択して **[次へ]** を選びます。

## 手順 2: プロジェクトを設定する {#step-2-set-up-the-project}

![Console App の [新しいプロジェクト] ウィンドウの 2 番目の手順](../../manual/images/new-project-configure.png)

タイトルには、テンプレートとその言語が示されます。たとえば "Configure your new project: Console App (C#)" です。

1. **[プロジェクト名]** を入力し、特に最初は **[場所]** を確認してください。**[ソリューション名]** は、変更しない限りプロジェクト名に従います。下部の **[作成先]** の行には、作成されるフォルダーが表示されます。
2. ソリューション ファイルを専用のフォルダーに置くには、**[ソリューション用のディレクトリを作成]** を選択したままにします。
3. **[言語]** には、`C# (.NET 10)` のように、テンプレートの言語と .NET のバージョンが表示されます。
4. 必要に応じて **[テンプレート オプション]** を設定します。テンプレート自体のオプションです。たとえば Console App では、**Framework**、**Target framework override**、**Language version**、**Skip restore**、**Do not use top-level statements**、**Enable native AOT publish** を指定できます。**[Additional template options (advanced)]** には、`dotnet new` の後に入力するのと同じ形式で、その他のオプションを指定できます。
5. **[作成]** を選びます。プロジェクト名が空の場合、ボタンは無効です。**[戻る]** は最初の手順に戻ります。

**[作成]** を選ぶと、OpenDevelop は `HelloWorld.slnx` とプロジェクト フォルダーを書き出しました。ソリューションを開く前に、フォルダーを信頼するかを尋ねました。[はじめてのプロジェクト](first-project.md#open-a-project-you-already-have)を参照してください。

## どの作業にどのテンプレート {#which-template-for-which-job}

| 作りたいもの | 探すテンプレート |
|---|---|
| コマンド ライン プログラム | **Console App** |
| コードを共有するライブラリ | **Class Library** |
| Windows デスクトップ アプリ | **WPF Application** または **Windows Forms App**。[UI フレームワーク](../ui-framework/README.md)を参照 |
| Windows、macOS、Linux 向けの WPF アプリ | **WPF Application (OpenAvalon)**。macOS で試し、ビルドでき、F5 で起動し、デザイナーで開きました |
| Web サイトやサービス | **ASP.NET Core** のテンプレート、**Blazor Web App**、**Web API**、**Worker Service** |
| テスト | **xUnit**、**MSTest**、**NUnit** のテスト プロジェクト。[単体テスト](unit-testing.md)を参照 |
| 携帯電話向けやクロスプラットフォームのアプリ | **.NET MAUI**、**Avalonia**、**Uno Platform** |

6.0.1 以降では、macOS と Linux において、Microsoft の WPF と Windows フォームのテンプレートは一覧の末尾に置かれ、**Windows のみ**と表示され、どこでも動作する OpenAvalon テンプレートの名前が示されます。そこでこのようなプロジェクトを作成すると、OpenDevelop は `EnableWindowsTargeting` を追加するかどうかを尋ねます。Windows 以外でプロジェクトをビルドするにはこれが必要です。**キャンセル**でウィンドウに戻ります。

WPF と Windows フォームのデザイナーは、[ビジュアル デザイナー](designers.md)で説明しています。
