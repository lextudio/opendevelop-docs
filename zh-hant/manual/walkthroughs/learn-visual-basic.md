<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 學習 Visual Basic

寫一個小程式，觀察它如何運作，再做一個有視窗的程式。

這是 IDE 中的學習導覽**學習 Visual Basic**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 建立主控台程式 {#create}

選擇「主控台應用程式」（Console App），把語言設為 VB，輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 寫下最初的幾行程式碼 {#write}

從「專案」面板開啟 Program.vb，用下面這些行取代其內容：

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. 執行程式 {#run}

按 F5。程式會在「終端機」面板詢問您的名字。按一下那裡，輸入名字並按 Enter。

IDE 中的按鈕：**開始偵錯**

## 4. 重複執行 {#loop}

在 End Sub 上方加上一個迴圈，再按 F5：

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

把 3 改成別的數字，看看有什麼變化。然後將此步驟標示為已完成。

## 5. 觀察程式的運作 {#breakpoint}

按一下迴圈內那一行左側的邊界以設定中斷點，然後按 F5。程式會停在那裡。將滑鼠指向 i 或 name 可查看它的值，按 F5 繼續執行。

## 6. 建立有視窗的程式 {#window}

按 Shift+F5 停止程式，然後再建立一個方案：選擇 OpenAvalon Windows Forms App，語言設為 VB。它可以在 Windows、macOS 和 Linux 上執行。

IDE 中的按鈕：**新增方案**

## 7. 讓按鈕做點事情 {#button}

開啟 Form1.vb，從「工具箱」面板把一個 Button 拖到表單上。按兩下它，編輯器會開啟處理按一下的方法。在 End Sub 上方寫下這一行，按 F5 並按一下您的按鈕：

```vb
        MessageBox.Show("Hello!")
```

## 8. 繼續學習 {#more}

手冊進一步介紹了如何用 Visual Basic 開發 WPF 和 Windows Forms 程式。

[開啟手冊](../vb-fsharp-desktop.md)

## 更多內容 {#read-more}

- [第一個專案](../first-project.md)
