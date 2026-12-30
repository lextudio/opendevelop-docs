# OpenAvalon

[OpenAvalon](/zh-hant/openavalon/) 是 WPF 和 Windows Forms 的開放原始碼發行版，由 LeXtudio 維護。它將熟悉的應用程式模型帶到桌面、行動裝置和瀏覽器。OpenDevelop 使用 OpenAvalon，其他應用程式不依賴 OpenDevelop 也能使用它。開發套件為預覽版本，相容性取決於應用程式和平台。

OpenAvalon 整合了 Wiesław Šoltés 的三個開放原始碼專案 LibreWPF、LibreWinForms 和 ProGPU 的程式碼，並加入我們自己的設計和修補。我們感謝這些專案，會吸收它們的新成果，也把自己的變更提交回去。套件名稱為 `OpenAvalon.*`，彼此搭配，所以你的程式只需要參照它們。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[讓 WPF 或 Windows Forms 程式在各個系統上執行](../manual/walkthroughs/move-to-openavalon.md)。
<!-- /walkthroughs -->

## 文字如何繪製 {#how-text-is-drawn}

版面配置和字形位置來自 OpenAvalon 自己的圖形引擎，所以在每種方式下，換行的位置都相同，不同的只是字形的像素。這些像素可以來自系統的點陣化器，看起來與系統中其他程式的文字一樣；也可以來自 OpenAvalon 自己的點陣化器（ProGPU），在每個系統上看起來都相同。

在 Windows 上，這裡說的是由 OpenAvalon 自己的轉譯器繪製的視窗，這是一種選用模式。一般的 WPF 視窗在那裡使用 WPF 自己的轉譯器。

| 系統 | 方式 | 適合 | 限制 | 如何使用 |
|---|---|---|---|---|
| Windows | **ClearType**，由 DirectWrite 提供：紅、綠、藍分別計算覆蓋 | 在一般液晶螢幕上以 100% 顯示時文字最清晰，也是 WPF 程式通常的樣子 | 需要不透明的視窗。放大後會看到彩色邊緣，螢幕擷取畫面中也一樣 | Windows 中開啟了 ClearType 時預設使用；`UseClearType` = `true` |
| Windows | **灰階**，由 DirectWrite 提供：每個像素只有一個覆蓋值 | 沒有彩色邊緣。在透明視窗和快取的圖層中也正確。與 WinUI 的樣子相同 | 以 100% 顯示時比 ClearType 稍軟 | Windows 中關閉了 ClearType 時預設使用；`UseClearType` = `false` |
| macOS | **Core Text**，帶字型平滑：每個像素只有一個覆蓋值 | 接近原生 Mac 程式，筆畫稍粗。沒有彩色邊緣。支援可變字型 | 與同一程式在其他系統上的樣子不同 | `UseNativeGlyphRasterization` = `true` |
| Linux，64 位元 | **FreeType**，不使用字型微調，筆畫略微加粗 | 接近其他 Linux 程式 | 需要 `libfreetype.so.6`。可變字型由 OpenAvalon 繪製 | `UseNativeGlyphRasterization` = `true` |
| 全部 | **OpenAvalon 自己的方式** | 在每個系統上樣子相同 | 與系統中的其他程式不同 | macOS 和 Linux 上的預設方式；在 Windows 上設定 `UseNativeGlyphRasterization` = `false`。在 iPad、Android 和瀏覽器中，目前只有這一種方式 |

如何選擇：

- 一般的桌面程式，**在 Windows 上什麼都不用設定**。視窗透明，或者要為程式製作圖片時，在那裡**選擇灰階**。
- 如果希望程式在 macOS 和 Linux 上與其他程式的樣子一致，請**開啟系統的點陣化器**。OpenDevelop 在這兩個系統上都是這樣做的；在 macOS 上，可以用選項中的**以 macOS 的方式繪製文字**關閉它。
- 如果程式在各處的樣子必須相同，請**選擇 OpenAvalon 自己的方式**。

### 設定繪製方式 {#set-the-text-mode}

在專案檔中：

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

或者在程式碼中，使用類別 `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`：

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` 也可以用這兩種方法設定。視窗下一次繪製時，變更就會顯示出來。

### 什麼時候會改用其他方式 {#when-another-mode-takes-over}

- 在 ClearType 無法使用的地方，文字以灰階繪製。`UseClearType` 在 Windows 以外不起作用；在那裡要求 ClearType 的文字由 OpenAvalon 自己繪製。
- 系統的點陣化器不處理的字形由 OpenAvalon 繪製：在 Windows 上是旋轉的文字；在 macOS 和 Linux 上是彩色字形，以及小於 6 或大於 48 個實體像素的字型大小。
- 元素上的 `TextOptions.TextRenderingMode` 優先於這些設定。
- 環境變數 `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` 會在每個系統上關閉系統的點陣化器，可以用來比較。

在 Windows 上，開發者用 Inter 字型、12 到 24 像素，把各種方式與 DirectWrite 做了比較。以 0 到 255 計算，ClearType 最多相差 4，灰階最多相差 2，OpenAvalon 自己的方式平均相差 13 到 36。

本節介紹的是 OpenAvalon 12.0.0-preview.242。我在 macOS 上建置過使用這兩個設定的程式，但沒有在每個系統上比較各種方式。字型和輸入法的可用性因平台而異。OpenDevelop 的文字設定請見[字型、色彩和佈景主題](/zh-hant/manual/appearance#editor-font)。

## 在一個程式裡同時用 WPF 和 Windows Forms {#wpf-and-windows-forms-in-one-program}

一個程式可以同時使用兩個框架，儲存庫裡有這樣的範例（`WpfWinFormsHello`）。它們共用下面堆疊的一部分，但還不是全部：

| 層 | 狀態 |
|---|---|
| 文字和轉譯 | 共用：兩個框架都透過 `OpenAvalon.Rendering` 和 `OpenAvalon.Text`（字型、文字塑形、字形點陣化、RTF）繪製 |
| 輸入法和檔案對話方塊 | 共用：同一份程式碼同時服務 WPF 和 Windows Forms |
| WebView2 | 共用：WPF 和 Windows Forms 控制項建立在同一個 WebView2 核心上 |
| macOS 上的協助工具 | 共用：一個通往原生協助工具 API 的橋接同時服務兩者 |
| 執行階段組件 | 共用：`System.Private.Windows.Core` 和 Accessibility 只有一份 |
| 剪貼簿，以及與其他程式之間的拖放 | 從 12.0.0-preview.225 起共用。在 Windows 上，WPF 保留自己的剪貼簿程式碼 |
| 視窗和快顯視窗、螢幕、訊息方塊、色彩和字型對話方塊 | 尚未共用：每個框架各有自己的 |
| `WindowsFormsHost`（WPF 中的 Windows Forms） | 在 macOS 和 Linux 上可用（arm64、Wayland 和 X11）。在 Windows 上，被裝載的表單顯示在 WPF 視窗中；其中的輸入、焦點和調整大小沒有檢查 |

這些內容來自儲存庫的支援矩陣，我沒有為本頁執行範例。「RTF 是共用的」是文字堆疊的設計，我沒有單獨檢查。

## 被大型程式每天使用 {#used-every-day-by-a-large-program}

OpenDevelop 是一個大型 WPF 程式：一個帶停駐、程式碼編輯器、設計工具、終端機、偵錯工具和許多工具視窗的 IDE。它在 Windows、macOS 和 Linux 上執行在 OpenAvalon 之上，它自己的測試會啟動真正的 IDE 並驅動它：這些測試在持續整合中執行於 Windows 和 Linux，在 macOS 上執行於開發者自己的 Mac。所以版面配置、輸入、文字、快顯視窗或視窗方面的問題會先在 OpenDevelop 中暴露，並在 OpenAvalon 中修正。這比框架自帶的範例用得更多。但它不能取代你在每個目標平台上測試自己的程式。

## OpenAvalon 提供什麼 {#what-openavalon-provides}

除了在桌面上執行 WPF 和 Windows Forms 程式之外，OpenAvalon 還提供：

| 功能 | 它給你什麼 | 狀態 |
|---|---|---|
| XAML 原始碼產生器 | 把 XAML 編譯成程式碼，在提供資料型別時使用具型別的繫結路徑 | 已在 Windows、macOS、Linux、iOS 和 Android 上執行 |
| C#、Visual Basic 和 F# 同等對待 | SDK 為三者都提供啟動程式碼。XAML 原始碼產生器用同一個產生器（寫出 Visual Basic）支援 Visual Basic，用 MSBuild 工具支援 F#。F# 路線沒有 C# 運算式，也沒有熱重載 | F# 範例，以及使用產生器和使用編譯後 XAML（BAML）的 Visual Basic 範例，都在 macOS、Windows 和 Linux（x64 和 ARM64）上開啟了視窗。能否正確繪製只在 macOS 上檢查過 |
| NativeAOT | 編譯後的 XAML，對受支援的應用程式路徑做原生發行 | 在 Apple 晶片的 macOS 上有原型；在 iOS 上，一個應用程式經過預先編譯，在模擬器和一台 iPad 上執行過；其他平台只是計畫。並非所有 WPF 功能都能用於修剪或 AOT |
| 行動裝置 | 執行共用應用程式的 iOS 和 Android 進入點 | 在 iOS 模擬器和 Android 模擬器上執行過，所以手機上是預覽。Android 實機上的畫面節奏和簽署後的商店版本沒有試過 |
| 瀏覽器 | 瀏覽器進入點：同一個 WPF 檢視，在 WebAssembly 裡的 WebGPU 畫布上，基於 .NET 11，發行用 Mono AOT。輸入、剪貼簿、觸控、滑鼠游標和輸入法（透過 TextCore）從網頁轉送 | 預覽。進入點沒有協助工具、Web 檢視、列印、檔案對話方塊或 Windows Forms。在 macOS 的 Chromium 和 Safari 以及 iPhone 的 Safari 中試過（使用 Mono AOT 和 Brotli，首個畫面約 12 秒）。需要 `wasm-tools` 工作負載，以及支援 WebGPU 和 WebAssembly exnref 的瀏覽器（Chrome 137 或更新）。沒有試過：Firefox、真實的 Android 手機，以及帶 GPU 的 Linux 桌面。瀏覽器沒有系統字型，所以面向中文、日文或韓文的應用程式要自帶字型 |
| Web 內容 | `WebBrowser` 控制項，使用系統的 Web 檢視 | 在 macOS、iOS 和 Android 上可用；Linux 上不可用。它沒有 `Document`，它的網頁位於視窗中 WPF 所繪製的其他一切之上 |
| WebView2 | Microsoft 命名空間中的 WebView2 API，名為 `OpenAvalon.Web.WebView2.*`（Core、WPF、Windows Forms），建立在系統的 Web 檢視之上。它是 Microsoft API 的子集（核心的 127 個型別中的 37 個），所以只有使用該子集的程式碼才能原樣編譯。WPF 和 Windows Forms 的 `WebBrowser` 都執行在它上面 | 從 preview.199 起：macOS、iOS 模擬器、Android 模擬器和 Windows（x64 和 ARM64），支援 cookie、主機物件、權限、下載和新視窗。在 Windows 上，WPF 範例通過了 42 項檢查中的 40 項；沒通過的兩項都與下載有關，下載功能已包含，但沒有完全檢查。Windows Forms 控制項沒有在 Windows 上試過。Linux 和瀏覽器沒有後端 |
| 剪貼簿和拖放 | WPF 和 Windows Forms 程式可以與其他程式交換文字、HTML、RTF、圖片、檔案和自訂格式 | 從 12.0.0-preview.225 起，用於 Windows、macOS 和 Linux。在手機和瀏覽器中，不能與其他程式互相拖放。限制請見 [OpenAvalon 的說明](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md)（英文）。在 Windows 上用一個 WPF 程式和一個 Windows Forms 程式試過：貼上剪取工具中的圖片，以及從檔案總管拖入檔案。沒有試過其他格式、從程式中向外拖，以及 macOS 和 Linux |
| WPF 的列印 | macOS 和 Linux 上用 CUPS，iOS 和 Android 上用系統的列印畫面 | 在這些系統上執行過。Windows Forms 只能在 Windows 上列印 |
| 協助工具 | 從 WPF 自動化對等體到原生協助工具 API 的平台橋接 | 在 Windows、macOS、iOS 和 Android 上是部分支援，Linux 和瀏覽器中沒有。還沒有螢幕閱讀器驗證過它。請用你要支援的輔助技術測試 |
| `WindowsFormsHost` | 在 WPF 中裝載 Windows Forms | 在 macOS 和 Linux（arm64）上可用。在 Windows 上，被裝載的表單會顯示；其中的輸入、焦點和調整大小沒有檢查 |

具體範例及其測試過的組態，請參閱 [OpenAvalon 儲存庫](https://github.com/lextudio/openavalon/tree/main/samples)（英文）。

## 取得套件 {#get-the-packages}

[使用 OpenAvalon 套件](use-openavalon.md)介紹套件來源、SDK 版本和 XAML 原始碼產生器。

## 回報問題 {#report-a-problem}

請在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue，並註明套件版本、作業系統、架構和可重現問題的小程式。
