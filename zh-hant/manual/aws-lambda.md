# AWS Lambda

AWS Lambda 增益集會顯示 AWS 命令列工具（`aws`）的狀態，列出你的 Lambda 函式及其記錄，並把專案部署到 Lambda。它是 `aws` 和 `dotnet lambda` 的前端：兩者都不包含，也絕不會要求或儲存密碼、金鑰或權杖。

> **全新的預覽版。**這個增益集包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 發行版本中，適用於 OpenDevelop 6.0.0 及更新版本。請依照[額外的增益集](extra-addins.md)的說明，從**增益集管理器**安裝。

## 事前準備 {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)，需已登入（例如用 `aws sso login`）並設定預設區域。增益集會在 `PATH` 和常見的安裝資料夾中尋找 `aws`。
- 若要部署：需要 **Amazon.Lambda.Tools** 全域工具（`dotnet tool install -g Amazon.Lambda.Tools`）、一個供函式使用的現有 IAM 角色，而且你開啟的專案資料夾必須是受信任的資料夾。即使用量仍在免費額度內，Lambda 仍是計費服務。

## 告訴 OpenDevelop aws 在哪裡 {#tell-opendevelop-where-aws-is}

如果 `aws` 安裝在增益集不會搜尋的位置，請在**工具 > 選項 > 工具 > AWS Lambda** 中選擇它。該頁會顯示自動搜尋找到的結果。你指定的檔案是唯一使用的對象：如果它不存在，視窗會如實告知。

## 查看你的函式 {#look-at-your-functions}

1. 選擇**工具 > AWS Lambda...**。視窗會顯示 `aws` 版本、帳戶、區域，以及你以什麼身分登入。
2. 如果沒有身分，選擇 **Sign In (SSO)...**。它會在**終端機**面板中執行 `aws sso login`。
3. 清單顯示該區域的 Lambda 函式。選取其中一個可查看其執行階段、狀態、記憶體和 ARN；用 **Logs** 在**輸出**視窗中列出最近一小時的記錄，或用 **Copy ARN** 複製 ARN。

當 `aws` 回報錯誤時，例如缺少權限，視窗底部會顯示它的訊息。

## 部署專案 {#deploy-a-project}

在**專案**面板中選取專案，然後選擇**工具 > Deploy to Lambda...**。增益集會詢問函式名稱、區域，以及 IAM 角色的**名稱**（不是它的 ARN），顯示將執行的完整 `dotnet lambda deploy-function` 命令和會使用的帳戶，在你確認後於**終端機**面板中執行。增益集不會建立角色，也看不到執行結果：之後請選擇 **Refresh**。

## 測試過的內容 {#what-was-tried}

視窗、函式清單、記錄和錯誤行，是在 macOS 上的 OpenDevelop 6.0 中，搭配一個回傳固定答案的 `aws` 替身測試的。真正的 `aws` 和 `dotnet lambda` 的輸出**沒有**檢查過：那台電腦上沒有安裝它們，所以剖析方式是依照 AWS 的文件。**Deploy to Lambda...** 沒有實際對 AWS 執行過。Windows 和 Linux 沒有測試過。
