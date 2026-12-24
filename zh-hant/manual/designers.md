# 視覺化設計工具

設計工具會把視窗或表單呈現成實際的樣子，旁邊就是它的程式碼。OpenDevelop 有兩個設計工具：一個用於 WPF 程式的 XAML 檔案，一個用於 Windows Forms。

## 設計檢視 {#the-design-view}

開啟 `.xaml` 檔案或表單的主要檔案時，編輯器分成兩部分：上面是設計畫面，下面是程式碼。設計畫面下方的索引標籤用來切換兩個檢視。索引標籤上方有一行文字說明圖是哪個設計工具畫出來的，例如「Rendered by LibreWPF design host」。

![視窗的設計檢視，下方是它的 XAML](images/designer.png)

設計畫面上方的工具列可以調整圖的縮放比例。在**查看**功能表中選**屬性**可以查看所選元素的屬性。**查看 > 大綱**以樹狀結構顯示元素。

## WPF 程式 {#wpf-programs}

在 Windows 上，使用微軟 WPF 的程式由微軟自己的設計主機繪製。macOS 和 Linux 上沒有這個主機，所以設計檢視會說明此專案使用微軟 WPF，而它只能在 Windows 上執行。使用 LibreWPF 的程式在每個系統上都能繪製。請見[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md)和[第一個 LibreWPF 程式](../ui-framework/first-program.md)。

## Windows Forms 程式 {#windows-forms-programs}

表單由 LibreWinForms 設計主機繪製。索引標籤是**設計**和**原始碼**。為微軟 Windows Forms 撰寫的表單，請見[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md#windows-forms)。

## 編輯視窗或表單 {#edit-a-window-or-a-form}

OpenDevelop 本身就是 LibreWPF 程式，而 LibreWPF 是在每個系統上都能使用的設計工具。以下步驟是用 LibreWPF 視窗試過的；Windows Forms 的差異列在後面。只存在於 Windows 上的微軟 WPF 和微軟 Windows Forms 設計工具沒有試過。

1. 顯示**工具箱**面板。它列出可以加入的控制項：WPF 視窗有 99 個項目，從 `Pointer`、`Button` 到版面配置面板，都在 **Windows Presentation Foundation** 群組中。可以捲動清單，或在最上方的方塊中輸入文字來篩選。下面的 **Windows Forms** 群組列出表單用的控制項。
2. 把面板中的控制項拖曳到設計畫面上。設計工具會在 XAML 中加入一個元素並選取它。
3. 在設計畫面中按一下元素選取它，或在**查看 > 大綱**中選擇。**屬性**面板顯示它的屬性。修改其中一項，例如按鈕的 `Content`，XAML 也跟著改變。
4. 按屬性面板中的閃電按鈕列出元素的事件。選擇 `Click`，設計工具會在 XAML 中加入 `Click="Button_Click"`，並在 `MainWindow.xaml.cs` 中加入空的 `Button_Click` 方法。
5. 儲存檔案。修改都在原始檔中，所以可以在 **XAML** 索引標籤中閱讀。

![LibreWPF 視窗旁邊的工具箱面板](images/designer-tools.png)

拖放到視窗上的按鈕寬高都是 75，寫在 XAML 中。可以在屬性面板中修改，或在 XAML 中刪除。

**屬性面板中更方便的設定方式。**這項功能隨 6.0.0 RC8 提供，適用於 WPF 視窗。我在 Apple 晶片的 macOS 上，用開發版透過 IDE 的自動化功能試過。

- `FontWeight`、`FontStyle`、`FontStretch`、`Cursor`、`TextDecorations`，以及可以是空值的屬性（例如核取方塊的 `IsChecked`），有一個列出已知值的下拉式清單。你仍然可以直接輸入，例如粗細值 `450`。`TextDecorations` 以前無法編輯。
- `FontFamily` 列出已安裝的字型，每個名稱都以該字型本身顯示。`TextDecorations` 的各項會顯示對應的線條。
- `Margin`、`Padding`、`BorderThickness` 和 `CornerRadius` 保留原來的文字方塊，旁邊多了一個按鈕。按一下後，每一邊或每個角各有一個數字方塊。按 Enter 或離開這些數字方塊時，四個數值會一起寫入 XAML。
- `Grid` 的 `RowDefinitions` 和 `ColumnDefinitions` 會以文字顯示各列或各欄的尺寸，例如 `40, *, Auto`，可以直接在那裡輸入。旁邊的按鈕會為每一列或每一欄展開一行編輯欄位，包括數值、單位和目前尺寸，以及插入和刪除按鈕。插入或刪除列、欄時，其他列、欄中的控制項會留在原來的列、欄裡。每次**復原**會取消一項修改。如果尺寸使用了資料繫結，或所有尺寸都寫在一個屬性裡（例如 `RowDefinitions="40,*"`），就只能在 XAML 中修改。這兩種情況我沒有試過。這個編輯器只在 macOS 上檢查過。

從 RC8 起，**編輯**功能表和工具列中的**復原**和**重做**也可用於 WPF 設計工具。以前它們一直是停用的。

### Windows Forms {#windows-forms}

表單的步驟相同。工具箱面板會為表單顯示 **Windows Forms** 群組。拖放的按鈕會變成欄位 `button1` 和建立它的程式碼。修改 `Text` 會變成一行 `button1.Text = "Clear";`，事件則變成類似 `button1.Click += ClearClicked;` 的一行。這些行位於表單的 `.Designer.cs` 檔案中。設計工具把它們加在 `InitializeComponent` 末尾、`PerformLayout()` 之後。Visual Studio 的程式碼順序不同。從原始碼來看，表單應該能以同樣方式建置和執行，但這裡沒有試過。

從 RC8 起，屬性面板中的 `Font` 可以展開，顯示已安裝字型的清單、大小、樣式和範例文字。`Margin` 和 `Padding` 可以展開為每一邊一個數字方塊。你仍然可以直接輸入這些值。我用同樣的方式試過。如果表單使用的字型沒有安裝在你的電腦上，設計工具現在會保留它的名稱。以前，勾選**粗體**之類的修改會把另一種字型的名稱寫進表單。這一點我沒有試過。

從 6.0.0 RC10 起，可以編輯 `ToolTip` 或 `ErrorProvider` 為其他控制項提供的屬性。選取一個控制項後，屬性面板會顯示這些屬性，並帶上元件的名稱，例如 **ToolTip on toolTip1**。清空文字即可移除工具提示。我在搭載 Apple 晶片的 macOS 上，用開發版透過 IDE 的自動化功能，對 C# 專案中的一個按鈕試過。OpenDevelop 的開發者說，這在 Visual Basic 專案中同樣可用。

![選取了新按鈕的表單及其屬性](images/designer-properties.png)

在表單中，按兩下控制項會建立或找到它的預設事件處理常式並跳到那裡，在屬性面板中按兩下事件列會建立處理常式。在 WPF 視窗中，按兩下帶文字的元素（例如按鈕）是就地編輯文字，不會建立 `Click` 處理常式。這些按兩下的行為是從設計工具的原始碼得知的，沒有用滑鼠試過。

兩個設計工具中，拖曳和選取用的按一下都是以真正的指標輸入完成的。屬性修改和事件是透過 IDE 的自動化動作執行的，不是在屬性面板中用滑鼠操作。

## 如果設計檢視是空的 {#if-the-design-view-is-empty}

請先建置方案。設計工具會載入建置產生的程式，所以從未建置過的專案沒有東西可以顯示。
