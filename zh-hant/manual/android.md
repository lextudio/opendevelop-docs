# Android SDK 與模擬器

OpenDevelop 有兩個處理 Android 工具的視窗：**Android SDK 管理員**安裝和移除 Android SDK 的各部分，**裝置管理員**列出設計工具可以指定的裝置，包括 Android 模擬器。兩者都啟動 Android SDK 的命令列工具（`sdkmanager`、`avdmanager`），並顯示它們回報的內容。

這些視窗是在 macOS（Apple 晶片）上試過的，Android SDK 已經安裝在 `~/Library/Android/sdk`，使用 OpenDevelop 5.9.8 和 6.0.0 的測試版，如下所述。Windows 和 Linux 沒有試過。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[第一個行動應用程式](walkthroughs/first-mobile-app.md)。
<!-- /walkthroughs -->

## 開啟視窗 {#open-the-windows}

兩個項目都在**工具**功能表中：**Android SDK 管理員...** 和**裝置管理員...**。

## 使用哪個 Android SDK {#which-android-sdk-is-used}

IDE 中的建置和偵錯使用同一個 SDK。IDE 依序取第一個可用的：

1. `AndroidSdkDirectory`（如果你的專案有設定）。
2. 啟動 IDE 時帶有的環境變數 `AndroidSdkDirectory`。
3. 你在 Android SDK 管理員中選的資料夾。
4. `ANDROID_HOME`。
5. `ANDROID_SDK_ROOT`。
6. 你系統的慣用資料夾，例如 macOS 上的 `~/Library/Android/sdk`。

對第 3 到 6 項的資料夾，沒有 `platform-tools/adb` 或沒有 `platforms` 的資料夾會被略過，而且沒有任何訊息說明。命令列上的建置不會讀取 SDK 管理員中的選擇。

在搭載 Apple 晶片的 macOS 上，未做任何 SDK 設定的新 Android 應用程式在 IDE 中建置成功，而同一台電腦上命令列的 `dotnet build` 以 XA5207 失敗。上面的順序和偵錯我沒有試。

## Android SDK 管理員 {#android-sdk-manager}

![Android SDK 管理員視窗](images/android-sdk-manager.png)

視窗標題是 **Android SDK 與工具**。由上到下：

- **Android SDK 位置**是一個帶下拉式清單的方塊，旁邊有 **...** 按鈕用來瀏覽資料夾。測試用的 SDK 位於 `~/Library/Android/sdk`，不用任何設定就找到了。
- **平台**和**工具**索引標籤。兩者都是樹狀結構，欄位是名稱、版本、大小和狀態。樹狀結構上方的提示是「Check or uncheck items to install or remove.」。
- 左下角的按鈕（例如顯示「2 Updates Available」）、計數器「Install: 0」和**套用變更**按鈕。截圖中沒有勾選任何項目，所以**套用變更**呈灰色。

**平台**索引標籤中，每個 API 層級有一個節點，例如「API Level 36」和「Android 15.0 (API 35)」，每個預覽版也有一個節點。核取方塊中的實心方塊表示節點下的套件有些（而非全部）已安裝。

在測試電腦上，工具列出 613 個套件，其中已安裝 13 個：三個平台、四個 Build-Tools 版本、Platform-Tools、兩個 Command-line Tools 版本、Emulator、一個系統映像和一個 NDK。讀取清單需要幾秒鐘。

### 安裝和移除套件 {#install-and-remove-packages}

勾選套件，或取消勾選已安裝的套件，然後按**套用變更**。安裝進行中時，狀態欄顯示「待安裝」，之後顯示「已安裝」。移除過程中的文字我沒有看到。

我用小套件 `sources;android-30`（「Sources for Android 30」）試過。它顯示「待安裝」，約 20 秒後顯示「已安裝」，資料夾 `~/Library/Android/sdk/sources/android-30` 存在。我用同樣方式移除它，資料夾就消失了。這是在 6.0.0 的測試版中做的。OpenDevelop 開發者說，在 5.9.8 中安裝套件可能以「Broken pipe」失敗；我沒有在 5.9.8 中試過。較大的套件和系統映像沒有試過。

沒有試過：**工具**索引標籤、**...** 按鈕、選擇其他 SDK 位置，以及「Updates Available」按鈕。

## 裝置管理員 {#device-manager}

![裝置管理員視窗](images/android-device-manager.png)

視窗標題是**管理裝置**。它用一個清單顯示所有種類的裝置：

- **本機**，
- **iOS 模擬器**，含其執行階段和狀態，
- **Android 模擬器**，含其 API 層級和狀態。

清單上方有一行說明各來源是否就緒，例如「iOS simulators: ready   Android emulators: ready」。視窗開啟幾秒後，Android 模擬器清單才出現。視窗是執行 `avdmanager list avd` 讀取它的。測試電腦上它顯示了唯一存在的虛擬裝置 `maui_preview_35`，執行階段是「Android API 35」，狀態是 Shutdown。我確認過 `avdmanager` 列出同一個裝置。

右側按鈕是**啟動**、**停止**、**編輯...**、**刪除...** 和**在選擇器中隱藏**，接著是 **New iOS simulators...** 和**新增 Android 模擬器...**，以及**重新整理**。前五個作用於選取的那一行，沒有選取任何項目時呈灰色。**重新整理**重新讀取所有來源；試過了，清單維持不變。

測試中我無法用滑鼠選取某一行，所以**啟動**、**停止**、**編輯...**、**刪除...** 和**在選擇器中隱藏**沒有試過。

### 新增 Android 模擬器 {#new-android-emulator}

![Create Android Virtual Device 視窗](images/android-new-emulator.png)

**新增 Android 模擬器...** 會開啟 **Create Android Virtual Device** 視窗：

- 左側：**名稱**、**基礎裝置**、**處理器**、**作業系統**，以及核取方塊 **Google APIs** 和 **Google Play Store**。
- 中間：屬性表，每個屬性有一個值（Battery、cameras、CPU cores、GPS、GPU emulation mode、LCD density、Memory (RAM)、SD card size 等），每列末尾有移除按鈕，另有帶**新增**按鈕的**新增屬性**以加入更多屬性。
- 右側：**詳細資料**。
- 底部是**取消**和**儲存**。

測試中，視窗開啟時**基礎裝置**和**作業系統**方塊是空的，**處理器**顯示 `x86_64`，儘管 Mac 是 arm64 處理器，安裝的系統映像也是 arm64 的。唯一安裝的映像是 `arm64-v8a`；我沒有查視窗是否提供它。我沒有填寫表單、按**儲存**或啟動模擬器。

## 沒有試過的部分 {#what-was-not-tried}

- 建立、編輯、啟動、停止和刪除虛擬裝置。
- Windows 和 Linux 上的裝置管理員，以及 macOS 以外任何系統上的 Android SDK 管理員。
- 在模擬器或手機上執行程式。
