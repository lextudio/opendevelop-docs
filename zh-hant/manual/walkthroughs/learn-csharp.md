<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 學習 C#

寫一個小程式，執行它，再一步步觀察它如何運作。

這是 IDE 中的學習導覽**學習 C#**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 建立主控台程式 {#create}

選擇「主控台應用程式」（Console App），輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 寫下最初的幾行程式碼 {#write}

從「專案」面板開啟 Program.cs，將內容換成這幾行：

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. 執行程式 {#run}

按 F5。程式會在「終端機」面板詢問您的名字。按一下那裡，輸入名字並按 Enter。

IDE 中的按鈕：**開始偵錯**

## 4. 重複執行 {#loop}

在結尾加上一個迴圈，再按 F5：

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

把 3 改成別的數字，看看有什麼變化。然後將此步驟標示為已完成。

## 5. 觀察程式的運作 {#breakpoint}

按一下迴圈內那一行左側的邊界以設定中斷點，然後按 F5。程式會停在那裡。將滑鼠指向 i 或 name 可查看它的值，按 F5 繼續執行。

## 6. 繼續學習 {#more}

Microsoft 的 C# 導覽會一步步說明這個語言。其中的範例可以直接在這個專案裡試。

[開啟 C# 導覽](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## 更多內容 {#read-more}

- [第一個專案](../first-project.md)
- [偵錯](../debugging.md)
- [網頁版 OpenDevelop](../web.md#learn-csharp)
