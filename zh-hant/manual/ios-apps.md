# iOS 應用程式：建置並在模擬器中執行

本頁帶你走過一個小型 iOS 應用程式，從範本到 iOS 模擬器，先用命令列，再用 OpenDevelop 的**偵錯**。需要一台 Mac：iOS 工具使用 Xcode。

![在 iOS 模擬器中執行的範本應用程式](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[第一個行動應用程式](walkthroughs/first-mobile-app.md)。
<!-- /walkthroughs -->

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

在裝置上，應用程式不是你 Mac 的處理序，所以偵錯工具無法從外部附加。OpenDevelop 把一個小代理（`SharpDbg.IosAgent`）放進應用程式。代理在應用程式內部執行，透過 USB 線或 Wi-Fi 與 IDE 通訊。

**需要什麼。**

- 上面說的一切，以及與 Mac 配對的裝置。用 USB 線連接它，或讓它與 Mac 處於同一個網路。
- 一個已經在 Xcode 中登入的 Apple 帳號。免費帳號就足以試用你的應用程式：見[簽署應用程式](#sign-the-app)。

**步驟。**

1. 在**偵錯 > iOS 裝置**中，或者在工具列**執行**按鈕旁的下拉式清單中，`devicectl` 所知的已配對裝置會與模擬器並列顯示。圓點表示可以透過 USB 線或 Wi-Fi 連上的裝置。選擇你的裝置。這個選擇與專案一起儲存。如果應用程式還沒有可用於該裝置的佈建描述檔，按 F5 時 OpenDevelop 會詢問[如何簽署](#sign-the-app)。
2. 按 F5。OpenDevelop 為 `ios-arm64` 建置應用程式，並把代理放進去，讓 iOS SDK 為兩者簽署。它用 `devicectl` 啟動應用程式，並連接到代理。插著 USB 線時使用 USB 線。應用程式的輸出顯示在**偵錯**面板中。
3. 設定中斷點、逐步執行並查看變數。**偵錯 > 終止處理序**會結束裝置上的應用程式。

**值得知道的。**

- **啟動超過約 20 秒的應用程式會被 iOS 結束，**停在中斷點上的時間也算在內。我在 `FinishedLaunching` 中停得比這更久時，應用程式被結束，偵錯工作階段也隨之結束。啟動之後沒有這個限制：我讓應用程式在計時器的中斷點停了 40 秒，它仍能繼續。
- **自動**一律指模擬器。你選擇的裝置如果沒有連接，就是錯誤。OpenDevelop 從不替你選別的裝置。
- 應用程式最多等 15 秒讓 IDE 連接，因為 iOS 會結束啟動過久的應用程式。
- 透過 Wi-Fi 時，偵錯工具使用 macOS 在 Mac 與已配對裝置之間維持的加密通道。偵錯連接埠不會對網路中的其他人開放。
- 不支援附加到裝置上已經在執行的應用程式。
- 如果剛開啟方案就按 F5，出現 `NETSDK1047` 錯誤，請再按一次。我遇過一次。

**哪些可用，哪些不可用。**我在一台 iOS 17.7 的 iPad Pro（10.5 吋）上透過 USB 試過，Mac 是 Apple 晶片，使用 Xcode 27.2 和開發版。

| 可用 | 在裝置上不可用 |
|---|---|
| 中斷點（包括應用程式執行時新增的）、函式中斷點，以及中斷點的記錄訊息 | 在**區域變數**視窗中設定新值 |
| 逐過程、逐陳述式、跳出和**中斷** | 設定下一個陳述式 |
| 區域變數、物件的成員、自動變數，以及編輯器中顯示的值 | 記憶體、暫存器和反組譯碼 |
| 計算運算式，包括呼叫方法或指派值的運算式，例如 `count = 5` | |
| 呼叫堆疊、執行緒、平行堆疊和已載入的模組 | |
| 在已處理的例外狀況處停下，卡片上有它的類型和訊息 | |
| 應用程式的輸出、**執行（不偵錯）**，以及在應用程式已執行時重新啟動它來偵錯 | |
| **重新啟動**，它會建置專案並再次啟動應用程式，用了 100 秒 | |

**透過 Wi-Fi，**在一台 iOS 17.7 的 iPad 上測試過這些：啟動、中斷點、區域變數、中斷點的記錄訊息、**重新啟動**和**終止處理序**。

**沒有試過：**iPhone、更新版本的 iOS、Release 組態、中斷點的條件，以及裝置未連接的情況。

## 簽署應用程式 {#sign-the-app}

Apple 只允許由某個團隊簽署的應用程式在裝置上執行。團隊來自 Xcode 中的帳號，因為 Apple 只允許 Xcode 登入 Apple 帳號。

**工具 > 選項 > 工具 > iOS 簽署**列出 Xcode 中的團隊。如果沒有你的團隊，請按一下**團隊**旁的**透過 Xcode 登入**按鈕。視窗會引導你登入，等 Xcode 有了新的團隊才能完成。密碼在 Xcode 中輸入，OpenDevelop 看不到它。要移除團隊，請在 Xcode 中登出。

| 帳號 | 需要知道 |
|---|---|
| 免費 | 佈建描述檔的有效期為 7 天，一台裝置上最多有 3 個這樣的應用程式 |
| Apple Developer Program 的團隊（付費） | 如果還沒有開發憑證、裝置也沒有註冊，OpenDevelop 還會建立憑證並註冊裝置 |

啟動一個沒有可用於該裝置的佈建描述檔的應用程式時，會開啟**為 iOS 裝置簽署**視窗：

1. 選擇團隊。
2. 檢查**應用程式 ID**，例如 `com.example.app`。它不能屬於其他團隊。
3. 選擇**建立並繼續**。

這會在你的 Apple 帳號中建立應用程式 ID 和開發用的佈建描述檔。**使用模擬器**則只在這一次改為在模擬器中啟動應用程式。

- 選取**過期時自動更新**時，舊的描述檔過期後，OpenDevelop 會在下次啟動時建立新的。如果不想讓它建立描述檔，請在選項的**佈建描述檔**下選擇**僅使用現有的描述檔**。
- OpenDevelop 把團隊和應用程式 ID 儲存在你自己的專案設定中，而不是專案檔中。
- 如果專案自行指定了 `CodesignKey` 或 `CodesignProvision`，OpenDevelop 不會變更它。
- 這裡不需要 App Store Connect 金鑰。它只用於 [Mac 應用程式](publishing.md#macos)。

透過 Xcode 登入已在一台 Mac 上試過。開發者還為一個應用程式建立了佈建描述檔，該應用程式隨後在 iPad 上執行。這是用命令完成的；沒有試過按 F5 並使用**為 iOS 裝置簽署**視窗。

## 試過的內容 {#what-was-tried}

在 macOS（Apple 晶片）上，使用 Xcode 27.2、iOS 工作負載 27.2、OpenDevelop 6.0 和上述範本：命令列建置，並在 iOS 26.5 模擬器上安裝和啟動；以及在 IDE 中**偵錯 > 執行**，它完成建置、安裝到 iOS 27.2 模擬器，並在應用程式執行中進入「偵錯中」狀態。**我沒有試過：**模擬器裡 iOS 應用程式中的中斷點、熱重新載入、發行組建和 App Store、Intel Mac、MAUI iOS 應用程式（MAUI 設計工具請見[視覺化設計工具](designers.md)）。
