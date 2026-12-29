# 增益集

增益集為 OpenDevelop 增加功能，例如設計工具或某種語言。OpenDevelop 隨附許多增益集。**增益集管理器**可安裝更多，也能更新和移除它們。

用**工具 > 增益集管理器**開啟它。

![增益集管理器](images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[發佈增益集](walkthroughs/publish-extension.md)。
<!-- /walkthroughs -->

## 清單 {#the-lists}

管理器有三個清單：

- **已安裝**顯示你安裝的增益集。勾選**顯示預安裝增益集**可同時看到 OpenDevelop 隨附的增益集。
- **可用**顯示可以安裝的增益集。
- **更新**顯示你已有增益集的較新版本。

在**搜尋**方塊中輸入文字可篩選清單。

## 安裝增益集 {#install-an-addin}

在**可用**中選取增益集，然後選擇**安裝**。要從檔案安裝增益集，請選擇**從歸檔安裝**，並選取它的 `.odaddin` 或 `.addin` 檔案。直接在 OpenDevelop 中開啟 `.odaddin` 檔案時，也會詢問是否安裝；這一點我沒有試過。變更在重新啟動 OpenDevelop 後生效。用**停用**關閉增益集，用**解除安裝**移除它。

## 增益集從哪裡來 {#where-addins-come-from}

管理器列出你信任的存放庫在 GitHub 上發行的增益集。OpenDevelop 6.0 一開始就信任 `lextudio/opendevelop-addins`。其他存放庫請在**工具 > 選項 > 增益集 > 受信任的存放庫**中以 `owner/repository` 加入。**工具 > 選項 > 增益集 > 一般**中有自動檢查更新的選項。

增益集在 OpenDevelop 內以你的全部權限執行，所以它能做你能做的任何事。只信任你認識作者的存放庫。

不支援你系統的增益集，安裝時會遭到拒絕，訊息會列出支援的系統。

## 來自 opendevelop-addins 存放庫的增益集 {#addins-from-the-opendevelop-addins-repository}

`lextudio/opendevelop-addins` 存放庫發行 OpenDevelop 套件中沒有附帶的增益集，例如 HTTP 用戶端、分析工具、程式碼覆寫率、C++ 專案和 Workflow Designer。它們比 OpenDevelop 隨附的增益集較不穩定，獲得的支援也較少。[額外的增益集（預覽）](extra-addins.md)列出它們以及試用時看到的結果。

## 撰寫自己的增益集 {#write-your-own}

請見[擴充性指南](../extensibility/README.md)。
