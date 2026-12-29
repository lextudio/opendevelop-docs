<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 查看沒有原始碼的程式碼

閱讀一個程式庫的運作方式，並用偵錯工具進入其中。

這是 IDE 中的學習導覽**查看沒有原始碼的程式碼**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立程式 {#create}

建立一個主控台程式，用下面這些行取代 Program.cs (Program.vb) 的內容：

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. 開啟程式庫的程式碼 {#open}

按住 Ctrl，按一下 Join。OpenDevelop 會把已編譯的 .NET 程式庫還原為 C#，並開啟這個方法。索引標籤上有一把鎖：您可以閱讀這些程式碼，但不能修改。這個程式庫很大，第一次需要等一會兒。

然後將此步驟標示為已完成。

## 3. 在其中瀏覽 {#browse}

「專案」面板把這個程式庫顯示為唯讀專案，其中有命名空間和類型。「移至定義」和「尋找參考」與在您自己的程式碼中一樣可用。在方法上按右鍵並選擇「顯示 IL」，可以查看它的中繼語言。

然後將此步驟標示為已完成。

## 4. 允許進入程式庫 {#justmycode}

開啟「工具 > 選項 > 偵錯」，關閉「使用"僅我的程式碼"特性步進偵錯」。它讓偵錯工具只停在您自己的程式碼中，所以之後請重新開啟。

然後將此步驟標示為已完成。

## 5. 進入程式庫中 {#step}

按一下 Join 那一行左側的邊界設定中斷點，然後按 F5。程式停下後，F11 進入程式庫中，Shift+F11 返回。第一次進入程式庫時，可能需要一分鐘或更久。

## 6. 開啟任意 .NET 檔案 {#assembly}

選擇一個 .dll、.exe 或 NuGet 套件，不需要方案。它的右鍵功能表中的「另存為 C# 專案」會把所有程式碼寫入一個資料夾。

IDE 中的按鈕：**開啟組件**

## 更多內容 {#read-more}

- [閱讀沒有原始碼的組件](../assemblies.md)
- [偵錯](../debugging.md#decompiled-code)
- [用 OpenDevelop 取代 ILSpy](../ilspy.md)
