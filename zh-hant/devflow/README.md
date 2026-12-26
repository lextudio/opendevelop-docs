# DevFlow

DevFlow 讓程式或指令碼能查看並操作執行中的桌面應用程式：讀取它的控制項樹狀結構、擷取畫面、點按、輸入文字，以及呼叫應用程式為此提供的函式。OpenDevelop 用它來測試自己，它也能用在你自己的應用程式上。

## 運作方式 {#how-it-works}

包含 DevFlow **代理程式**的應用程式會在本機啟動一個小型網頁伺服器。伺服器以 JSON 回應 HTTP 要求。任何能傳送 HTTP 要求的東西都可以使用它：Shell 指令碼、測試，或 AI 程式設計助理。伺服器在 `localhost` 上監聽；它不是為了讓其他電腦存取而設計的。

組成部分如下：

| 部分 | 作用 |
|---|---|
| 代理程式 | 你加到應用程式中的 NuGet 套件。它承載網頁伺服器，並認識你的 UI 架構。 |
| HTTP API | 代理程式回應的要求。請見 [HTTP API](http-api.md)。 |
| 自訂動作 | 你自己程式碼中標記過的函式，讓呼叫端可以依名稱叫用。 |
| Driver | HTTP API 的 .NET 用戶端程式庫。 |
| 命令列工具 | 包裝該 API 的 `devflow` 命令。每個 UI 架構有自己的工具。 |
| Inspector 與 broker | 在瀏覽器中檢視執行中應用程式的介面，以及在機器上尋找代理程式的背景服務。 |

各頁會說明每個要求是否為撰寫該頁而實際執行過。命令列工具、inspector 和 broker 完全沒有測試。

## 代理程式 {#the-agents}

每個 UI 架構各有一個代理程式套件。原始碼在 [ui-labs 存放庫](https://github.com/lextudio/ui-labs)。

| 套件 | 適用於 |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | 微軟 WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | 微軟 Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon（WPF） |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon（Windows Forms） |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform 和 WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

它們都回應相同的要求，所以能用於其中一個的指令碼，也能用於其他代理程式。

## 接下來 {#where-to-go-next}

- [在你的應用程式中加入 DevFlow](add-to-your-app.md)：套件、三行程式碼，以及第一個要求。
- [HTTP API](http-api.md)：所有要求，以及呼叫端在變更任何東西之前所需的租約。
- [自動化操作 OpenDevelop](opendevelop.md)：為指令碼啟動 IDE，並使用它提供的動作。
