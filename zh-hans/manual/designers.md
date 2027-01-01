# 可视化设计器

设计器按实际外观显示窗口或窗体，并把它放在代码旁边。OpenDevelop 为 WPF 程序的 XAML 文件提供一个设计器，为 Windows 窗体提供另一个。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个 WPF 程序](walkthroughs/first-wpf-program.md)、[在 WPF 窗口中显示数据](walkthroughs/wpf-data-and-styles.md)、[第一个 Windows Forms 程序](walkthroughs/first-windows-forms-program.md)。
<!-- /walkthroughs -->

## 设计视图 {#the-design-view}

打开 `.xaml` 文件或窗体的主文件时，编辑器分为两部分：上面是设计图，下面是代码。设计图下方的选项卡用来在两个视图之间切换。选项卡上方有一行说明是哪个设计器绘制了画面，例如“由 OpenAvalon 设计宿主渲染”。

![一个窗口的设计视图，下方是它的 XAML](images/designer.png)

设计图上方的工具栏可以缩放画面。在**视图**菜单中选择**属性**可以查看所选元素的属性。**视图 > 大纲**以树形显示各个元素。

### 让其中一部分更大 {#split-bar}

带标签的分隔条位于设计图和代码之间。拖动它，可以让其中一部分更大。分隔条上的按钮可以交换两个部分、把第二个部分移到单独的窗口、改为左右并排或上下排列，以及折叠第二个部分。这一点我还没有试过。

### 在设计图旁边输入 XAML {#live-design}

WPF 窗口的设计图会跟随你在下方输入的 XAML，在最后一次按键约半秒后更新。设计图中的修改会立即出现在 XAML 中。生成之后，打开着的设计图也会显示修改过的控件。

XAML 有错误时，会保留上一次完整的设计图，状态行会说明哪里有错。在 XAML 改正之前，你不能在设计图中做任何修改。文件会保留你输入的内容。

以上这些我还没有试过。

::: warning 请从 6.0.0 更新
在 6.0.0 中，单击**设计**标签后输入的文字，保存后可能不在文件里。6.0.1 修复了这个问题。请参阅[更新](installation.md#updates)。
:::

## WPF 程序 {#wpf-programs}

在 Windows 上，使用微软 WPF 的程序由微软自己的设计宿主绘制。macOS 和 Linux 上没有这个宿主，所以设计视图会提示该项目使用微软 WPF，而它只能在 Windows 上运行。使用 OpenAvalon 的程序在所有系统上都能绘制。参见[迁移 WPF 或 Windows 窗体程序](../ui-framework/migrating.md)和[第一个 OpenAvalon 程序](../ui-framework/first-program.md)。

## Windows 窗体程序 {#windows-forms-programs}

窗体由 OpenAvalon 的设计宿主绘制。选项卡是**设计**和**源代码**。为微软 Windows 窗体编写的窗体，请参见[迁移 WPF 或 Windows 窗体程序](../ui-framework/migrating.md#windows-forms)。

## 编辑窗口或窗体 {#edit-a-window-or-a-form}

OpenDevelop 本身就是一个 OpenAvalon 程序，而 OpenAvalon 是在所有系统上都能工作的设计器。下面的步骤用 OpenAvalon 窗口试过；Windows 窗体的差异在后面说明。只在 Windows 上存在的微软 WPF 和微软 Windows 窗体设计器没有试过。

1. 显示**工具箱**面板。它列出可以添加的控件，分组与 Visual Studio 相同：WPF 窗口有**常用 WPF 控件**和**所有 WPF 控件**，你自己的项目和它引用的项目中的控件排在最前面。滚动列表，或者在顶部的框中输入内容缩小范围。
2. 把控件从面板拖到设计图上。设计器会在 XAML 中添加一个元素并选中它。也有[其他方法](#place-a-control)。
3. 在设计图中单击元素将其选中，或者在**视图 > 大纲**中选择它。**属性**面板显示它的属性。修改某个属性，例如按钮的 `Content`，XAML 随之改变。单击所绘窗口的标题栏会选中窗口本身，单击设计图旁边的空白处会取消选择。
4. 按属性面板中的闪电按钮列出元素的事件。双击名称 `Click`，设计器会在 XAML 中添加 `Click="Button_Click"`，在 `MainWindow.xaml.cs` 中添加一个空的 `Button_Click` 方法，并打开这个方法。想[自己命名](#event-names)时，在事件旁边输入名称，然后按 Enter。
5. 保存文件。修改都在源文件里，可以在 **XAML** 选项卡中查看。

从 OpenDevelop 6.0.2 起，所选元素中未锚定的一边会以灰色显示它到容器或 Grid 单元格边缘的距离。

![OpenAvalon 窗口旁边的工具箱面板](images/designer-tools.png)

新控件的大小与它的类型相称：按钮宽 75、高 23，写在 XAML 中；标签和复选框不写大小，由文字决定。我在 macOS 上用 6.0.0 的测试版，通过 IDE 的自动化功能试过，也试了文本框和列表框。

<a id="place-a-control"></a>**添加控件的其他方法。** 在工具箱面板中选中控件，然后在设计图中单击，控件会以通常的大小放在那里；也可以用鼠标画出它的范围。按 Esc 放弃选择。在工具箱面板中双击控件或按 Enter，会把它加入选中的容器。这些方法也适用于窗体。我还没有试过。

**属性面板中更方便的取值方式。**这适用于 WPF 窗口。我在 Apple 芯片的 macOS 上，用开发版通过 IDE 的自动化功能试过。

- `FontWeight`、`FontStyle`、`FontStretch`、`Cursor`、`TextDecorations`，以及可以为空的属性（例如复选框的 `IsChecked`），有一个列出已知值的下拉列表。你仍然可以直接输入，例如粗细值 `450`。
- `FontFamily` 列出已安装的字体，每个名称都用该字体本身显示。`TextDecorations` 的各项会显示对应的线条。
- `Grid` 的 `RowDefinitions` 和 `ColumnDefinitions` 把各行或各列的尺寸显示为文本，例如 `40, *, Auto`，可以直接在那里输入。旁边的按钮会为每一行或每一列展开一行编辑框，包括数值、单位和当前尺寸，以及插入和删除按钮。插入或删除行、列时，其他行、列中的控件会留在原来的行、列里。每次**撤消**撤回一处修改。如果尺寸使用了数据绑定，或者所有尺寸写在一个特性里（例如 `RowDefinitions="40,*"`），就只能在 XAML 中修改。这两种情况我没有试过。这个编辑器只在 macOS 上检查过。

**编辑菜单。** **剪切**、**复制**、**粘贴**、**删除**、**撤消**和**重做**也可以在设计图中使用，菜单和快捷键都可以。从 6.0.1 起，刚单击过**设计**选项卡之后以及在**大纲**面板中也能使用它们。Shift+单击或 Ctrl+单击可把元素加入选择，或从选择中移除。

### 自己命名事件处理程序 {#event-names}

在属性面板的事件旁边输入名称，设计器也会创建对应的方法。

- 按 Enter 后，设计器会添加方法，你仍然留在面板中。如果类中已有同名的方法，设计器就使用它。
- 不能用作方法名的名称（例如 `class`）会被拒绝，面板重新显示原来的名称。
- 清空名称会从元素上去掉处理程序，方法仍留在代码中。
- 名称旁边的箭头会列出适合这个事件的方法，选择一个即可使用。这适用于 C# 和 Visual Basic，不适用于 F#。也可以按 F4 打开列表。

在 WPF 窗口中，一次**撤消**会同时取消名称和新建的方法。我在 C#、Visual Basic 和 [F#](vb-fsharp-desktop.md#events-in-an-f-window) 窗口以及一个 C# 窗体中试过，在 C# 中，还试过输入已有方法的名称，以及窗口和窗体中的这个列表。

### 按栅格移动和调整大小 {#raster}

在 WPF 窗口中移动元素或调整它的大小时，它会对齐到间距为 8 的栅格，栅格会一直显示到你松开鼠标。如果你以前改过这些设置，你的选择会保留。

设计图上方的工具栏有一个按钮可以关闭对齐，有一个列表可以选择其他间距，还有一个按钮可以在拖动时隐藏栅格。另一个按钮用来打开或关闭与其他元素对齐的参考线。

窗体默认按其他控件的对齐线对齐，这时不显示栅格。要使用栅格，请在**工具 > 选项**的 Windows 窗体设计器部分打开网格选项，把**对齐方式**设为**对齐网格**。这项设置我没有试过。

我试过在 WPF 窗口中移动按钮和调整它的大小，也试过在窗体中用默认设置调整按钮的大小。

### 在一处设置字体 {#font-area}

属性面板把所选元素的字体、字号和样式集中在一处。对于 WPF 元素，它在**文本**类别中；对于 Windows 窗体控件，它在**外观**类别中。

- 从列表中选择字体，或者输入字体名称。
- 选择或输入字号。只输入数字时，WPF 以像素为单位；Windows 窗体控件保留字体原来的单位，默认是磅。也可以连单位一起输入，例如 `18pt` 或 `20px`。WPF 窗口保存的是像素，所以 `18pt` 会变成 `24`。
- 用按钮打开和关闭粗体、斜体和下划线。Windows 窗体控件还有删除线按钮。

输入的内容不是字号时，什么都不会改变。每次**撤消**撤回一处修改。你仍然可以显示各个单独的属性，例如 `FontWeight`，用来设置按钮没有提供的值。在面板中搜索或按名称排序时，只显示单独的属性。

我在搭载 Apple 芯片的 macOS 上用 6.0.0 的测试版，通过 IDE 的自动化功能，在使用 OpenAvalon 的 WPF 和 Windows 窗体项目中用文本块、按钮和标签试过。OpenDevelop 的开发者在 Windows 上试过。我没有试过字体列表，也没有试过同时选中多个元素。

### 在一处设置大小、位置和边距 {#layout-area}

**布局**类别的前几行用来设置所选元素的布局，WPF 元素和 Windows 窗体控件都有。

| 行 | WPF | Windows 窗体 |
|---|---|---|
| 尺寸 | 宽和高各一个框，空框表示 `Auto` | 宽和高在一个框里 |
| 位置 | | `Location`，X 和 Y 在一个框里 |
| 对齐 | `HorizontalAlignment` 和 `VerticalAlignment` 各有四个按钮。单击已选中的按钮可恢复默认值 | |
| `Margin`、`Padding` | 一个框显示整个值：左、上、右、下 | 相同 |

- 按 Enter 或离开这一行时，数值生效；按 Esc 恢复原值。同一行的数字会一起写入。
- 要一次设置四条边，可以在框里输入，例如 `8,4` 表示左右为 8、上下为 4。
- 含有多个数字的值旁边有一个按钮，单击后为每条边展开一个框。这一点我没有试过。
- Windows 窗体在这里只接受整数。输入的内容不是数字时，不会有任何改变。
- 行尾的标记表示元素自己设置了这个值。单击标记可恢复默认值。
- 第一行的 **...** 按钮会同时显示各个属性。

WPF 窗口中宽度、高度和字号的框带有箭头，也可以输入单词或单位，例如 `Auto` 或 `2in`。输入错误的值时，框会立即变红并说明原因。这一点我还没有试过。

在 WPF 窗口中，`BorderThickness` 和 `CornerRadius` 在各自的行里也用这样的框。四个角从左上角起按顺时针排列。不是四个数字的值（例如绑定）以文本显示。

### 选择颜色和画笔 {#brush-area}

在属性面板中单击 `Background` 或 `BackColor` 这类属性的颜色，该行下方就会打开编辑器，每次更改都会立即显示在设计中。再次单击颜色，或单击叉号，即可关闭。

对于 WPF 元素，编辑器有这些选项卡：

- **无画笔**：去掉画笔。
- **纯色**：可以在色域中选取，也可以输入颜色的数值。
- **渐变**：有一条显示各个颜色的渐变条，条的下方为每个颜色显示一个小指针。单击渐变条可添加颜色；拖动指针可移动颜色，把指针向下拖出并松开可删除颜色。渐变条上方可选择**线性**或**径向**，旁边的按钮用来反转渐变，或转到上一个或下一个颜色。
- **图像**：用图片填充。
- **资源**：列出窗口资源中的画笔和系统颜色。

Windows 窗体控件只有**纯色**和**资源**。后者列出有名称的颜色，例如 `Highlight`。

在框中按 Esc 会撤回刚输入的内容，按 Enter 后仍留在这个框中。

在面板中搜索时，编辑器仍在该行下方打开；按名称排序时，它会在单独的窗口中打开。这两种情况下，布局的各行都恢复为单个属性。

两处编辑器的每次更改都可以用一次**撤消**取消。我在 WPF 中用按钮和边框试过布局各行、四条边的框（较早的样式）、纯色和渐变，在 Windows 窗体中用按钮试过布局各行和颜色。测试在使用 OpenAvalon 的项目中进行，用的是搭载 Apple 芯片的 macOS 上的 6.0.0 测试版，通过 IDE 的自动化功能操作。没有试过图像、在渐变条中拖动，以及同时选中多个元素。

### 在 WPF 窗口中显示示例值 {#design-data}

来自数据绑定的文字在设计图中是空的，因为程序并没有运行。设计器会显示你用 `d:` 前缀写的值，程序运行时会忽略它们。

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` 配合 `d:DesignInstance` 为绑定提供一个对象。写上 `IsDesignTimeCreatable=True` 时，设计器会创建一个 `Person` 并显示它的值；不写时，绑定的文字仍是空的。
- 在其他属性前加 `d:`，例如 `d:Text`，设置的值只用于设计图。
- `d:ItemsSource="{d:SampleData ItemCount=5}"` 用虚构的数据填充列表，内容与项模板或各列的绑定相符。
- `<d:Button>` 这样的元素只出现在设计图中。

从工具箱面板拖入的 `ListBox`、`ListView` 或 `DataGrid` 会自动带上示例数据。如果不需要，请在**工具 > 选项 > 文本编辑器 > WPF 编辑器**中取消勾选**在新列表中显示示例数据**。

### 在元素旁修改常用属性 {#suggested-actions}

在 WPF 窗口中选中一个元素后，它旁边会出现一个灯泡。单击灯泡，或按 Ctrl+.（句点键）。

- **常用属性**选项卡列出最常修改的属性，例如 `Text`、`FontSize` 和 `Margin`。对于列表，`ShowSampleData` 用来打开或关闭示例数据。
- **绑定**选项卡把属性绑定到数据。选择属性，输入路径（例如 `Name`），然后选择**绑定**。**移除**用来取消绑定。

示例值和灯泡是在 OpenAvalon 窗口中试的，使用搭载 Apple 芯片的 macOS 上的开发版，通过 IDE 的自动化功能进行，没有用鼠标和键盘操作。

### 把值转换为资源 {#convert-to-resource}

可以把元素的一个值变成页面的资源，然后也用在其他元素上。

1. 选中元素，例如一个 `Background` 为红色的按钮。
2. 在属性面板中，右键单击属性的名称，选择 **转换为新资源...**。
3. 输入名称，例如 `Accent`。

设计器会把这个值移到窗口的资源中，并引用它：

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

只有元素自己设置了这个属性时，才有这个命令；对于绑定或已经是资源的值则没有。名称不能与已有的重复。资源写在你正在编辑的文件中，不会写进 `App.xaml`。

### 修改控件的模板 {#copy-template}

模板决定控件的外观。可以从控件现在的模板开始修改：在设计视图中右键单击控件，选择 **编辑模板 > 编辑副本**。设计器会把模板以及它使用的画刷和样式写入窗口的资源，并设置控件的 `Template`。之后在 XAML 中修改它。

这会增加很多行：一个按钮会得到九个画刷和一个模板。名称带有数字，例如 `ButtonTemplate1`。来自 `App.xaml`、其他资源文件或控件库的模板，设计器会拒绝复制。

这两个命令都可以用一次**撤消**取消。我在搭载 Apple 芯片的 macOS 上，用 6.0.0 的测试版在 OpenAvalon 窗口中通过 IDE 的自动化功能试过这两个命令。试过的模板来自按钮、复选框、可编辑的组合框和滑块，之后程序仍能生成。没有试过 Microsoft WPF，也没有试过设计器拒绝复制模板的情况。

### Windows 窗体 {#windows-forms}

窗体的步骤相同。对于窗体，工具箱面板的分组与 Visual Studio 中 Windows 窗体的分组相同，例如公共控件和容器。拖放解决方案中另一个项目的控件时，设计器会添加项目引用；这一点我没有试过。拖放的按钮会变成字段 `button1` 和创建它的代码。修改 `Text` 会变成一行 `button1.Text = "Clear";`，事件则变成 `button1.Click += ClearClicked;` 这样的一行。这些行在窗体的 `.Designer.cs` 文件中。在 Visual Basic 中没有这样一行，而是方法带有 `Handles Button1.Click`；这一点我也没有试过。一次修改只会改动 `InitializeComponent` 中与它有关的语句，顺序与 Visual Studio 写出的相同。我没有与 Visual Studio 的结果比较过。

属性面板中的 `Font` 可以展开，显示已安装字体的列表、字号和样式。它们[一直显示](#font-area)。如果窗体使用的字体没有安装在你的计算机上，设计器会保留它的名称。这一点我没有试过。

可以编辑 `ToolTip` 或 `ErrorProvider` 为其他控件提供的属性。选中一个控件后，属性面板会显示这些属性，并带上组件的名称，例如 **ToolTip on toolTip1**。清空文本即可移除工具提示。我在搭载 Apple 芯片的 macOS 上，用开发版通过 IDE 的自动化功能，对 C# 项目中的一个按钮试过。OpenDevelop 的开发者说，这在 Visual Basic 项目中同样可用。

**项目中的图片和文本。** 如果窗体使用项目资源或设置中的图片、文本或设置值，例如 `Properties.Resources.logo`，设计器会显示它们，不需要先生成项目。要选择图片，请选中 `PictureBox` 之类的控件，然后在属性面板中单击 `Image` 旁边的 **...**。菜单会列出项目资源中的图片。**从文件...** 把另一张图片放进窗体的资源，**(无)** 移除图片。如果项目中没有图片，这个按钮会直接打开文件对话框。我在 macOS 上用 6.0.0 的测试版，通过 IDE 的自动化功能，在 C# 项目中试过一张图片和一段文本。没有试过设置值、**从文件...** 和 Visual Basic。

![选中了新按钮及其属性的窗体](images/designer-properties.png)

**移动、复制和粘贴。**

- 可以把控件拖放到任何容器中，例如 `TableLayoutPanel` 的单元格或 `SplitContainer` 的面板，也可以从一个容器拖到另一个容器。设计器会标出鼠标下方的位置。
- 粘贴的控件保持原来的大小，复制的容器会带上其中的内容。也可以粘贴到另一个窗体。
- **粘贴**会把副本放进你选中的容器。

**设置、格式和掩码。** 属性面板中的 **(ApplicationSettings)** 一行可以把属性绑定到项目的设置。列表的 `FormatString` 和 `MaskedTextBox` 的 `Mask` 旁边有一个按钮，会打开列有常用选项的对话框。

**手动修改过的代码。** 设计器可能会更改或删除 `InitializeComponent` 中不是由设计器写出的代码，例如 `#if` 或循环。设计器的状态栏会指出第一处这样的代码在哪一行。请把自己的代码写在构造函数中、调用 `InitializeComponent` 之后，或者写在另一个方法里。

我在 macOS 上用 6.0.0 的测试版和一个 C# 窗体，通过 IDE 的自动化功能试过：`Panel` 中的按钮和 `FlowLayoutPanel` 中的复选框、把带按钮的面板复制到另一个容器、两个对话框，以及针对 `#if` 的提醒。没有试过用鼠标拖动、其他容器、粘贴到另一个窗体，以及 **(ApplicationSettings)**。

**来自外部的更改。** 从 6.0.1 起，当其他程序更改窗体时，设计图会立即显示更改。当代码有语法错误时，最后一次的画面会保留并变暗，状态栏指出文件和行。代码正确后设计图会恢复。

### 为 .NET Framework 制作的窗体 {#net-framework-forms}

.NET 的默认字体比 .NET Framework 的大。因此程序显示旧窗体时，会比代码中写的尺寸大，设计器也按这个尺寸显示。在代码中可以看到：`AutoScaleDimensions` 是 `6, 13`，而不是 `7, 15`。

- 打开窗体不会修改文件。
- 第一次修改时，会写入整个窗体的新尺寸和位置，状态栏会提示。每个这样的窗体都会产生一次较大的差异。执行一次**撤消**可以全部还原。
- 以下窗体保持原来的数值：可本地化的窗体、从其他窗体派生的窗体、设置了自己字体的窗体，以及面向 .NET Framework 或设置了 `ApplicationDefaultFont` 的项目中的所有窗体。

以上内容来自程序代码及其测试，我没有在 IDE 中试过。

### 双击控件 {#double-click}

在设计图中双击控件，会创建或找到它的默认事件的处理程序，并打开代码。在窗体中，这也适用于窗体下方的组件，例如 `Timer` 的 `Tick` 事件。

在 WPF 窗口中，按钮对应 `Click`，列表框对应 `SelectionChanged`。双击 `TextBlock`、`Label`、`TextBox` 和菜单项时，则是就地编辑文字。请在属性面板中修改按钮的文字。

这些内容来自设计器的源代码，我没有用鼠标试过。

### 试过什么 {#what-was-tried}

在两个设计器中，拖放和单击选中都是用真实的指针输入完成的。属性修改和事件是通过 IDE 的自动化操作执行的，而不是在属性面板中用鼠标操作。

## 设计视图是空的 {#if-the-design-view-is-empty}

请先生成解决方案。设计器加载生成出来的程序，所以从未生成过的项目没有内容可显示。
