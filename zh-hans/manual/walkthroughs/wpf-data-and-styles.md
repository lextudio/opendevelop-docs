<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 在 WPF 窗口中显示数据

把控件绑定到数据，为它们设置统一的外观，并显示一个列表。

这是 IDE 中的学习导览**在 WPF 窗口中显示数据**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 新建 WPF 项目 {#create}

选择一个 WPF 应用程序模板，输入名称并创建解决方案。OpenAvalon WPF Application 可在 Windows、macOS 和 Linux 上运行。

IDE 中的按钮：**新建解决方案**

## 2. 把一个控件绑定到另一个控件 {#bind}

打开 MainWindow.xaml，在 \<Grid> 和 \</Grid> 之间写入下面这些行：

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

绑定把属性和数据连接起来；在这里，文本会跟随上面文本框中的输入而变化。

## 3. 为所有文本设置相同的外观 {#style}

在 \<Grid> 上方加入下面这些行：

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

没有名称的样式对您放在窗口中的每个 TextBlock 都有效。后面要添加的列表有自己的模板，这个样式对它不起作用。设计视图会立即显示变化。

然后把这一步标记为已完成。

## 4. 为窗口提供数据 {#data}

打开窗口的代码。在 C# 中，把这些行加在 InitializeComponent 下方；在 Visual Basic 中，把它们加在类里面。

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

窗口中的控件会在窗口的 DataContext 中查找数据。

然后把这一步标记为已完成。

## 5. 在列表中显示 {#list}

在 MainWindow.xaml 中，在 \</StackPanel> 上方加入下面这些行：

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

模板说明一个条目的外观。由于程序没有运行，列表在设计器中是空的。

然后把这一步标记为已完成。

## 6. 运行程序 {#run}

按 F5。在文本框中输入，下面的文本会随之变化。列表显示 Basil 和 Mint。

IDE 中的按钮：**开始调试**

## 更多内容 {#read-more}

- [可视化设计器](../designers.md)
- [第一个 OpenAvalon 程序](../../ui-framework/first-program.md)
