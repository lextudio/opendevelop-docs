# Aspire

[Aspire](https://aspire.dev/) 會從一個 C# 專案（即 **AppHost**）啟動一組服務。Aspire 增益集能在 OpenDevelop 中建立這類應用程式，並用你自己的 `aspire` 命令列工具執行它們。

這個功能尚未發行。增益集位於 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 存放庫，沒有列在增益集管理器中。需要 OpenDevelop 6.0.0 RC4 或更新版本。[F5](#run-with-f5) 需要 6.0.0 RC5。

## 需要準備什麼 {#what-you-need}

- **Aspire CLI**。請見[安裝方式](https://aspire.dev/get-started/install-cli/)（英文）。我用的是 17.0.2 版。
- .NET SDK。
- 只有在容器中執行的資源（例如 Redis 快取）才需要 Docker 或 Podman。

OpenDevelop 依序在**工具 > 選項 > 工具 > Aspire** 中設定的路徑、環境變數 `OD_ASPIRE`、`PATH` 和常見的安裝資料夾中尋找 `aspire`。CLI 使用你在**工具 > 選項 > .NET SDK** 中選定的 .NET SDK。在你未信任的資料夾中，**Add Aspire Support**、**Run** 和 **Add an Integration** 不會執行。

## 開始使用 Aspire {#start-with-aspire}

**新的應用程式。** 選擇**檔案 > New Aspire App...**，或 Aspire 視窗中的同名按鈕。提供資料夾和名稱。OpenDevelop 會建立 Aspire 入門方案（一個 AppHost、服務預設值、一個 Web 前端和一個 API），開啟它並把 AppHost 設為啟動專案。第一次執行時還會下載範本。

**現有的方案。** 在方案或 Web 專案的捷徑功能表中選擇 **Add Aspire Support...**，然後選取要由 Aspire 啟動的專案。方案中會新增一個 AppHost 專案，並成為啟動專案。如果方案已經有 AppHost，專案會加入其中。你的服務專案不會被修改。要把一個服務連到另一個服務，請自行在 AppHost 的原始碼中使用 `WithReference`。

## 用 F5 執行 {#run-with-f5}

自 6.0.0 RC5 起。

以 AppHost 為啟動專案時，按 **F5** 會由 IDE 啟動 AppHost 及其 .NET 服務，不使用 `aspire` 命令。容器和其他程式仍由 Aspire 啟動。

- 偵錯器會附加到每一個有中斷點、或使用了有中斷點之程式庫的服務，而且是從程式啟動時就附加。如果 AppHost 有中斷點，也會偵錯 AppHost。沒有任何中斷點時，不偵錯任何東西，Aspire 視窗會說明這一點。
- 若只想偵錯一個專案，請在 Aspire 視窗中對它按一下滑鼠右鍵，選擇 **Debug This Project on F5**。
- 同時偵錯多個程式時，請見[偵錯多個程式](debugging.md#debug-several-programs)。
- **Ctrl+F5** 不帶偵錯器執行全部。**Shift+F5** 停止 AppHost 和所有服務。
- 位於方案之外的服務，或單一 C# 檔案，會執行但不會被偵錯。
- 瀏覽器不會自動開啟。請使用 Aspire 視窗中的 **Open the Aspire Dashboard**。
- AppHost 的輸出在「輸出」面板的 **Aspire** 分類中。如果你偵錯 AppHost，偵錯輸出也會包含它，其中帶有儀表板的登入權杖。分享該輸出前請先移除權杖。

## Aspire 視窗 {#the-aspire-window}

用**工具 > Aspire...** 開啟。工具列下方那一行顯示 CLI 版本、AppHost，以及它是否正在執行。

| 按鈕或功能表項目 | 作用 |
|---|---|
| **Run** | 在終端機中執行 `aspire run`。之後清單會顯示各資源的狀態、健康情況和端點。 |
| **Stop** | 停止 AppHost 及其資源。 |
| **Attach the Debugger** | 附加到選取的 .NET 專案。中斷點從那時起才有效，而不是從程式啟動時起。 |
| **Follow the Selected Resource's Logs** | 開啟一個顯示記錄的終端機索引標籤。 |
| **Add an Integration** | 在終端機中執行 `aspire add`。 |
| **Check Environment** | 執行 `aspire doctor`，並以訊息顯示結果。 |
| **Open the Aspire Dashboard** | 在瀏覽器中開啟儀表板。 |

資源的捷徑功能表還可以在瀏覽器中開啟它，以及啟動、停止、重新啟動或重新建置它。

## HTTPS 開發憑證 {#the-https-development-certificate}

**Run** 絕不會變更你的電腦所信任的內容。如果終端機顯示 HTTPS 開發憑證未受信任，而你想要信任它，請自行執行下列命令。系統會要求你輸入密碼。

```bash
aspire certs trust
```

## 機密 {#secrets}

`aspire describe` 命令會印出每個資源的完整環境變數，包括機密。把它的輸出複製到錯誤回報之前，請先閱讀檢查。

## 測試過的內容 {#what-was-tried}

在搭載 Apple 晶片的 macOS 上，以 OpenDevelop 6.0.0 RC4 和 Aspire CLI 17.0.2，沒有容器執行環境，透過 IDE 的自動化功能測試。檢查程式在 `tests/check-aspire.py`。

- 在含兩個 Web 專案的方案上執行 **Add Aspire Support**、**Run**、附加偵錯器並在中斷點停下，以及 **Stop**。
- **檔案 > New Aspire App**：以命令方式執行，並非用滑鼠點選。
- **Follow Logs** 和 **Add an Integration** 開啟了各自的終端機索引標籤。我沒有閱讀記錄，也沒有新增任何整合。

在 6.0.0 RC5 上，還測試了在兩個服務各設一個中斷點後按 F5：兩者都被偵錯並停在各自的行上，**Stop** 結束了它們。[用 F5 執行](#run-with-f5)的其餘部分沒有測試。

沒有測試的項目：建立新應用程式的按鈕、單一專案的功能表、儀表板和端點按鈕、**Check Environment** 的結果、啟動和停止單一資源、選項頁、容器中的資源、Windows 和 Linux。
