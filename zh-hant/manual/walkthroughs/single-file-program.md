<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 單一檔案的 C#

撰寫、執行並偵錯一個沒有專案的程式。

這是 IDE 中的學習導覽**單一檔案的 C#**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立檔案 {#create}

選擇「C# File-Based App」，並在空資料夾中將檔案儲存為 hello.cs。

IDE 中的按鈕：**新增檔案**

## 2. 撰寫程式 {#write}

將檔案內容換成下列幾行並儲存：

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. 執行程式 {#run}

在編輯器中按右鍵並選擇「執行以檔案為基礎的應用程式」，或使用這個按鈕。輸出會顯示在「終端機」面板。

IDE 中的按鈕：**執行以檔案為基礎的應用程式**

## 4. 在中斷點停下 {#breakpoint}

按一下 Console.WriteLine 那一行左側的邊界以設定中斷點，然後用這個按鈕啟動偵錯工具。程式停下後，在「區域變數」面板（檢視 > 偵錯 > 區域變數）查看 i 和 name。F10 移到下一行，F5 繼續執行。

IDE 中的按鈕：**偵錯以檔案為基礎的應用程式**

## 5. 傳入引數 {#arguments}

選擇「偵錯 > 以檔案為基礎的應用程式啟動設定」。在開啟的檔案中設定引數，儲存後再次執行程式：

```json
"commandLineArgs": "Ada"
```

## 6. 使用 NuGet 套件 {#package}

將這兩行放在 hello.cs 的開頭：

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

在結尾加上這一行，然後再次執行程式：

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. 轉換成專案 {#convert}

當程式大到一個檔案放不下時，這個按鈕會在旁邊的資料夾中產生專案。原本的檔案維持不變。

IDE 中的按鈕：**將以檔案為基礎的應用程式轉換為專案**

## 更多內容 {#read-more}

- [不用專案的 C# 檔案](../../features/csharp-scripts.md)
- [專案與方案](../projects.md#file-based-apps)
