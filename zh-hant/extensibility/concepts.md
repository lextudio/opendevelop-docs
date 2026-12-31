# 擴充功能如何運作

五個觀念就能解釋這套 API 的大部分內容。

## 1. 貢獻項目是宣告的，不是註冊的 {#1-contributions-are-declared-not-registered}

擴充功能由標記了 `[Contribution]` 的類別和靜態屬性組成：命令、工具視窗、設定等等。剛好有一個類別繼承 `Extension`，用來描述整個擴充功能：

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

第一個引數是擴充功能的識別名稱。每個版本都要保持相同，因為 OpenDevelop 靠它辨識更新。

建置時會讀取這些組態，並寫入 `.addin` 資訊清單。因此 OpenDevelop 不必載入你的程式碼就能顯示你的功能表項目。這帶來一個後果：組態是在建置時求值的，所以不能依賴任何只有執行時才知道的東西。

## 2. 擴充功能在自己的處理序中執行 {#2-an-extension-runs-in-its-own-process}

預設情況下，OpenDevelop 在第一次使用某個貢獻項目時，於獨立處理序中啟動你的擴充功能。擴充功能當掉時，IDE 會繼續執行。

只有當你需要只能在 IDE 處理序中運作的東西（例如專案類型或設計工具檢視）時，才在 `ExtensionConfiguration` 中設定 `RequiresInProcessHosting = true`。這樣就會失去上述保護。

兩種情況的 API 相同。

## 3. 一切都是非同步的 {#3-everything-is-asynchronous}

對 IDE 的每個呼叫都回傳 `Task`，並以 `CancellationToken` 作為最後一個參數。你的程式碼在背景執行緒上執行，絕不在 IDE 的 UI 執行緒上。

- 把收到的權杖傳下去。
- 不要用 `.Result` 或 `.Wait()` 阻塞。

## 4. 你取得快照，並以批次方式變更 {#4-you-get-snapshots-and-you-change-things-in-batches}

API 永遠不會給你 IDE 的即時物件。你讀取的是*快照*：文件或專案在某一刻的不可變副本。要變更某些東西，就送出一個參照該快照的*批次*：

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

如果使用者在你取得快照之後又打了字，整個批次會失敗，不做任何變更。請檢查 `response.Succeeded`，如果合理，就取得新的快照再試一次。

## 5. 條件限制是資料 {#5-constraints-are-data}

`EnabledWhen` 和 `VisibleWhen` 決定命令何時可用。它們是由 IDE 自行求值的描述，而不是你的程式碼，所以你的擴充功能不必先載入：

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

用 `&`、`|` 和 `!` 組合條件限制。`ClientContextKey` 列出可以測試的值。

## API 的各個領域 {#the-areas-of-the-api}

在貢獻項目內部，`Extensibility` 可通往下列領域：

| 領域 | 用途 |
|---|---|
| `Shell()` | 提示訊息、對話方塊、檔案選擇器、進度、剪貼簿、工具視窗 |
| `Documents()` | 開啟、儲存和關閉檔案，以及文件事件 |
| `Editor()` | 已開啟編輯器的文字、選取範圍和選項，以及編輯 |
| `Workspaces()` | [方案與其中的專案](projects.md) |
| `Views()` | 「輸出」面板的通道 |
| `Languages()` | 診斷和語言伺服器 |
| `Settings()` | 讀取和寫入設定 |
| `Configuration()` | 你的擴充功能為自己儲存的資料 |

## 你自己的服務 {#your-own-services}

在 `Extension` 類別中覆寫 `InitializeServices` 來註冊服務。貢獻項目透過建構函式取得它們：

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## 版本 {#versions}

API 有自己的版本，即*合約版本*，與 OpenDevelop 的版本無關。新的次要版本只會在 API 上新增內容。新的主要版本可能移除或變更部分內容。擴充功能可以在任何主要版本相同、且次要版本不低於建置時所用版本的 OpenDevelop 上執行。否則 OpenDevelop 會停用它，並告訴使用者原因。所以請針對你想支援的最舊版 OpenDevelop 來建置。

這項承諾不涵蓋：

- 下面的[實驗性 API](#experimental-api)
- IDE 自己的類別，例如 `HostContribution` 指名的類別。它們供設定了 `RequiresInProcessHosting` 的擴充功能使用，每個 OpenDevelop 版本都可能改變。
- 你以文字寫出的名稱：`CommandPlacement.AtPath` 的路徑，以及像 `Icons.16x16.FindIcon` 這樣的影像資源。能用 `CommandPlacement.KnownPlacements` 和 `ImageMoniker.KnownValues` 時，請使用它們。

### 實驗性 API {#experimental-api}

有些型別和成員不提供相容性保證。使用它們時編譯器會報錯，[API 參考（英文）](../../extensibility/reference/README.md)會把它們列出並標上 **Experimental**：

| 錯誤 | 標示的內容 |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`，用來新增視覺化設計工具。目前只有 OpenDevelop 自己的設計工具使用，因為它的形式仍在改變。 |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` 和少數其他成員，由 IDE 自己實作和呼叫。擴充功能不需要它們。 |
| `ODEXT003` | OpenDevelop 自有的 API，VisualStudio.Extensibility 中沒有對應的部分。它的形式還沒有定下來。 |

它們在任何版本（包括次要版本）都可能改變或消失。如果你想發佈設計工具，請[開一個 issue](https://github.com/lextudio/OpenDevelop/issues)（英文），告訴我們你需要什麼。
