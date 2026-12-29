<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 您的第一個 WPF 程式

設計一個視窗，讓按鈕做點事情，再為它偵錯。

這是 IDE 中的學習導覽**您的第一個 WPF 程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 建立 WPF 專案 {#create}

選擇一個 WPF 應用程式範本，輸入名稱並建立方案。「OpenAvalon WPF Application」可在 Windows、macOS 和 Linux 上執行。

IDE 中的按鈕：**新增方案**

## 2. 設計視窗 {#design}

開啟 MainWindow.xaml。從「工具箱」面板將一個 Button 拖到視窗上，並在「屬性」面板中變更它的 Content。

## 3. 讓按鈕做點事情 {#code}

在設計工具中按兩下該按鈕，編輯器會開啟它的 Click 處理常式。在其中寫入這一行：

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. 執行程式 {#run}

按 F5，然後在開啟的視窗中按一下您的按鈕。

IDE 中的按鈕：**開始偵錯**

## 5. 在中斷點停下 {#breakpoint}

按一下 MessageBox.Show 那一行左側的邊界以設定中斷點。按 F5 並再次按一下按鈕：程式會停在這一行。F5 繼續執行，F10 執行到下一行。

## 更多內容 {#read-more}

- [視覺化設計工具](../designers.md)
- [用 Visual Basic 和 F# 開發 WPF 與 Windows Forms](../vb-fsharp-desktop.md)
- [你的第一個 OpenAvalon 程式](../../ui-framework/first-program.md)
