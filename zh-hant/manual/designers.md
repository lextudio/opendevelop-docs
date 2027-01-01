# 視覺化設計工具

設計工具會把視窗或表單呈現成實際的樣子，旁邊就是它的程式碼。OpenDevelop 有兩個設計工具：一個用於 WPF 程式的 XAML 檔案，一個用於 Windows Forms。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[您的第一個 WPF 程式](walkthroughs/first-wpf-program.md)、[在 WPF 視窗中顯示資料](walkthroughs/wpf-data-and-styles.md)、[您的第一個 Windows Forms 程式](walkthroughs/first-windows-forms-program.md)。
<!-- /walkthroughs -->

## 設計檢視 {#the-design-view}

開啟 `.xaml` 檔案或表單的主要檔案時，編輯器分成兩部分：上面是設計畫面，下面是程式碼。設計畫面下方的索引標籤用來切換兩個檢視。索引標籤上方有一行文字說明圖是哪個設計工具畫出來的，例如「由 OpenAvalon 設計宿主算繪」。

![視窗的設計檢視，下方是它的 XAML](images/designer.png)

設計畫面上方的工具列可以調整圖的縮放比例。在**檢視**功能表中選**屬性**可以查看所選元素的屬性。**檢視 > 大綱**以樹狀結構顯示元素。

### 讓其中一部分更大 {#split-bar}

帶有索引標籤的分隔列位於設計畫面和程式碼之間。拖曳它，可以讓其中一部分更大。分隔列上的按鈕可以交換兩個部分、把第二個部分移到單獨的視窗、改為左右並排或上下排列，以及摺疊第二個部分。這一點我還沒有試過。

### 在設計畫面旁邊輸入 XAML {#live-design}

WPF 視窗的設計畫面會跟隨你在下方輸入的 XAML，在最後一次按鍵約半秒後更新。設計畫面中的修改會立即出現在 XAML 中。建置之後，開啟中的設計畫面也會顯示修改過的控制項。

XAML 有錯誤時，會保留上一次完整的設計畫面，狀態列會說明哪裡有錯。在 XAML 改正之前，你不能在設計畫面中做任何修改。檔案會保留你輸入的內容。

以上這些我還沒有試過。

::: warning 請從 6.0.0 更新
在 6.0.0 中，按一下**設計**索引標籤後輸入的文字，儲存後可能不在檔案裡。6.0.1 修復了這個問題。請參閱[更新](installation.md#updates)。
:::

## WPF 程式 {#wpf-programs}

在 Windows 上，使用微軟 WPF 的程式由微軟自己的設計主機繪製。macOS 和 Linux 上沒有這個主機，所以設計檢視會說明此專案使用微軟 WPF，而它只能在 Windows 上執行。使用 OpenAvalon 的程式在每個系統上都能繪製。請見[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md)和[第一個 OpenAvalon 程式](../ui-framework/first-program.md)。

## Windows Forms 程式 {#windows-forms-programs}

表單由 OpenAvalon 的設計主機繪製。索引標籤是**設計**和**原始碼**。為微軟 Windows Forms 撰寫的表單，請見[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md#windows-forms)。

## 編輯視窗或表單 {#edit-a-window-or-a-form}

OpenDevelop 本身就是 OpenAvalon 程式，而 OpenAvalon 是在每個系統上都能使用的設計工具。以下步驟是用 OpenAvalon 視窗試過的；Windows Forms 的差異列在後面。只存在於 Windows 上的微軟 WPF 和微軟 Windows Forms 設計工具沒有試過。

1. 顯示**工具箱**面板。它列出可以加入的控制項，群組與 Visual Studio 相同：WPF 視窗有**通用 WPF 控制項**和**所有 WPF 控制項**，你自己的專案和它參考的專案中的控制項排在最前面。可以捲動清單，或在最上方的方塊中輸入文字來篩選。
2. 把面板中的控制項拖曳到設計畫面上。設計工具會在 XAML 中加入一個元素並選取它。也有[其他方法](#place-a-control)。
3. 在設計畫面中按一下元素選取它，或在**檢視 > 大綱**中選擇。**屬性**面板顯示它的屬性。修改其中一項，例如按鈕的 `Content`，XAML 也跟著改變。按一下所繪視窗的標題列會選取視窗本身，按一下設計畫面旁邊的空白處會取消選取。
4. 按屬性面板中的閃電按鈕列出元素的事件。按兩下名稱 `Click`，設計工具會在 XAML 中加入 `Click="Button_Click"`，在 `MainWindow.xaml.cs` 中加入空的 `Button_Click` 方法，並開啟這個方法。想[自己命名](#event-names)時，在事件旁邊輸入名稱，然後按 Enter。
5. 儲存檔案。修改都在原始檔中，所以可以在 **XAML** 索引標籤中閱讀。

從 OpenDevelop 6.0.2 起，所選元素中未錨定的一邊會以灰色顯示它到容器或 Grid 儲存格邊緣的距離。

![OpenAvalon 視窗旁邊的工具箱面板](images/designer-tools.png)

新控制項的大小與它的型別相稱：按鈕寬 75、高 23，寫在 XAML 中；標籤和核取方塊不寫大小，由文字決定。我在 macOS 上用 6.0.0 的測試版，透過 IDE 的自動化功能試過，也試了文字方塊和清單方塊。

<a id="place-a-control"></a>**加入控制項的其他方法。** 在工具箱面板中選取控制項，然後在設計畫面中按一下，控制項會以平常的大小放在那裡；也可以用滑鼠畫出它的範圍。按 Esc 放棄選擇。在工具箱面板中按兩下控制項或按 Enter，會把它加入選取的容器。這些方法也適用於表單。我還沒有試過。

**屬性面板中更方便的設定方式。**這適用於 WPF 視窗。我在 Apple 晶片的 macOS 上，用開發版透過 IDE 的自動化功能試過。

- `FontWeight`、`FontStyle`、`FontStretch`、`Cursor`、`TextDecorations`，以及可以是空值的屬性（例如核取方塊的 `IsChecked`），有一個列出已知值的下拉式清單。你仍然可以直接輸入，例如粗細值 `450`。
- `FontFamily` 列出已安裝的字型，每個名稱都以該字型本身顯示。`TextDecorations` 的各項會顯示對應的線條。
- `Grid` 的 `RowDefinitions` 和 `ColumnDefinitions` 會以文字顯示各列或各欄的尺寸，例如 `40, *, Auto`，可以直接在那裡輸入。旁邊的按鈕會為每一列或每一欄展開一行編輯欄位，包括數值、單位和目前尺寸，以及插入和刪除按鈕。插入或刪除列、欄時，其他列、欄中的控制項會留在原來的列、欄裡。每次**復原**會取消一項修改。如果尺寸使用了資料繫結，或所有尺寸都寫在一個屬性裡（例如 `RowDefinitions="40,*"`），就只能在 XAML 中修改。這兩種情況我沒有試過。這個編輯器只在 macOS 上檢查過。

**編輯功能表。** **剪下**、**複製**、**貼上**、**刪除**、**復原**和**重做**也可以在設計畫面中使用，功能表和快速鍵都可以。從 6.0.1 起，剛按過**設計**索引標籤之後以及在**大綱**窗格中也能使用它們。Shift+按一下或 Ctrl+按一下可將元素加入選取範圍，或從中移除。

### 自己命名事件處理常式 {#event-names}

在屬性面板的事件旁邊輸入名稱，設計工具也會建立對應的方法。

- 按 Enter 後，設計工具會加入方法，你仍然留在面板中。如果類別中已有同名的方法，設計工具就使用它。
- 不能當作方法名稱的文字（例如 `class`）會被拒絕，面板重新顯示原來的名稱。
- 清空名稱會從元素上移除處理常式，方法仍留在程式碼中。
- 名稱旁邊的箭頭會列出適合這個事件的方法，選擇一個即可使用。這適用於 C# 和 Visual Basic，不適用於 F#。也可以按 F4 開啟清單。

在 WPF 視窗中，一次**復原**會同時取消名稱和新建的方法。我在 C#、Visual Basic 和 [F#](vb-fsharp-desktop.md#events-in-an-f-window) 視窗以及一個 C# 表單中試過，在 C# 中，還試過輸入已有方法的名稱，以及視窗和表單中的這個清單。

### 依格線移動和調整大小 {#raster}

在 WPF 視窗中移動元素或調整它的大小時，它會對齊間距為 8 的格線，格線會一直顯示到你放開滑鼠。如果你以前改過這些設定，你的選擇會保留。

設計畫面上方的工具列有一個按鈕可以關閉對齊，有一個清單可以選擇其他間距，還有一個按鈕可以在拖曳時隱藏格線。另一個按鈕用來開啟或關閉與其他元素對齊的參考線。

表單預設依其他控制項的對齊線對齊，這時不顯示格線。要使用格線，請在**工具 > 選項**的 Windows Forms 設計工具部分開啟格線選項，把**對齊方式**設為**對齊格線**。這項設定我沒有試過。

我試過在 WPF 視窗中移動按鈕和調整它的大小，也試過在表單中用預設設定調整按鈕的大小。

### 在一處設定字型 {#font-area}

屬性面板把所選元素的字型、大小和樣式集中在一處。對於 WPF 元素，它在**文字**類別中；對於 Windows Forms 控制項，它在**外觀**類別中。

- 從清單中選擇字型，或輸入字型名稱。
- 選擇或輸入大小。只輸入數字時，WPF 以像素為單位；Windows Forms 控制項保留字型原來的單位，預設是點。也可以連單位一起輸入，例如 `18pt` 或 `20px`。WPF 視窗儲存的是像素，所以 `18pt` 會變成 `24`。
- 用按鈕開啟和關閉粗體、斜體和底線。Windows Forms 控制項還有刪除線按鈕。

輸入的內容不是大小時，什麼都不會改變。每次**復原**會取消一處修改。你仍然可以顯示各個單獨的屬性，例如 `FontWeight`，用來設定按鈕沒有提供的值。在面板中搜尋或依名稱排序時，只顯示單獨的屬性。

我在搭載 Apple 晶片的 macOS 上用 6.0.0 的測試版，透過 IDE 的自動化功能，在使用 OpenAvalon 的 WPF 和 Windows Forms 專案中用文字區塊、按鈕和標籤試過。OpenDevelop 的開發者在 Windows 上試過。我沒有試過字型清單，也沒有試過同時選取多個元素。

### 在一處設定大小、位置和邊界 {#layout-area}

**版面配置**類別的前幾行用來設定所選元素的版面配置，WPF 元素和 Windows Forms 控制項都有。

| 行 | WPF | Windows Forms |
|---|---|---|
| 大小 | 寬和高各一個方塊，空白表示 `Auto` | 寬和高在一個方塊裡 |
| 位置 | | `Location`，X 和 Y 在一個方塊裡 |
| 對齊 | `HorizontalAlignment` 和 `VerticalAlignment` 各有四個按鈕。按一下已選取的按鈕可還原預設值 | |
| `Margin`、`Padding` | 一個方塊顯示整個值：左、上、右、下 | 相同 |

- 按 Enter 或離開這一行時，數值生效；按 Esc 還原原值。同一行的數字會一起寫入。
- 要一次設定四邊，可以在方塊中輸入，例如 `8,4` 表示左右為 8、上下為 4。
- 含有多個數字的值旁邊有一個按鈕，按一下會為每一邊展開一個方塊。這一點我沒有試過。
- Windows Forms 在這裡只接受整數。輸入的內容不是數字時，不會有任何改變。
- 行尾的標記表示元素自己設定了這個值。按一下標記可還原預設值。
- 第一行的 **...** 按鈕會同時顯示每個屬性。

WPF 視窗中寬度、高度和字型大小的方塊帶有箭頭，也可以輸入單字或單位，例如 `Auto` 或 `2in`。輸入錯誤的值時，方塊會立即變紅並說明原因。這一點我還沒有試過。

在 WPF 視窗中，`BorderThickness` 和 `CornerRadius` 在各自的列中也用這樣的方塊。四個角從左上角起按順時針排列。不是四個數字的值（例如繫結）以文字顯示。

### 選擇色彩和筆刷 {#brush-area}

在屬性面板中按一下 `Background` 或 `BackColor` 這類屬性的色彩，該列下方就會開啟編輯器，每次變更都會立即顯示在設計中。再按一下色彩，或按一下叉號，即可關閉。

對 WPF 元素，編輯器有這些索引標籤：

- **無筆刷**：移除筆刷。
- **純色**：可以在色域中選取，也可以輸入色彩的數值。
- **漸層**：有一條顯示各個色彩的漸層列，列的下方為每個色彩顯示一個小指標。按一下漸層列可加入色彩；拖曳指標可移動色彩，把指標向下拖出並放開可刪除色彩。漸層列上方可選擇**線性**或**放射狀**，旁邊的按鈕用來反轉漸層，或移到上一個或下一個色彩。
- **影像**：用圖片填滿。
- **資源**：列出視窗資源中的筆刷和系統色彩。

Windows Forms 控制項只有**純色**和**資源**。後者列出有名稱的色彩，例如 `Highlight`。

在方塊中按 Esc 會取消剛輸入的內容，按 Enter 後仍留在這個方塊中。

在面板中搜尋時，編輯器仍在該列下方開啟；依名稱排序時，它會在單獨的視窗中開啟。這兩種情況下，版面配置的各行都恢復為個別屬性。

兩處編輯器的每次變更都可以用一次**復原**取消。我在 WPF 中用按鈕和框線試過版面配置各行、四邊的方塊（較早的樣式）、純色和漸層，在 Windows Forms 中用按鈕試過版面配置各行和色彩。測試在使用 OpenAvalon 的專案中進行，用的是搭載 Apple 晶片的 macOS 上的 6.0.0 測試版，透過 IDE 的自動化功能操作。沒有試過影像、在漸層列中拖曳，以及同時選取多個元素。

### 在 WPF 視窗中顯示範例值 {#design-data}

來自資料繫結的文字在設計畫面中是空的，因為程式並沒有執行。設計工具會顯示你用 `d:` 前置詞寫的值，程式執行時會忽略它們。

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

- `d:DataContext` 搭配 `d:DesignInstance` 為繫結提供一個物件。寫上 `IsDesignTimeCreatable=True` 時，設計工具會建立一個 `Person` 並顯示它的值；沒有寫時，繫結的文字仍是空的。
- 在其他屬性前加上 `d:`，例如 `d:Text`，設定的值只用於設計畫面。
- `d:ItemsSource="{d:SampleData ItemCount=5}"` 會用虛構的資料填滿清單，內容符合項目範本或各欄的繫結。
- `<d:Button>` 這樣的元素只出現在設計畫面中。

從工具箱面板拖入的 `ListBox`、`ListView` 或 `DataGrid` 會自動帶上範例資料。如果不需要，請在**工具 > 選項 > 文字編輯器 > WPF 編輯器**中取消勾選**在新清單中顯示範例資料**。

### 在元素旁修改常用屬性 {#suggested-actions}

在 WPF 視窗中選取一個元素後，它旁邊會出現一個燈泡。按一下燈泡，或按 Ctrl+.（句點鍵）。

- **常用屬性**索引標籤列出最常修改的屬性，例如 `Text`、`FontSize` 和 `Margin`。對於清單，`ShowSampleData` 用來開啟或關閉範例資料。
- **繫結**索引標籤把屬性繫結到資料。選擇屬性，輸入路徑（例如 `Name`），然後選擇**繫結**。**移除**用來取消繫結。

範例值和燈泡是在 OpenAvalon 視窗中試的，使用搭載 Apple 晶片的 macOS 上的開發版，透過 IDE 的自動化功能進行，沒有用滑鼠和鍵盤操作。

### 把值轉換成資源 {#convert-to-resource}

可以把元素的一個值變成頁面的資源，然後也用在其他元素上。

1. 選取元素，例如一個 `Background` 為紅色的按鈕。
2. 在屬性面板中，對屬性的名稱按右鍵，選擇 **轉換為新資源...**。
3. 輸入名稱，例如 `Accent`。

設計工具會把這個值移到視窗的資源中，並參考它：

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

只有元素自己設定了這個屬性時，才有這個命令；對於繫結或已經是資源的值則沒有。名稱不能與既有的重複。資源寫在你正在編輯的檔案中，不會寫進 `App.xaml`。

### 修改控制項的範本 {#copy-template}

範本決定控制項的外觀。可以從控制項現在的範本開始修改：在設計檢視中對控制項按右鍵，選擇 **編輯範本 > 編輯複本**。設計工具會把範本以及它使用的筆刷和樣式寫入視窗的資源，並設定控制項的 `Template`。之後在 XAML 中修改它。

這會增加很多行：一個按鈕會得到九個筆刷和一個範本。名稱帶有數字，例如 `ButtonTemplate1`。來自 `App.xaml`、其他資源檔或控制項程式庫的範本，設計工具會拒絕複製。

這兩個命令都可以用一次**復原**取消。我在搭載 Apple 晶片的 macOS 上，用 6.0.0 的測試版在 OpenAvalon 視窗中透過 IDE 的自動化功能試過這兩個命令。試過的範本來自按鈕、核取方塊、可編輯的下拉式方塊和滑桿，之後程式仍能建置。沒有試過 Microsoft WPF，也沒有試過設計工具拒絕複製範本的情況。

### Windows Forms {#windows-forms}

表單的步驟相同。對於表單，工具箱面板的群組與 Visual Studio 中 Windows Forms 的群組相同，例如通用控制項和容器。拖放方案中另一個專案的控制項時，設計工具會加入專案參考；這一點我沒有試過。拖放的按鈕會變成欄位 `button1` 和建立它的程式碼。修改 `Text` 會變成一行 `button1.Text = "Clear";`，事件則變成類似 `button1.Click += ClearClicked;` 的一行。這些行位於表單的 `.Designer.cs` 檔案中。在 Visual Basic 中沒有這樣一行，而是方法帶有 `Handles Button1.Click`；這一點我也沒有試過。一次修改只會變動 `InitializeComponent` 中與它有關的陳述式，順序與 Visual Studio 寫出的相同。我沒有與 Visual Studio 的結果比較過。

屬性面板中的 `Font` 可以展開，顯示已安裝字型的清單、大小和樣式。它們[一直顯示](#font-area)。如果表單使用的字型沒有安裝在你的電腦上，設計工具會保留它的名稱。這一點我沒有試過。

可以編輯 `ToolTip` 或 `ErrorProvider` 為其他控制項提供的屬性。選取一個控制項後，屬性面板會顯示這些屬性，並帶上元件的名稱，例如 **ToolTip on toolTip1**。清空文字即可移除工具提示。我在搭載 Apple 晶片的 macOS 上，用開發版透過 IDE 的自動化功能，對 C# 專案中的一個按鈕試過。OpenDevelop 的開發者說，這在 Visual Basic 專案中同樣可用。

**專案中的圖片和文字。** 如果表單使用專案資源或設定中的圖片、文字或設定值，例如 `Properties.Resources.logo`，設計工具會顯示它們，不需要先建置專案。要選擇圖片，請選取 `PictureBox` 之類的控制項，然後在屬性面板中按一下 `Image` 旁邊的 **...**。功能表會列出專案資源中的圖片。**從檔案...** 把另一張圖片放進表單的資源，**(無)** 移除圖片。如果專案中沒有圖片，這個按鈕會直接開啟檔案對話方塊。我在 macOS 上用 6.0.0 的測試版，透過 IDE 的自動化功能，在 C# 專案中試過一張圖片和一段文字。沒有試過設定值、**從檔案...** 和 Visual Basic。

![選取了新按鈕的表單及其屬性](images/designer-properties.png)

**移動、複製和貼上。**

- 可以把控制項拖放到任何容器中，例如 `TableLayoutPanel` 的儲存格或 `SplitContainer` 的面板，也可以從一個容器拖曳到另一個容器。設計工具會標示滑鼠下方的位置。
- 貼上的控制項保持原來的大小，複製的容器會帶上其中的內容。也可以貼到另一個表單。
- **貼上**會把複本放進你選取的容器。

**設定、格式和遮罩。** 屬性面板中的 **(ApplicationSettings)** 一列可以把屬性繫結到專案的設定。清單的 `FormatString` 和 `MaskedTextBox` 的 `Mask` 旁邊有一個按鈕，會開啟列有常用選項的對話方塊。

**手動修改過的程式碼。** 設計工具可能會變更或移除 `InitializeComponent` 中不是由設計工具寫出的程式碼，例如 `#if` 或迴圈。設計工具的狀態列會指出第一處這樣的程式碼在哪一行。請把自己的程式碼寫在建構函式中、呼叫 `InitializeComponent` 之後，或者寫在另一個方法裡。

我在 macOS 上用 6.0.0 的測試版和一個 C# 表單，透過 IDE 的自動化功能試過：`Panel` 中的按鈕和 `FlowLayoutPanel` 中的核取方塊、把帶按鈕的面板複製到另一個容器、兩個對話方塊，以及針對 `#if` 的提醒。沒有試過用滑鼠拖曳、其他容器、貼到另一個表單，以及 **(ApplicationSettings)**。

**來自外部的變更。** 從 6.0.1 起，當其他程式變更表單時，設計畫面會立即顯示變更。當程式碼有語法錯誤時，最後一次的畫面會保留並變暗，狀態列會指出檔案和行。程式碼正確後，設計畫面會恢復。

### 為 .NET Framework 製作的表單 {#net-framework-forms}

.NET 的預設字型比 .NET Framework 的大。因此程式顯示舊表單時，會比程式碼中寫的尺寸大，設計工具也依這個尺寸顯示。在程式碼中可以看到：`AutoScaleDimensions` 是 `6, 13`，而不是 `7, 15`。

- 開啟表單不會修改檔案。
- 第一次修改時，會寫入整個表單的新尺寸和位置，狀態列會提示。每個這樣的表單都會產生一次較大的差異。執行一次**復原**就能全部還原。
- 下列表單保持原來的數值：可當地語系化的表單、從其他表單衍生的表單、設定了自己字型的表單，以及以 .NET Framework 為目標或設定了 `ApplicationDefaultFont` 的專案中的所有表單。

以上內容來自程式碼及其測試，我沒有在 IDE 中試過。

### 按兩下控制項 {#double-click}

在設計畫面中按兩下控制項，會建立或找到它的預設事件的處理常式，並開啟程式碼。在表單中，這也適用於表單下方的元件，例如 `Timer` 的 `Tick` 事件。

在 WPF 視窗中，按鈕對應 `Click`，清單方塊對應 `SelectionChanged`。按兩下 `TextBlock`、`Label`、`TextBox` 和功能表項目時，則是就地編輯文字。請在屬性面板中修改按鈕的文字。

這些內容來自設計工具的原始碼，我沒有用滑鼠試過。

### 試過什麼 {#what-was-tried}

兩個設計工具中，拖曳和選取用的按一下都是以真正的指標輸入完成的。屬性修改和事件是透過 IDE 的自動化動作執行的，不是在屬性面板中用滑鼠操作。

## 如果設計檢視是空的 {#if-the-design-view-is-empty}

請先建置方案。設計工具會載入建置產生的程式，所以從未建置過的專案沒有東西可以顯示。
