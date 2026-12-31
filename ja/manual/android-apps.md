# Android アプリ: ビルドしてエミュレーターで実行する

このページでは、テンプレートから Android エミュレーターまで、小さな Android アプリを順を追って作ります。まずコマンド ラインで、次に OpenDevelop の**デバッグ**で行います。Android SDK のインストールとエミュレーターの作成については、[Android SDK とエミュレーター](android.md)を参照してください。

![Android エミュレーターで実行中のテンプレート アプリ](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## 最初に必要なもの {#what-you-need-first}

- .NET の **Android ワークロード**: `dotnet workload install android`。
- テンプレートがターゲットとするプラットフォームを含む Android SDK ([Android SDK とエミュレーター](android.md)を参照) と、エミュレーター (AVD)。
- **JDK 17**。ビルド ツールは、他の一部のバージョンを受け付けません。ここで使ったマシンには JDK 8、11、17、25 がインストールされていて、17 を使いました。

## アプリを作成してビルドする {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**最初は失敗しました** (`error XA5207: Could not find android.jar for API level 37.0`)。テンプレートは最新の API レベルをターゲットにし、ビルドは SDK を、Android Studio と OpenDevelop の SDK マネージャーが配置する `~/Library/Android/sdk` ではなく、`~/Library/Developer/Xamarin/android-sdk-macosx` で探しました。IDE のビルドはそのフォルダーを見つけます ([どの Android SDK が使われるか](android.md#which-android-sdk-is-used)を参照)。コマンド ラインでは、メッセージが示すプラットフォームをインストールするか、SDK の場所をビルドに指定してください。

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

このビルドは約 1 分かかり、`bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk` を作成しました。`EmbedAssembliesIntoApk` を指定すると、APK を通常の `adb install` でインストールできます。指定しない場合、Debug ビルドは IDE の高速配置を前提とします。

エミュレーターを起動し (**[ツール] > [デバイス マネージャー...]** か `emulator -avd NAME`。ウィンドウなしにするには `-no-window` を追加)、次を実行します。

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

アクティビティ名には生成されたハッシュが含まれます。`adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` で自分のものを表示できます。アプリには "Hello, Android!" と表示されました。

## OpenDevelop から実行する {#run-it-from-opendevelop}

1. **[ファイル] > [開く]** を選び、`AndroidApp.csproj` を選びます。OpenDevelop はその隣に `AndroidApp.sln` を作成します。
2. エミュレーターを起動します。プロジェクトのデバイスの選択肢には、**自動**と、接続されている各デバイスやエミュレーター (ここでは `emulator-5554`) があります。
3. **[デバッグ] > [実行]** (F5) を選びます。**デバッグ**の出力には "Connecting to Android debug adapter..."、続いて起動から約 1 分後に "Connected to Android debug adapter" と表示され、アプリはエミュレーターで実行されていました。

## 試した内容 {#what-was-tried}

macOS (Apple シリコン) で、Android ワークロード 37.2、arm64 の Android 15 エミュレーター、OpenDevelop 6.0 を使って、コマンド ラインでのビルド、インストール、起動と、デバッグ アダプターに接続してアプリを実行する **[デバッグ] > [実行]** を試しました。IDE での実行は上のコマンド ライン ビルドの後に行ったため、**デバッグ** ペインにビルドの出力は表示されませんでした。IDE が同じ SDK 設定で自分でビルドするかどうかは、**確認していません**。**試していないこと:** Android アプリのブレークポイント、ホット リロード、実機、リリース ビルドと署名、Windows と Linux、MAUI の Android アプリ。
