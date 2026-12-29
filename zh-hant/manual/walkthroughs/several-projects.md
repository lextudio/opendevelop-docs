<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 使用多個專案

把程式碼放進獨立的程式庫，再從您的程式中使用它。

這是 IDE 中的學習導覽**使用多個專案**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立程式 {#create}

選擇「主控台應用程式」（Console App），輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 新增類別庫 {#library}

在「專案」面板中的方案上按右鍵，選擇「新增 > 新增專案」。選擇「類別庫」（Class Library），名稱為 Greetings。它的 .NET 版本不能比程式的版本新。

然後將此步驟標示為已完成。

## 3. 在程式庫中撰寫一個類別 {#class}

開啟 Greetings 的 Class1.cs（Class1.vb），用下面這些行取代其內容：

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public 使其他專案也能看到它。

然後將此步驟標示為已完成。

## 4. 新增參考 {#reference}

在您的程式專案上按右鍵，選擇「新增參考」。在「專案」索引標籤中勾選 Greetings，然後選擇「新增」。

然後將此步驟標示為已完成。

## 5. 使用這個程式庫 {#use}

用下面這些行取代 Program.cs (Program.vb) 的內容：

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

然後將此步驟標示為已完成。

## 6. 執行程式 {#run}

按 F5。由於程式參考了 Greetings，OpenDevelop 會先建置 Greetings，再啟動程式。要啟動其他專案，請在它上面按右鍵並選擇「設為啟動專案」。

IDE 中的按鈕：**開始偵錯**

## 更多內容 {#read-more}

- [一個方案中的多個專案](../several-projects.md)
- [專案與方案](../projects.md)
