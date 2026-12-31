---
title: '無料の IDE で .NET の Android アプリと iOS アプリをデバッグする'
description: 無料でオープンソースの OpenDevelop IDE で、.NET の Android アプリと iOS アプリをビルドし、エミュレーターや iOS シミュレーターでデバッグします。
---

# Android と iOS のアプリ

OpenDevelop は、Android と iOS 向けの .NET アプリをビルドし、エミュレーターやシミュレーターで起動して、デバッガーをアタッチします。タブレットで IDE 自体を使う場合は、[Android タブレットとブラウザー](mobile-and-web.md)を参照してください。

![Android エミュレーター内の .NET アプリ](../../manual/images/android-hello.png)

## できること {#what-you-can-do}

- エミュレーター、シミュレーター、接続されたデバイスを選び、F5 キーを押します。
- **Android SDK マネージャー**で Android プラットフォームをインストールし、**デバイス マネージャー**でエミュレーターを作成します。
- アプリ内のブレークポイントで停止します。
- アプリとそのサーバーを、[複数のスタートアップ プロジェクト](../manual/several-projects.md)としてまとめてデバッグします。

## 必要なもの {#what-you-need}

| アプリ | システム | ツール |
|---|---|---|
| Android | 試したシステムは macOS です | .NET Android ワークロード、Android SDK、JDK 17 |
| iOS | Mac | Xcode と .NET iOS ワークロード |

[Android](../manual/android-apps.md) または [iOS](../manual/ios-apps.md) のチュートリアルから始めてください。各ページの末尾に、試した内容を記載しています。開発版では、USB または Wi-Fi 経由で iOS デバイスをデバッグできます。テストした iPad は 1 台です。その他の実機は、まだほとんどテストしていません。
