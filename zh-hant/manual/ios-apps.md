# iOS 應用程式：建置並在模擬器中執行

本頁帶你走過一個小型 iOS 應用程式，從範本到 iOS 模擬器，先用命令列，再用 OpenDevelop 的**偵錯**。需要一台 Mac：iOS 工具使用 Xcode。

![在 iOS 模擬器中執行的範本應用程式](../../manual/images/ios-hello.png)

## 事前準備 {#what-you-need-first}

- 一台安裝了 **Xcode** 的 Mac，且 Xcode 已開啟過一次，已接受授權並安裝模擬器。
- .NET **iOS 工作負載**：`dotnet workload install ios`。用 `dotnet workload list` 確認。
- 在模擬器上，OpenDevelop 不需要簽署身分或 Apple 帳號。實體裝置需要，本頁不涵蓋。

## 建立並建置應用程式 {#create-and-build-the-app}

在終端機中：

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

第一次建置花了約一分鐘。它印出一個警告，說 Xamarin 設定檔 `Settings.plist` 已淘汰；建置仍然成功。應用程式在 `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`。Intel Mac 請用 `iossimulator-x64`。

手動放到模擬器上：

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

應用程式顯示「Hello, iOS!」。

## 從 OpenDevelop 執行 {#run-it-from-opendevelop}

1. 選擇**檔案 > 開啟**，選 `IosApp.csproj`。OpenDevelop 會在旁邊建立 `IosApp.sln`。
2. **偵錯 > iOS 模擬器**下的選項是**自動**和 `xcrun simctl` 列出的每個模擬器，各附 iOS 版本。已開機的那一個有圓點。選一個，或維持**自動**。
3. 選擇**偵錯 > 執行**（F5）。**偵錯**輸出顯示建置過程，接著是「Installing on iPhone 17 (iOS 27.2)...」，應用程式在模擬器中啟動並附加偵錯器。

**第一次要有耐心。** 選**自動**時，OpenDevelop 挑了一個從未開機過的 iOS 27.2 iPhone 17。安裝步驟花了約五分鐘應用程式才出現，期間**偵錯**輸出沒有任何新內容。曾經開機過的模擬器和第二次執行快得多：單是建置只花七秒。如果擔心等太久，第一次執行前自己先把模擬器開機一次（`xcrun simctl boot ...` 和 `xcrun simctl bootstatus ... -b`）。

## 試過的內容 {#what-was-tried}

在 macOS（Apple 晶片）上，使用 Xcode 27.2、iOS 工作負載 27.2、OpenDevelop 6.0 和上述範本：命令列建置，並在 iOS 26.5 模擬器上安裝和啟動；以及在 IDE 中**偵錯 > 執行**，它完成建置、安裝到 iOS 27.2 模擬器，並在應用程式執行中進入「偵錯中」狀態。**沒有試過：** iOS 應用程式中的中斷點、熱重新載入、實體裝置、簽署和佈建、發行組建和 App Store、Intel Mac、MAUI iOS 應用程式（MAUI 設計工具請見[視覺化設計工具](designers.md)）。
