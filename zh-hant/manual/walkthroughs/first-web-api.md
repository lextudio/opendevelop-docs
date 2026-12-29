<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 撰寫 Web API

用 JSON 回應其他程式的要求，並偵錯一個要求。

這是 IDE 中的學習導覽**撰寫 Web API**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立 Web API {#create}

選擇 ASP.NET Core Web API，輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 新增一個位址 {#write}

從「專案」面板開啟 Program.cs，在 app.Run 上方加入這一行：

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

大括號中的部分取自位址，傳回的內容會變成 JSON。

## 3. 試一試 {#run}

按 F5。「終端機」面板顯示伺服器的位址，例如 `http://localhost:5241`。在結尾加上 /hello/Ada，然後在瀏覽器中開啟。回應中有問候語和時間。

IDE 中的按鈕：**開始偵錯**

## 4. 偵錯一個要求 {#breakpoint}

按 Shift+F5 停止程式。按一下您那一行中的 new，按 F9 在那裡設定中斷點，然後按 F5。在瀏覽器中重新載入該位址：程式會停下來，「區域變數」面板顯示 name。F5 會送出回應。

## 5. 向他人描述 API {#openapi}

程式執行時，在瀏覽器中開啟 /openapi/v1.json。這份文件列出所有位址及其參數，其他工具可以讀取它。副檔名為 .http 的檔案中有範例要求。

然後將此步驟標示為已完成。

## 更多內容 {#read-more}

- [Web 專案](../web-projects.md)
