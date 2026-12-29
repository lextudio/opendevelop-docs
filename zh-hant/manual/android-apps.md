# Android 應用程式：建置並在模擬器中執行

本頁帶你走過一個小型 Android 應用程式，從範本到 Android 模擬器，先用命令列，再用 OpenDevelop 的**偵錯**。安裝 Android SDK 和建立模擬器請見 [Android SDK 與模擬器](android.md)。

![在 Android 模擬器中執行的範本應用程式](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[第一個行動應用程式](walkthroughs/first-mobile-app.md)。
<!-- /walkthroughs -->

## 事前準備 {#what-you-need-first}

- .NET **Android 工作負載**：`dotnet workload install android`。
- 含範本目標平台的 Android SDK（請見 [Android SDK 與模擬器](android.md)），以及一個模擬器（AVD）。
- **JDK 17**。建置工具不接受某些其他版本；這裡使用的電腦裝有 JDK 8、11、17 和 25，使用的是 17。

## 建立並建置應用程式 {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**一開始失敗了**，訊息是 `error XA5207: Could not find android.jar for API level 37.0`。範本以最新的 API 層級為目標，而建置在 `~/Library/Developer/Xamarin/android-sdk-macosx` 中尋找 SDK，不是 Android Studio 和 OpenDevelop 的 SDK 管理員存放它的 `~/Library/Android/sdk`。IDE 本身的建置會找到該資料夾（請見[使用哪個 Android SDK](android.md#which-android-sdk-is-used)）；在命令列上，要嘛安裝訊息指出的平台，要嘛告訴建置 SDK 在哪裡：

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

這次建置花了約一分鐘，產生 `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`。`EmbedAssembliesIntoApk` 讓 APK 可以用一般的 `adb install` 安裝；沒有它，Debug 建置會預期使用 IDE 的快速部署。

啟動模擬器（**工具 > 裝置管理員...** 或 `emulator -avd NAME`；加上 `-no-window` 可啟動沒有視窗的模擬器），然後：

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Activity 名稱含有產生的雜湊；`adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` 會印出你的。應用程式顯示「Hello, Android!」。

## 從 OpenDevelop 執行 {#run-it-from-opendevelop}

1. 選擇**檔案 > 開啟**，選 `AndroidApp.csproj`；OpenDevelop 會在旁邊建立 `AndroidApp.sln`。
2. 啟動模擬器。專案的裝置選項提供**自動**和每個已連接的裝置或模擬器（這裡是 `emulator-5554`）。
3. 選擇**偵錯 > 執行**（F5）。**偵錯**輸出顯示「Connecting to Android debug adapter...」，啟動約一分鐘後顯示「Connected to Android debug adapter」，應用程式在模擬器中執行。

## 試過的內容 {#what-was-tried}

在 macOS（Apple 晶片）上，使用 Android 工作負載 37.2、arm64 的 Android 15 模擬器和 OpenDevelop 6.0：命令列建置、安裝和啟動，以及**偵錯 > 執行**，它連上了偵錯配接器並執行應用程式。IDE 的這次執行是在上面的命令列建置之後進行的，所以**偵錯**窗格沒有顯示建置輸出；IDE 是否會自己用同樣的 SDK 設定建置**沒有**查過。**沒有試過：** Android 應用程式中的中斷點、熱重新載入、實體裝置、發行組建和簽署、Windows 和 Linux、MAUI Android 應用程式。
