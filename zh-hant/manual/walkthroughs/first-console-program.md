<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 您的第一個主控台程式

寫一個猜數字遊戲，玩一玩，再看看它的內部。

這是 IDE 中的學習導覽**您的第一個主控台程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 建立主控台程式 {#create}

選擇「主控台應用程式」（Console App），輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 撰寫遊戲 {#write}

從「專案」面板開啟 Program.cs，將內容換成這幾行：

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("1 到 10 之間的數字：");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "太小了" : guess > secret ? "太大了" : "猜對了！");
}
```

## 3. 執行程式 {#run}

按 F5。程式會在「終端機」面板請您輸入一個數字。按一下那裡，輸入數字並按 Enter，直到猜對為止。

IDE 中的按鈕：**開始偵錯**

## 4. 在中斷點停下 {#breakpoint}

按一下 int.TryParse 那一行左側的邊界以設定中斷點，然後按 F5。程式會停在這一行。將滑鼠指向 secret，還沒猜就能知道答案。F5 繼續執行，F10 執行到下一行。

## 更多內容 {#read-more}

- [第一個專案](../first-project.md)
- [偵錯](../debugging.md)
