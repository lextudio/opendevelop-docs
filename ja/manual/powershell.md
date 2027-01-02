# PowerShell

PowerShell アドインは、PowerShell スクリプトに補完、チェック、書式設定、ヘルプ、実行、デバッグの機能を追加します。

> **新しいプレビュー版です。** このアドインは [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) のリリース `v6.0.2` に含まれており、OpenDevelop 6.0.0 以降で動作します。[追加のアドイン](extra-addins.md)の説明のとおり、**アドイン マネージャー**からインストールしてください。

## 必要なもの {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 以降 (`pwsh`)。アドインには、補完とチェックを行う PowerShell Editor Services が含まれています。OpenDevelop が見つけられない場所に `pwsh` がインストールされている場合は、**[ツール] > [オプション] > [PowerShell]** で指定してください。

## スクリプトを書く {#write-a-script}

`.ps1`、`.psm1`、`.psd1` のいずれかのファイルを開きます。補完、移動、**[エラー一覧]** に表示される PSScriptAnalyzer の指摘が使えます。エディターの右クリック メニューには、**Show PowerShell Help** と **Expand PowerShell Aliases** もあります。

**Format Document** は、**[ツール] > [オプション] > [PowerShell]** のスタイルとオプションに従います。同じページには、スクリプトの引数と PSScriptAnalyzer の設定ファイルもあります。

## 実行とデバッグ {#run-and-debug}

- **[デバッグ] > [Run PowerShell Script]** は、ターミナルでスクリプトを実行します。
- **F8** は、選択した行を実行します。
- **[デバッグ] > [Debug PowerShell Script]** はスクリプトをデバッグします。スクリプトはターミナル内の PowerShell コンソールで実行され、一時停止中はそこにコマンドを入力できます。

## Pester テスト {#pester-tests}

`*.Tests.ps1` という名前のファイルでは、**Run Pester Tests** がキャレット位置の `Describe`、`Context`、`It` ブロック、またはファイル全体を実行します。**Debug Pester Tests** は同じことをデバッガーで行います。どちらも Pester 5 以降が必要です。

## 試した内容 {#what-was-tried}

開発者は Ubuntu (ARM64) 上の OpenDevelop 6.0.2 で、アドイン マネージャーを使ってこのアドインをインストールし、PowerShell がインストールされた状態で `.ps1` ファイルの補完を確認しました。このリリースではデバッグと Pester テストは試していません。私はこのアドインを試していません。
