<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 您的第一個網頁

寫一個小型 Web 伺服器，並在瀏覽器中開啟它的頁面。

這是 IDE 中的學習導覽**您的第一個網頁**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立 Web 專案 {#create}

選擇「ASP.NET Core Empty」，輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 撰寫頁面 {#write}

從「專案」面板開啟 Program.cs，將 app.MapGet 那一行換成這一行：

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. 執行程式 {#run}

按 F5。Web 伺服器會啟動，您的頁面會在瀏覽器中開啟。

IDE 中的按鈕：**開始偵錯**

## 4. 新增第二個位址 {#address}

按 Shift+F5 停止程式，在 app.Run 上方加入這一行：

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

再按 F5，並在瀏覽器的位址結尾加上 /time。每次載入頁面，都會顯示新的時間。然後將此步驟標示為已完成。

## 更多內容 {#read-more}

- [Web 專案](../web-projects.md)
