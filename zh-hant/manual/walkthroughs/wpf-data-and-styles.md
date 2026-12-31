<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 在 WPF 視窗中顯示資料

把控制項繫結到資料，為它們設定一致的外觀，並顯示一份清單。

這是 IDE 中的學習導覽**在 WPF 視窗中顯示資料**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立 WPF 專案 {#create}

選擇一個 WPF 應用程式範本，輸入名稱並建立方案。「OpenAvalon WPF Application」可在 Windows、macOS 和 Linux 上執行。

IDE 中的按鈕：**新增方案**

## 2. 把一個控制項繫結到另一個控制項 {#bind}

開啟 MainWindow.xaml，在 \<Grid> 和 \</Grid> 之間寫入下面這些行：

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

繫結把屬性和資料連接起來；在這裡，文字會隨著上面文字方塊中的輸入而變化。

## 3. 為所有文字設定相同的外觀 {#style}

在 \<Grid> 上方加入下面這些行：

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

沒有名稱的樣式對您放在視窗中的每個 TextBlock 都有效。稍後要加入的清單有自己的範本，這個樣式不會套用到它。設計檢視會立即顯示變化。

然後將此步驟標示為已完成。

## 4. 為視窗提供資料 {#data}

開啟視窗的程式碼。在 C# 中，把這些行加在 InitializeComponent 下方；在 Visual Basic 中，把它們加在類別裡面。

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

視窗中的控制項會在視窗的 DataContext 中尋找資料。

然後將此步驟標示為已完成。

## 5. 在清單中顯示 {#list}

在 MainWindow.xaml 中，在 \</StackPanel> 上方加入下面這些行：

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

範本說明一個項目的外觀。由於程式沒有執行，清單在設計工具中是空的。

然後將此步驟標示為已完成。

## 6. 開啟 XAML 原始程式產生器 {#generator}

接下來兩個步驟需要 C# 和 OpenAvalon 的 XAML 原始程式產生器，它在建置時把 XAML 編譯成 C#。Visual Basic 專案或使用 Microsoft WPF 的專案請略過這兩個步驟。

在「專案」面板中以滑鼠右鍵按一下專案，選擇「編輯專案檔」。在 \<PropertyGroup> 中加入下面這一行，然後儲存檔案：

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

這個產生器目前是預覽版。

## 7. 在 XAML 中寫 C# {#expression}

在 MainWindow.xaml 中，在 \</StackPanel> 上方加入這一行：

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

\{= 後面的內容是 C# 運算式。它只在建立視窗時計算一次；會變動的值請使用繫結。

然後將此步驟標記為完成。

## 8. 用 x:Bind 繫結 {#xbind}

在視窗的程式碼中，把下面幾行加入視窗類別：

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

在 MainWindow.xaml 中，在 \</StackPanel> 上方加入這幾行：

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind 從視窗本身讀取資料，而不是從它的 DataContext，並且可以為事件呼叫方法。建置時會檢查它：如果把 UserName 寫錯，建置會停止並指出所在的行。預設只讀取一次；會變動的值請加上 Mode=OneWay。

然後將此步驟標記為完成。

## 9. 執行程式 {#run}

按 F5。在文字方塊中輸入，下面的文字會隨之變化。清單顯示 Basil 和 Mint。完成最後三個步驟後，你還會看到星期幾和你的使用者名稱，按鈕會清空輸入框。

IDE 中的按鈕：**開始偵錯**

## 更多內容 {#read-more}

- [視覺化設計工具](../designers.md)
- [你的第一個 OpenAvalon 程式](../../ui-framework/first-program.md)
