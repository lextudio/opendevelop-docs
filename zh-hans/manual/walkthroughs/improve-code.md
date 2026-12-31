<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 阅读和改进代码

在代码中快速定位，在所有位置重命名一个方法，并让编辑器替你修改代码。

这是 IDE 中的学习导览**阅读和改进代码**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 创建程序 {#create}

创建一个 C# 控制台程序，用下面这些行替换 Program.cs 的内容：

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

## 2. 转到定义 {#definition}

按住 Ctrl，单击以 Console 开头的那一行中的 Sum。光标会移到这个方法。F12 也有同样的作用。

然后把这一步标记为已完成。

## 3. 查找使用的位置 {#references}

把光标放在 items 上，按 Shift+F12。“搜索结果”面板会列出解决方案中的每一处使用。双击即可转到该位置。

然后把这一步标记为已完成。

## 4. 重命名方法 {#rename}

把光标放在 Sum 上，按 Ctrl+R, Ctrl+R，输入 Total。解决方案中所有文件里的调用也会随之改变。

然后把这一步标记为已完成。

## 5. 使用灯泡 {#bulb}

把光标放在 foreach 上，会出现一个灯泡。单击它，查看编辑器可以替你做的修改，例如把循环改为 for 循环。Ctrl+Z 可以撤消修改。

然后把这一步标记为已完成。

## 6. 整理格式 {#format}

删除几行开头的空格，然后按 Ctrl+K, Ctrl+D，编辑器会恢复它们。在“工具 > 选项 > 文本编辑器 > 行为”中，可以设置为每次保存时都这样做。

然后把这一步标记为已完成。

## 更多内容 {#read-more}

- [编辑代码](../editor.md)
