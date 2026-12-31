<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Zobrazte data v okně WPF

Svažte ovládací prvky s daty, dejte jim společný vzhled a zobrazte seznam.

Toto je průvodce **Zobrazte data v okně WPF** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte projekt WPF {#create}

Vyberte aplikaci WPF, zadejte název a vytvořte řešení. „OpenAvalon WPF Application“ běží ve Windows, macOS i Linuxu.

Tlačítko v IDE: **Nové řešení**

## 2. Svažte jeden ovládací prvek s druhým {#bind}

Otevřete MainWindow.xaml a mezi \<Grid> a \</Grid> napište tyto řádky:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Vazba spojuje vlastnost s daty; zde se text řídí tím, co někdo napíše do pole nad ním.

## 3. Dejte všem textům stejný vzhled {#style}

Přidejte tyto řádky nad \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Styl bez názvu platí pro každý TextBlock, který vložíte do okna. Seznam, který přidáte později, má vlastní šablonu a styl na ni nepůsobí. Návrhové zobrazení ukáže změnu okamžitě.

Potom tento krok označte jako hotový.

## 4. Dejte oknu nějaká data {#data}

Otevřete kód okna. V C# přidejte řádky pod InitializeComponent, ve Visual Basicu je přidejte dovnitř třídy.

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

Ovládací prvky okna hledají svá data v jeho DataContext.

Potom tento krok označte jako hotový.

## 5. Zobrazte data v seznamu {#list}

V MainWindow.xaml přidejte tyto řádky nad \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Šablona určuje, jak vypadá jedna položka. V návrháři je seznam prázdný, protože program neběží.

Potom tento krok označte jako hotový.

## 6. Zapněte generátor zdrojového kódu XAML {#generator}

Dva následující kroky vyžadují C# a generátor zdrojového kódu XAML z OpenAvalonu, který při sestavení překládá XAML do C#. V projektu Visual Basic nebo v projektu pro WPF od Microsoftu je přeskočte.

Na panelu Projekty klikněte na projekt pravým tlačítkem a zvolte „Upravit soubor projektu“. Přidejte tento řádek dovnitř \<PropertyGroup> a soubor uložte:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Generátor je ve verzi preview.

## 7. Pište C# v XAML {#expression}

V souboru MainWindow.xaml přidejte tento řádek nad \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

To, co následuje za \{=, je výraz jazyka C#. Vypočítá se jednou, při vytvoření okna; pro hodnotu, která se mění, použijte vazbu.

Potom tento krok označte jako hotový.

## 8. Vazba pomocí x:Bind {#xbind}

Do třídy okna v jeho kódu přidejte tyto řádky:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

V souboru MainWindow.xaml přidejte tyto řádky nad \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind čte ze samotného okna, ne z jeho DataContext, a může pro událost volat metodu. Sestavení to kontroluje: napíšete-li UserName chybně, sestavení se zastaví a uvede řádek. Ve výchozím nastavení se hodnota přečte jednou; pro hodnotu, která se mění, přidejte Mode=OneWay.

Potom tento krok označte jako hotový.

## 9. Spusťte program {#run}

Stiskněte F5. Pište do pole a text pod ním se bude měnit. Seznam ukazuje Basil a Mint. Po posledních třech krocích uvidíte také den v týdnu a své uživatelské jméno a tlačítko vyprázdní pole.

Tlačítko v IDE: **Spustit ladění**

## Další informace {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
