<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 第一個行動應用程式

設定 Android 或 iOS 的工具，然後建置、執行並偵錯應用程式。

這是 IDE 中的學習導覽**第一個行動應用程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 安裝 .NET 工作負載 {#workload}

開啟「終端機」面板，針對 Android 執行這一行：

```bash
dotnet workload install android
```

開發 iOS 需要 Mac 和這一行：

```bash
dotnet workload install ios
```

如果命令要求系統管理員權限，在 macOS 和 Linux 上請在前面加上 sudo，在 Windows 上請以系統管理員身分執行。

## 2. 安裝平台工具 {#tools}

Android：安裝 JDK 17。接著選擇「工具 > Android SDK 管理員」，勾選最新的平台，以及 Tools 索引標籤上的 Platform-Tools、Build-Tools 和 Emulator，然後按「套用變更」。

iOS：從 App Store 安裝 Xcode，並開啟一次。

## 3. 準備裝置 {#device}

開啟裝置管理員，建立 Android 模擬器或 iOS 模擬器並啟動。第一次啟動需要幾分鐘。

IDE 中的按鈕：**裝置管理員**

## 4. 建立應用程式 {#create}

選擇「檔案 > 新增 > 方案」，再選擇「Android Application」或「iOS Application」。輸入名稱並建立方案。

## 5. 選擇執行位置 {#target}

工具列上「執行」按鈕旁的清單列有裝置和模擬器。「自動」會使用已就緒的一個。

## 6. 執行應用程式 {#run}

按 F5。OpenDevelop 會建置應用程式、安裝到裝置上並啟動。第一次需要幾分鐘，「輸出」面板會顯示進度。

## 7. 在中斷點停下 {#breakpoint}

在 MainActivity.cs 的 OnCreate 方法中設定中斷點；iOS 則在 AppDelegate.cs 的 FinishedLaunching 方法中設定。再按一次 F5。偵錯工具的用法和偵錯本機程式相同。

## 8. 修改應用程式 {#change}

在專案中搜尋 "Hello, Android!" 或 "Hello, iOS!"，改成您自己的文字，然後按 F5。

## 9. 在自己的手機上執行 {#phone}

Android：在手機的開發人員選項中開啟 USB 偵錯，然後連接手機。

iOS：將 iPhone 或 iPad 與 Mac 配對。專案還需要簽署身分識別和佈建描述檔。

之後手機就會出現在「執行」按鈕旁的清單中。

[深入了解 iOS 裝置](../ios-apps.md)

## 更多內容 {#read-more}

- [Android 應用程式：建置並在模擬器中執行](../android-apps.md)
- [Android SDK 與模擬器](../android.md)
