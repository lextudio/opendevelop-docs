<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 翻譯一個程式

把程式的文字放在獨立的檔案中，並用翻譯工具翻譯它們。

這是 IDE 中的學習導覽**翻譯一個程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立程式 {#create}

選擇「檔案 > 新增 > 方案」。在視窗中選擇「主控台應用程式」（Console App），輸入名稱並建立方案。

## 2. 把文字放進檔案 {#texts}

在專案上按右鍵，選擇「新增 > 新增項目」，建立一個名為 Text.resx 的空資源檔案。以文字方式開啟它，在 \</root> 上方加入下面這些行：

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

然後將此步驟標示為已完成。

## 3. 新增一種語言 {#language}

再建立一個名為 Text.fr.resx 的空資源檔案。.resx 前面的字母表示語言；fr 是法文。

然後將此步驟標示為已完成。

## 4. 翻譯 {#translate}

開啟 Text.fr.resx，選擇「翻譯」索引標籤。Greeting 顯示為「未翻譯」。選取它，寫入譯文並儲存檔案：

```text
Bonjour, {0} !
```

如果漏掉大括號中的部分，翻譯工具會回報問題。

然後將此步驟標示為已完成。

## 5. 使用譯文 {#run}

用下面這些行取代 Program.cs (Program.vb) 的內容，然後按 F5。程式會用法文問候：

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

如果沒有含 CurrentUICulture 的那一行，程式會使用系統的語言。

## 6. 繼續學習 {#more}

翻譯專案把許多檔案中的文字放在一份清單中，保持術語一致，並記錄由誰校閱。

[開啟手冊](../translation-projects.md)

## 更多內容 {#read-more}

- [翻譯 .resx 檔案](../translator.md)
