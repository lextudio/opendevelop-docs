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

## 6. 打开 XAML 源生成器 {#generator}

接下来两步需要 C# 和 OpenAvalon 的 XAML 源生成器，它在生成项目时把 XAML 编译成 C#。Visual Basic 项目或使用 Microsoft WPF 的项目请跳过这两步。

在“项目”面板中右键单击项目，选择“编辑项目文件”。在 \<PropertyGroup> 中添加下面这一行，然后保存文件：

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

该生成器目前是预览版。

## 7. 在 XAML 中写 C# {#expression}

在 MainWindow.xaml 中，在 \</StackPanel> 上方添加这一行：

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

\{= 后面的内容是一个 C# 表达式。它只在创建窗口时计算一次；会变化的值请使用绑定。

然后将此步骤标记为已完成。

## 8. 用 x:Bind 绑定 {#xbind}

在窗口的代码中，向窗口类添加下面几行：

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

在 MainWindow.xaml 中，在 \</StackPanel> 上方添加这几行：

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind 从窗口本身读取数据，而不是从它的 DataContext，并且可以为事件调用方法。生成时会检查它：如果把 UserName 写错，生成会停止并指出所在的行。默认只读取一次；会变化的值请添加 Mode=OneWay。

然后将此步骤标记为已完成。

## 9. 运行程序 {#run}

按 F5。在文本框中输入，下面的文本会随之变化。列表显示 Basil 和 Mint。完成最后三步后，你还会看到星期几和你的用户名，按钮会清空输入框。

IDE 中的按钮：**开始调试**

## 更多内容 {#read-more}

- [可视化设计器](../designers.md)
- [第一个 OpenAvalon 程序](../../ui-framework/first-program.md)
