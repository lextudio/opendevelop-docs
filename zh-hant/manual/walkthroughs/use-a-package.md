<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 使用 NuGet 套件

尋找他人撰寫的程式庫，把它新增到您的程式中並使用它。

這是 IDE 中的學習導覽**使用 NuGet 套件**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 建立程式 {#create}

選擇「檔案 > 新增 > 方案」。在視窗中選擇「主控台應用程式」（Console App），輸入名稱並建立方案。

## 2. 新增套件 {#add}

在「可用」索引標籤中搜尋 Humanizer.Core，選取「Humanizer Locale (en)」這一行。右側顯示識別碼 Humanizer.Core、套件的作者和授權。在這一行選擇「新增」。

IDE 中的按鈕：**管理套件**

## 3. 查看發生的變化 {#look}

在專案上按右鍵，選擇「編輯專案檔」。含有 PackageReference 的一行寫明了套件及其版本。每個建置該專案的人都會得到相同的套件。

然後將此步驟標示為已完成。

## 4. 使用它 {#use}

用下面這些行取代 Program.cs (Program.vb) 的內容：

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

然後將此步驟標示為已完成。

## 5. 執行程式 {#run}

按 F5。程式輸出「3 hours ago」和「5 cases」。

## 6. 保持更新 {#update}

「管理套件」的「已安裝」索引標籤列出專案的套件，也可以在那裡移除。「更新」索引標籤顯示較新的版本。

然後將此步驟標示為已完成。

## 更多內容 {#read-more}

- [NuGet 套件](../packages.md)
