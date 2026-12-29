<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 立即試用 C#

不需要專案就能執行單行 C# 程式碼，也可以從檔案中傳送程式碼。

這是 IDE 中的學習導覽**立即試用 C#**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 開啟 C# Interactive {#open}

C# Interactive 在「終端機」面板中開啟，您輸入一行，它就執行一行。

IDE 中的按鈕：**C# Interactive**

## 2. 查看值 {#values}

輸入下面兩行，每行之後按 Enter：

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

第二行顯示 55。行尾不寫分號時，C# Interactive 會顯示這一行的值。

然後將此步驟標示為已完成。

## 3. 撰寫一個函式 {#function}

輸入下面這些行。沒有寫完的內容會在下一行繼續：

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

最後一行顯示 "cba"。您定義的內容在後面的行中可以繼續使用。

然後將此步驟標示為已完成。

## 4. 從檔案中傳送程式碼 {#send}

開啟一個 C# 檔案，選取幾行並按 Alt+Enter。C# Interactive 會執行它們。它不了解專案中的其他檔案，也不了解專案的套件。

然後將此步驟標示為已完成。

## 5. 了解命令 {#commands}

\#help 列出命令，#reset 清除所有內容，Tab 補全名稱，Alt+Up 找回之前輸入的內容，Ctrl+C 停止執行過久的程式碼。

然後將此步驟標示為已完成。

## 更多內容 {#read-more}

- [C# 和 F# 互動視窗](../interactive.md)
