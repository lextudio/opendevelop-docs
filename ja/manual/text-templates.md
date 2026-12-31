# テキスト テンプレート (T4)

T4 テンプレートは、拡張子 `.tt` のファイルで、別のファイル (クラス、定数の一覧、テキスト ファイル) を書き出します。**Text Templating** アドインが、OpenDevelop でそうしたテンプレートを実行します。ソリューションのすべてのテンプレートは、**[ツール] > [T4 テンプレートを処理...]** で実行します。

これらの手順は、Apple シリコン搭載の macOS で、6.0.0 のテスト版のコンソール アプリ プロジェクトを使って試しました。5.9.8 は試していません。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
IDE の中で手順に沿って進めるには、チュートリアルを使います: [テンプレートでコードを生成する](walkthroughs/text-templates.md)。
<!-- /walkthroughs -->

## テンプレートを設定する {#set-up-a-template}

このコマンドは、プロジェクト項目にジェネレーターが指定されたテンプレートだけを実行します。そのようなテンプレートを作るには、**[プロジェクト]** パッドでプロジェクトを右クリックし、**[追加] > [新しい項目]** を選んで **Text Template (.tt)** を選択します。OpenDevelop はジェネレーターをプロジェクト ファイルに書き込みます。プログラム コードによると、**[追加] > [新しいファイル]** は書き込みません。どちらも試していません。

Visual Studio が書くのと同じように、次の行を自分で書きました。

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

`Generator` 要素がないと、コマンドはそのテンプレートをスキップし、**[出力]** パッドにカスタム ツールがないと表示されます。ジェネレーターは、テンプレートを実行する `TextTemplatingFileGenerator` と、クラスを書き出す `TextTemplatingFilePreprocessor` (下記参照) です。

テストでは、`.tt` と `.ttinclude` のファイルは [プロジェクト] パッドに表示されなかったため、**[ファイル] > [開く]** で開いてください。

6.0.1 からは、テンプレート内の `$(TargetDir)` と `$(TargetPath)` はプロジェクトのビルド出力を指します。

## テンプレートを実行する {#run-a-template}

テンプレート `Hello.tt` は次のとおりでした。

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

プロジェクトを一度ビルドしてから、**[ツール] > [T4 テンプレートを処理...]** を選びました。テンプレートの隣に、`Line 1`、`Line 2`、`Line 3` の行を持つファイル `Hello.txt` が現れました。OpenDevelop がコンソールに書くログには、エラーはありませんでした。出力ファイルはバイト順マークで始まります。

テストでのメモ:

- 出力ファイルの拡張子は `output` ディレクティブで決まります。このディレクティブのないテンプレートは、C# プロジェクトのコード ファイルの拡張子である `.cs` ファイルを書き出しました。
- テンプレートが `.cs` ファイルを書き出すと、OpenDevelop はそれを `Compile` 項目としてプロジェクト ファイルに追加し、`DependentUpon` をテンプレート、`AutoGen` を `True` に設定しました。ファイルは [プロジェクト] パッドに表示されました。
- `.ttinclude` ファイルは `<#@ include file="Common.ttinclude" #>` で読み込まれ、その中のクラス機能ブロック (`<#+ ... #>`) は動作しました。インクルード ファイルの値が出力に現れました。
- テンプレート本文内の `$(ProjectName)` というテキストは、そのまま書き出されました。プログラム コードによると、`$(ProjectDir)` などのプロジェクトとソリューションのプレースホルダーは、ディレクティブのパスで置換されます。私はテキストの場合だけを試しました。

## テンプレートを保存する {#saving-a-template}

`Hello.tt` を開き、`v1` を `v2` に変えてファイルを保存しました。コマンドを再実行しなくても、`Hello.txt` には `v2` が入っていました。

## 実行時に動くクラスを生成する {#generate-a-class-that-runs-at-run-time}

ジェネレーター `TextTemplatingFilePreprocessor` を使うと、出力はテキストではなく C# のクラスです。テンプレート `Pre.tt` では、名前空間 `T4Demo` とクラス `Pre` を持つ `Pre.cs` を書き出し、メソッド `TransformText()` と基底クラス `PreBase` がありました。それを呼び出すプログラムはコンパイルしていません。

## テンプレートのエラー {#errors-in-a-template}

構文エラーのあるテンプレート (2 行目の `<# int x = ; #>`) は、出力ファイルを書きません。テンプレートを保存すると、**[エラー一覧]** に項目 "Invalid expression term ';'" が追加され、ファイル `Broken.tt`、2 行目、10 列目でした。**[出力]** パッドの **[カスタム ツール]** カテゴリにも、"Custom tool 'TextTemplatingFileGenerator' failed for" の行とテンプレートのパスの後に、同じメッセージがありました。

エラーがインクルードされたファイル (`<#@ include file="Common.ttinclude" #>`) にある場合、項目には `Common.ttinclude` とそのファイル内の行が示されました。エラーを直してテンプレートを再び保存すると、項目は消え、出力ファイルが書き出されました。

## 試していないこと {#not-tried}

- Windows と Linux。
- [新しい項目] ウィンドウの **Text Template (.tt)** テンプレートと、テンプレートに対する [プロジェクト] パッドの右クリック コマンド。
- Visual Basic のテンプレート、および `assembly` と `parameter` のディレクティブ。
- コンソール アプリ以外のプロジェクトのテンプレート。
