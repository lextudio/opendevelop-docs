<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 讓 WPF 或 Windows Forms 程式在各個系統上執行

把使用 Microsoft WPF 或 Windows Forms 的程式移轉到 OpenAvalon。許多程式只需改一行。

這是 IDE 中的學習導覽**讓 WPF 或 Windows Forms 程式在各個系統上執行**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 準備程式 {#prepare}

先提交您的工作，以便可以退回。專案必須是 SDK 樣式，並以 .NET 10 或 .NET 11 為目標。較舊的程式要先在 Windows 上升級，並確認它仍能正常執行。然後將此步驟標示為已完成。

## 2. 改一行 {#line}

開啟方案。在「專案」面板中對專案按右鍵，選擇「編輯專案檔」。把第一行換成下面這一行，其他內容不變，然後儲存檔案：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.244">
```

## 3. 建置專案 {#build}

按 Ctrl+Shift+B。第一次建置會下載 OpenAvalon。您的 XAML 和程式碼保持不變。如果建置時回報錯誤，請查閱最後一步中的指南。然後將此步驟標示為已完成。

## 4. 查看設計 {#design}

開啟一個視窗或表單。設計檢視會顯示它，在 macOS 和 Linux 上也一樣。然後將此步驟標示為已完成。

## 5. 執行程式 {#run}

按 F5，逐一試用每個視窗。如果可以，也在另一個系統上試一試。

IDE 中的按鈕：**開始偵錯**

## 6. 接下來 {#more}

指南列出了需要更多工作的部分，例如直接呼叫 Windows 的程式碼和其他公司的控制項。

[開啟指南](../../ui-framework/migrating.md)

## 更多內容 {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
