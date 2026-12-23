# iOS 應用程式：建置並在模擬器中執行

本頁帶你走過一個小型 iOS 應用程式，從範本到 iOS 模擬器，先用命令列，再用 OpenDevelop 的**偵錯**。需要一台 Mac：iOS 工具使用 Xcode。

![在 iOS 模擬器中執行的範本應用程式](../../manual/images/ios-hello.png)

## 事前準備 {#what-you-need-first}

- 一台安裝了 **Xcode** 的 Mac，且 Xcode 已開啟過一次，已接受授權並安裝模擬器。
- .NET **iOS 工作負載**：`dotnet workload install ios`。用 `dotnet workload list` 確認。
- 在模擬器上，OpenDevelop 不需要簽署身分或 Apple 帳號。實體裝置需要：見[在 iPhone 或 iPad 上偵錯](#debug-on-an-iphone-or-ipad)。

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

## 在 iPhone 或 iPad 上偵錯 {#debug-on-an-iphone-or-ipad}

::: warning 還沒有發行
這在 OpenDevelop 的開發版中，位於 6.0.0 RC8 之後。裝置用的偵錯工具代理已經發行，但 2026 年 12 月 22 日 OpenDevelop 採用的版本仍是空的。在設定之前，建置出的版本不帶代理，在裝置上只有**偵錯 > 執行（不偵錯）**可用。我是在自己的副本裡設定了該版本後測試的，見本節最後一段。
:::

在裝置上，應用程式不是你 Mac 的處理序，所以偵錯工具無法從外部附加。OpenDevelop 把一個小代理（`SharpDbg.IosAgent`）放進應用程式。代理在應用程式內部執行，透過 USB 線與 IDE 通訊。

**需要什麼。**

- 上面說的一切，以及與 Mac 配對並用 USB 線連接的裝置。
- 專案裡可用的簽署設定：開發者身分識別，以及涵蓋應用程式 bundle ID 的佈建描述檔。如果裝置從沒執行過你的應用程式，請先在 Xcode 中執行一次，它會產生描述檔。OpenDevelop 不處理任何憑證。

**步驟。**

1. 在**偵錯 > iOS 裝置**中，或者在工具列的啟動目標清單中（專案有多個目標框架時會顯示），`devicectl` 所知的已配對裝置會與模擬器並列顯示。圓點表示已連接的裝置。選擇你的裝置。這個選擇與專案一起儲存。
2. 按 F5。OpenDevelop 為 `ios-arm64` 建置應用程式，並把代理放進去，讓 iOS SDK 為兩者簽署。它用 `devicectl` 啟動應用程式，並透過 USB 連接到代理。應用程式的輸出顯示在**偵錯**面板中。
3. 設定中斷點、逐步執行並查看變數。**偵錯 > 終止處理序**會結束裝置上的應用程式。

**值得知道的。**

- **啟動超過約 20 秒的應用程式會被 iOS 結束，**停在中斷點上的時間也算在內。我在 `FinishedLaunching` 中停得比這更久時，應用程式被結束，偵錯工作階段也隨之結束。啟動之後沒有這個限制：我讓應用程式在計時器的中斷點停了 40 秒，它仍能繼續。
- **自動**一律指模擬器。你選擇的裝置如果沒有連接，就是錯誤。OpenDevelop 從不替你選別的裝置。
- 應用程式最多等 15 秒讓 IDE 連接，因為 iOS 會結束啟動過久的應用程式。
- 不支援透過 Wi-Fi 連接。F5 會在建置之前告訴你。不偵錯直接執行可以。
- 不支援附加到裝置上已經在執行的應用程式。
- 如果剛開啟方案就按 F5，出現 `NETSDK1047` 錯誤，請再按一次。我遇過一次。
- **編輯器可能顯示並不存在的錯誤，**例如找不到 `UIApplication`，而專案能建置也能執行。編輯器看不到 iOS 的隱含 using。在檔案裡明確寫上 `using UIKit;` 或 `using Foundation;` 就會消失。

**哪些可用，哪些不可用。**我在一台 iOS 17.7 的 iPad Pro（10.5 吋）上透過 USB 試過，Mac 是 Apple 晶片，使用 Xcode 27.2 和在本機設定了代理版本的開發版。

| 可用 | 在裝置上不可用 |
|---|---|
| 中斷點（包括應用程式執行時新增的）和函式中斷點 | 中斷點的記錄訊息：應用程式會在那裡停下 |
| 逐過程、逐陳述式、跳出和**中斷** | **重新啟動**沒有任何作用。請先終止，再按 F5 |
| 區域變數、物件的成員、自動變數，以及編輯器中顯示的值 | 在**區域變數**視窗中設定新值 |
| 計算運算式，包括呼叫方法或指派值的運算式，例如 `count = 5` | 設定下一個陳述式 |
| 呼叫堆疊、執行緒、平行堆疊和已裝載的模組 | 記憶體、暫存器和反組譯碼 |
| 在已處理的例外狀況處停下 | 例外狀況卡片上的類型和訊息。**區域變數**視窗的 `$exception` 中有 |
| 應用程式的輸出、**執行（不偵錯）**，以及在應用程式已執行時重新啟動它來偵錯 | |

**沒有試過：**iPhone、更新版本的 iOS、Release 組態、中斷點的條件、Wi-Fi，以及裝置未連接的情況。

## 試過的內容 {#what-was-tried}

在 macOS（Apple 晶片）上，使用 Xcode 27.2、iOS 工作負載 27.2、OpenDevelop 6.0 和上述範本：命令列建置，並在 iOS 26.5 模擬器上安裝和啟動；以及在 IDE 中**偵錯 > 執行**，它完成建置、安裝到 iOS 27.2 模擬器，並在應用程式執行中進入「偵錯中」狀態。**我沒有試過：**模擬器裡 iOS 應用程式中的中斷點、熱重新載入、建立簽署身分和佈建描述檔、發行組建和 App Store、Intel Mac、MAUI iOS 應用程式（MAUI 設計工具請見[視覺化設計工具](designers.md)）。
