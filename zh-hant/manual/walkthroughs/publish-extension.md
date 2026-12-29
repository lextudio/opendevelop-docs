<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 發佈增益集

封裝您的增益集，測試套件，並讓其他人從 GitHub 安裝它。

這是 IDE 中的學習導覽**發佈增益集**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 開啟您的增益集 {#open}

開啟一個可以正常運作的增益集的方案。「撰寫簡單的增益集」學習導覽介紹如何撰寫。

## 2. 封裝 {#pack}

在專案上按右鍵，選擇「在終端機中開啟」，輸入這個命令：

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

bin/odaddin 資料夾中現在有一個以專案名稱命名、副檔名為 .odaddin 的檔案。

然後將此步驟標示為已完成。

## 3. 測試套件 {#test}

開啟「工具 > 增益集管理器」，選擇「從歸檔安裝」並選取該檔案。重新啟動 OpenDevelop，像使用者那樣試用您的增益集。

然後將此步驟標示為已完成。

## 4. 在 GitHub 上發佈 {#release}

把程式碼放進公開的 GitHub 存放庫。在網站上或用 GitHub CLI 建立標籤為 v1.0.0 的發行，並附上該檔案：

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

標籤必須與套件的版本一致。

然後將此步驟標示為已完成。

## 5. 告訴別人如何安裝 {#users}

使用者在「工具 > 選項 > 增益集 > 受信任的存放庫」中以「擁有者/名稱」的形式輸入您的存放庫。之後增益集管理器就會提供您的增益集及其更新。增益集擁有使用者的全部權限，所以請說明您是誰。

然後將此步驟標示為已完成。

## 6. 繼續學習 {#more}

指南列出了版本規則和其他發佈方式。

[開啟指南](../../extensibility/publishing.md)

## 更多內容 {#read-more}

- [增益集](../addins.md)
