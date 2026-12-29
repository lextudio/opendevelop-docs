<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 用範本產生程式碼

讓 T4 範本撰寫那些手寫起來很繁瑣的程式碼。

這是 IDE 中的學習導覽**用範本產生程式碼**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立程式 {#create}

選擇「檔案 > 新增 > 方案」。在視窗中選擇「主控台應用程式」（Console App），輸入名稱並建立方案。

## 2. 撰寫範本 {#template}

在「專案」面板中的專案上按右鍵，選擇「新增 > 新增項目」。選擇「Text Template (.tt)」，名稱為 Planets.tt，然後用下面這些行取代檔案的內容：

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

\<# 和 #> 之間的內容是會執行的 C# 程式碼，其他內容都會寫入結果。

儲存檔案，然後將此步驟標示為已完成。

## 3. 執行範本 {#process}

這個命令會執行方案中的所有範本，並在 Planets.tt 旁邊寫入 Planets.cs。儲存範本也有同樣的作用。

IDE 中的按鈕：**處理 T4 範本**

## 4. 使用產生的程式碼 {#use}

用這一行取代 Program.cs 的內容，然後按 F5。程式輸出 Earth：

```csharp
Console.WriteLine(Planets.Earth);
```

在範本中加入一顆行星並儲存，類別中也會有它。請勿手動修改 Planets.cs。

## 更多內容 {#read-more}

- [文字範本（T4）](../text-templates.md)
