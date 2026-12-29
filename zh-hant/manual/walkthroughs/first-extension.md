<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 撰寫簡單的增益集

在 OpenDevelop 的「工具」功能表中加入您自己的命令。

這是 IDE 中的學習導覽**撰寫簡單的增益集**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立增益集專案 {#create}

選擇「OpenDevelop Extension」，輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 查看命令 {#look}

從「專案」面板開啟 HelloCommand.cs。\[Contribution\] 告訴建置程序：這個類別會在 IDE 中加入內容。CommandConfiguration 包含命令的名稱及其功能表。使用者選擇該命令時會執行 ExecuteCommandAsync。

## 3. 變更訊息 {#change}

在 ExecuteCommandAsync 中，將 "Hello from" 換成您自己的文字。

## 4. 試用增益集 {#run}

按 F5。第二個 OpenDevelop 會啟動，其中載入您的增益集，並使用獨立的設定。在它的「工具」功能表中選擇您的命令。

IDE 中的按鈕：**開始偵錯**

## 5. 偵錯增益集 {#breakpoint}

按一下以 "string document" 開頭那一行左側的邊界以設定中斷點，然後在第二個 OpenDevelop 中再次選擇您的命令。第一個會顯示停下的位置。

## 6. 接下來 {#more}

指南說明如何加入工具視窗、選項、編輯器功能和多語言文字，以及如何發佈您的增益集。

[開啟指南](../../extensibility/getting-started.md)
