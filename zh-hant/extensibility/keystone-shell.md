# Keystone Shell：建立在 OpenDevelop 主機上的產品 {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell 是一項實驗，它把 OpenDevelop 裁剪成獨立的產品。一個產品就是 OpenDevelop 的視窗和增益集載入器，帶有自己的名稱和圖示、只含它需要的 IDE 部分，以及一個或多個擴充功能。Visual Studio 的隔離 Shell 也是同樣的想法。「Keystone Shell」是代號，和 Keystone 本身一樣。

本頁說明它如何運作，以及為什麼這樣設計。它不說明如何建置產品，因為目前還沒有相應的 SDK。

::: warning 狀態
這個標準是草案，在 6.x 期間是實驗性的。目前有三個產品（[OpenWharf](../tools/openwharf.md)、[OpenDecompile](../tools/opendecompile.md) 和 [OpenProbe](../tools/openprobe.md)），我只在本機 Apple 晶片的 macOS 上建置並試過它們。沒有可下載的內容，Windows 和 Linux 沒有試過。
:::

## 想法 {#the-idea}

OpenDevelop 的一部分功能不需要 IDE 也有用：管理容器、閱讀已編譯的程式庫、分析程式效能。與其為每一項另寫一個應用程式，不如讓做這件事的擴充功能就是 IDE 載入的同一個擴充功能。產品只增加一個名稱、一個圖示和一份清單。

由此得出四條規則：

- **一個擴充功能，兩個歸宿。**產品不含任何功能程式碼。它的功能都在擴充功能裡，這些擴充功能也原樣在 IDE 中載入，而且擴充功能從不問自己執行在哪個產品裡，只問某項能力是否存在。
- **只用 Keystone。**產品裡的擴充功能只使用 [Keystone API](concepts.md)。舊的增益集系統暴露主機的內部結構，建立在它之上的標準會把這些內部結構固定下來。
- **按需選用的部分。**產品只顯示它列出的主機視窗，其他都不顯示。以後主機新增的部分，在現有產品裡預設是關閉的，所以更新主機不會替它們多出一個功能表。
- **不共用狀態。**產品有自己的設定資料夾、單一執行個體識別、暫存資料夾和 macOS 套件組合識別碼。它從不讀寫 OpenDevelop 的設定，所以兩者可以同時執行。

## 產品是什麼 {#what-a-product-is}

產品是應用程式根目錄裡帶有 `product.json` 檔案的資料夾。主機在其他一切之前讀取它，啟動畫面也在內。沒有它，主機就是 OpenDevelop。

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` 是反向網域名稱。設定資料夾、單一執行個體識別和套件組合識別碼都由它衍生，所以它永遠不變。
- `name`、`version`、`publisher` 和 `icon` 用在標題列、macOS 功能表、訊息方塊和「關於」對話方塊中。沒有備用名稱：缺少名稱的產品無法建置。
- `extensions` 剛好列出要載入的擴充功能。資料夾裡的其他內容會被忽略。
- `workspace` 是產品能開啟的最大工作區：`none`、`folder` 或 `solution`。主機目前還不接受 `solution`。
- `updates` 是選用的。沒有它，產品從不檢查更新，也從不使用 OpenDevelop 的更新來源。

## 部分 {#parts}

「部分」是主機自己視窗中有名字的一塊。產品只寫部分的名稱，不寫功能表路徑或類別名稱，所以主機可以隨意調整功能表和面板。第一版有這些：

| 部分 | 增加什麼 |
|---|---|
| （一律有） | 視窗、狀態列，以及功能表「檔案 > 結束」、「檢視」、「視窗」和「說明 > 關於」 |
| `options` | 工具 > 選項 |
| `themes` | 佈景主題選擇。沒有它，產品跟隨系統 |
| `terminal` | 終端機面板 |
| `output` | 輸出面板 |
| `editor` | 文字文件，以及「編輯」、「格式」和「搜尋」功能表 |
| `folders` | 開啟資料夾、資料夾檢視和工作區信任。需要 `editor` |
| `decompiler` | ILSpy 增益集的組件瀏覽器和反編譯器，帶 ILSpy 自己的功能表項目。需要 `editor` |

標準裡還命名了 `properties`、`errors`、`projects` 和 `debugger`，但主機還沒有實作它們。主機不認識的名稱會讓啟動停下，並給出一則訊息。

沒有項目的功能表不顯示。列出的擴充功能向其新增了項目的功能表會顯示，即使它是產品本來沒有的主機功能表，例如 OpenProbe 中的「分析」。

## 主機載入什麼 {#what-the-host-loads}

主機只載入所列部分背後的增益集和所列的擴充功能。主機自己的三個增益集按部分過濾。擴充功能新增什麼，由擴充功能自己決定。

擴充功能可能相依於一個屬於產品省去的部分的增益集。例如分析工具的**分析選取的測試**命令相依於單元測試增益集。這時主機在沒有該增益集的情況下載入擴充功能，並去掉對它的參照。這稱為豁免相依。需要缺少部分的命令必須隱藏。

## 詢問某個部分 {#asking-for-a-part}

使用缺少部分的擴充功能會得到 `ExtensibilityUnavailableException`，其中寫明該部分。它不會悄悄地什麼都不發生。要在缺少某個部分的產品裡隱藏命令，請使用啟用條件約束：

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

它讀取內容值 `Shell.AbsentParts`，其中列出產品省去的部分。在 IDE 中每個部分都在，所以命令照常顯示。`ShellPart` 是 OpenDevelop 自己的 API，在 Visual Studio 的擴充模型中沒有對應物，所以它是實驗性的，並帶有診斷 `ODEXT003`。

## 為什麼它們這麼大 {#why-they-are-big}

目前建置的產品解壓縮後是 180 到 200 MB，封裝後約 50 MB。其中約 24 MB 是產品帶的 .NET 執行階段。OpenDevelop 本身是 922 MB。

| 應用程式 | 部分 | 解壓縮後 | 封裝後 |
|---|---|---|---|
| OpenWharf | `terminal`、`options`、`themes`、`editor`、`folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`、`editor`、`options`、`themes` | 199 MB | 51 MB |
| OpenProbe | `options`、`themes`，以及分析工具 | 180 MB | 48 MB |

這些是 Apple 晶片 macOS 上、由主機的 Debug 建置得到的版本。節省的大部分來自從不載入的內容：.NET 只在編譯用到某個組件的方法時才載入它，所以沒有專案的主機不需要 Roslyn、MSBuild 或 NuGet，只要啟動路徑不碰它們。組件內部沒有被裁剪。主機透過資訊清單和 XAML 依名稱尋找型別，所以 IL 連結器和 Native AOT 都不適用。

## 還沒有完成的 {#what-is-not-done}

- Windows 和 Linux。封裝指令碼已為它們寫好，但還沒有在那裡執行過。
- 產品的 SDK：帶建置檢查、F5、封裝和一致性檢查的專案類型。現在產品用 OpenDevelop 儲存庫裡的指令碼封裝。
- 標準裡只有名稱的那些部分。
- 目前沒有發行版會建置產品，結構描述也沒有凍結。在它之上再建置第二個不同的產品之後，才會凍結。

## 另請參閱 {#see-also}

- [擴充功能如何運作](concepts.md)
- [獨立工具](../tools/README.md)：這三個產品做什麼。
- OpenDevelop 儲存庫中的設計說明 [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md)（英文），它是權威文字。
