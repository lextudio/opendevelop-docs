# 自動化操作 OpenDevelop

OpenDevelop 內含 DevFlow 代理程式。指令碼可以啟動 IDE、開啟專案、建置並讀取結果。OpenDevelop 的文件利用它擷取螢幕畫面，並檢查手冊中提到的每個功能表命令和快速鍵是否存在。指令碼在[文件存放庫](https://github.com/lextudio/opendevelop-docs)的 `tests` 資料夾中。

## 為指令碼啟動 IDE {#start-the-ide-for-a-script}

用以下設定啟動程式：

| 設定 | 原因 |
|---|---|
| 環境變數 `DEVFLOW_AGENT_PORT=<port>` | 代理程式的連接埠。預設為 9299。 |
| 環境變數 `OD_TEST_MODE=1` | 略過啟動畫面和首次執行時的問題。 |
| 引數 `-configdir:<folder>` | 放置設定的新資料夾，讓你自己的設定既不被讀取也不被變更。 |
| 引數 `-addindir:<folder>` | 從某個資料夾再載入一個增益集。選用。 |

挑一個沒有被使用的連接埠，等到代理程式回應 `GET /api/v1/agent/status`，然後再多等幾秒：啟動期間的要求可能讓 IDE 卡住。

## IDE 的動作 {#actions-of-the-ide}

IDE 提供超過 500 個自訂動作。`GET /api/v1/invoke/actions` 列出它們。名稱以 `od.` 開頭。這些頁面用到的部分如下：

| 動作 | 作用 |
|---|---|
| `od.new-solution-dialog`、`od.new-solution-dialog.create` | 開啟「新增專案」視窗，以及填寫並提交。 |
| `od.open-solution`、`od.open-file` | 開啟方案和檔案。 |
| `od.build-solution` | 建置並傳回錯誤。 |
| `od.run-project`、`od.run-output` | 執行啟動專案並讀取其主控台輸出。 |
| `od.debug.set-breakpoint`、`od.debug.start`、`od.debug.locals` | 偵錯。 |
| `od.menu.describe-path` | 列出某個 AddIn 樹狀路徑下的功能表項目，例如 `/SharpDevelop/Workbench/MainMenu/Build`。 |
| `od.unit-test.tree`、`od.unit-test.run` | 「單元測試」面板。 |
| `od.forms-designer.*`、`od.wpf-designer.*` | 操作視覺化設計工具。 |

以 `POST /api/v1/invoke/actions/<name>` 和內容 `{"args":[...]}` 呼叫動作。請檢查回應中的 `success` 和 `returnValue`；沒有訊息不代表成功。

IDE 的視窗和控制項樹狀結構在 `GET /api/v1/ui/tree`。其邊界是相對於視窗內容的座標。功能表和其他彈出視窗是獨立的 `PopupRoot` 型別節點。`GET /api/v1/ui/screenshot?id=<id>` 依 id 擷取視窗畫面。在 macOS 上它只顯示程式自己的視窗，而且螢幕鎖定時會得到空白圖片。

## IDE 中的租約 {#the-lease-in-the-ide}

IDE 和其他代理程式一樣要求租約：你沒有持有租約時，變更類要求會得到 "Another DevFlow session is driving this app" 的回應，即使沒有其他人持有。請見 [HTTP API](http-api.md#lease)。IDE 只在以 `OD_TEST_MODE=1` 啟動時才關閉這項檢查，文件的指令碼正是這樣做，所以它們從不取得租約。沒有設定該變數時，請先取得租約。
