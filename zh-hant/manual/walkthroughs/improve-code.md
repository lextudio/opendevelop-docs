<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 閱讀和改進程式碼

在程式碼中快速定位，在所有位置重新命名一個方法，並讓編輯器替您修改程式碼。

這是 IDE 中的學習導覽**閱讀和改進程式碼**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。

## 1. 建立程式 {#create}

建立一個 C# 主控台程式，用下面這些行取代 Program.cs 的內容：

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. 移至定義 {#definition}

按住 Ctrl，按一下以 Console 開頭的那一行中的 Sum。游標會移到這個方法。F12 也有同樣的作用。

然後將此步驟標示為已完成。

## 3. 尋找使用的位置 {#references}

把游標放在 items 上，按 Shift+F12。「搜尋結果」面板會列出方案中的每一處使用。按兩下即可移至該位置。

然後將此步驟標示為已完成。

## 4. 重新命名方法 {#rename}

把游標放在 Sum 上，按 Ctrl+R, Ctrl+R，輸入 Total。方案中所有檔案裡的呼叫也會隨之改變。

然後將此步驟標示為已完成。

## 5. 使用燈泡 {#bulb}

把游標放在 foreach 上，會出現一個燈泡。按一下它，查看編輯器可以替您做的修改，例如把迴圈改為 for 迴圈。Ctrl+Z 可以復原修改。

然後將此步驟標示為已完成。

## 6. 整理格式 {#format}

刪除幾行開頭的空格，然後按 Ctrl+K, Ctrl+D，編輯器會恢復它們。在「工具 > 選項 > 文字編輯器 > 行為」中，可以設定為每次儲存時都這樣做。

然後將此步驟標示為已完成。

## 更多內容 {#read-more}

- [編輯程式碼](../editor.md)
