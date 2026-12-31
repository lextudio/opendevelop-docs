<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# WPF ウィンドウにデータを表示する

コントロールをデータにバインドし、外観をそろえて、リストを表示します。

これは IDE のチュートリアル**WPF ウィンドウにデータを表示する**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. WPF プロジェクトを作成する {#create}

WPF アプリケーションを選び、名前を入力してソリューションを作成します。「OpenAvalon WPF Application」は Windows、macOS、Linux で動作します。

IDE のボタン: **新しいソリューション**

## 2. コントロールを別のコントロールにバインドする {#bind}

MainWindow.xaml を開き、\<Grid> と \</Grid> の間に次の行を書きます:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

バインドはプロパティとデータを結び付けます。ここでは、上のボックスに入力した内容にテキストが追従します。

## 3. すべてのテキストの外観をそろえる {#style}

\<Grid> の上に次の行を追加します:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

名前のないスタイルは、ウィンドウに置いたすべての TextBlock に適用されます。後で追加するリストには独自のテンプレートがあり、このスタイルは適用されません。デザイン ビューに変更がすぐに表示されます。

その後、このステップを完了にしてください。

## 4. ウィンドウにデータを渡す {#data}

ウィンドウのコードを開きます。C# では InitializeComponent の下に、Visual Basic ではクラスの中に次の行を追加します。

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

ウィンドウのコントロールは、その DataContext からデータを探します。

その後、このステップを完了にしてください。

## 5. リストに表示する {#list}

MainWindow.xaml で、\</StackPanel> の上に次の行を追加します:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

テンプレートは 1 つの項目の見た目を決めます。プログラムが実行されていないため、デザイナーではリストは空です。

その後、このステップを完了にしてください。

## 6. XAML ソース ジェネレーターを有効にする {#generator}

次の 2 つの手順には、C# と OpenAvalon の XAML ソース ジェネレーターが必要です。これはビルド時に XAML を C# にコンパイルします。Visual Basic のプロジェクトや Microsoft の WPF を使うプロジェクトでは、この 2 つを省いてください。

\[プロジェクト\] パッドでプロジェクトを右クリックし、「プロジェクト ファイルの編集」を選びます。\<PropertyGroup> の中に次の行を追加して、ファイルを保存します。

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

このジェネレーターはプレビュー版です。

## 7. XAML に C# を書く {#expression}

MainWindow.xaml の \</StackPanel> の上に次の行を追加します。

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

\{= に続く部分は C# の式です。ウィンドウを作るときに一度だけ計算されます。変化する値にはバインディングを使ってください。

そのあと、この手順を完了にします。

## 8. x:Bind でバインドする {#xbind}

ウィンドウのコードで、クラスに次の行を追加します。

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

MainWindow.xaml の \</StackPanel> の上に次の行を追加します。

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind は DataContext ではなくウィンドウ自体から読み取り、イベントでメソッドを呼び出すこともできます。ビルド時にチェックされます。UserName を書き間違えると、ビルドは停止して該当する行を示します。値は既定で一度だけ読み取られます。変化する値には Mode=OneWay を追加します。

そのあと、この手順を完了にします。

## 9. プログラムを実行する {#run}

F5 キーを押します。ボックスに入力すると、下のテキストが追従します。リストには Basil と Mint が表示されます。最後の 3 つの手順を行うと、曜日とユーザー名も表示され、ボタンで入力欄が空になります。

IDE のボタン: **デバッグの開始**

## 関連項目 {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
