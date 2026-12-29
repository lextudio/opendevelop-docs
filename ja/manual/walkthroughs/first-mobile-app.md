<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# はじめてのモバイル アプリ

Android または iOS のツールを準備し、アプリをビルド、実行、デバッグします。

これは IDE のチュートリアル**はじめてのモバイル アプリ**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. .NET ワークロードをインストールする {#workload}

「ターミナル」パッドを開き、Android の場合は次の行を実行します:

```bash
dotnet workload install android
```

iOS の場合は Mac が必要で、次の行を実行します:

```bash
dotnet workload install ios
```

コマンドが管理者権限を求める場合は、macOS と Linux では先頭に sudo を付け、Windows では管理者として実行します。

## 2. プラットフォームのツールをインストールする {#tools}

Android: JDK 17 をインストールします。次に「ツール > Android SDK マネージャー」を選び、最新のプラットフォームと、Tools タブの Platform-Tools、Build-Tools、Emulator にチェックを付けて、「変更を適用」を押します。

iOS: App Store から Xcode をインストールし、一度起動します。

## 3. デバイスを準備する {#device}

デバイス マネージャーを開き、Android エミュレーターまたは iOS シミュレーターを作成して起動します。初回の起動には数分かかります。

IDE のボタン: **デバイス マネージャー**

## 4. アプリを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選び、「Android Application」または「iOS Application」を選びます。名前を入力してソリューションを作成します。

## 5. 実行先を選ぶ {#target}

ツール バーの実行ボタンの横にある一覧に、デバイス、エミュレーター、シミュレーターが表示されます。「自動」は準備のできたものを使います。

## 6. アプリを実行する {#run}

F5 キーを押します。OpenDevelop がアプリをビルドし、デバイスにインストールして起動します。初回は数分かかります。進み具合は「アウトプット」パッドに表示されます。

## 7. ブレークポイントで停止する {#breakpoint}

MainActivity.cs の OnCreate メソッド、iOS の場合は AppDelegate.cs の FinishedLaunching メソッドにブレークポイントを設定します。もう一度 F5 キーを押します。デバッガーはこのコンピューター上のプログラムと同じように使えます。

## 8. アプリを変更する {#change}

プロジェクト内で "Hello, Android!" または "Hello, iOS!" を検索し、好きなテキストに書き換えて F5 キーを押します。

## 9. 自分のスマートフォンで実行する {#phone}

Android: スマートフォンの開発者向けオプションで USB デバッグをオンにして接続します。

iOS: iPhone または iPad を Mac とペアリングします。プロジェクトには署名 ID とプロビジョニング プロファイルも必要です。

その後、実行ボタンの横の一覧にスマートフォンが表示されます。

[iOS デバイスの詳細](../../../manual/ios-apps.md)

## 関連項目 {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
