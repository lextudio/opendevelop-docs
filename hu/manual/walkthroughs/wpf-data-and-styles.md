<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Adatok megjelenítése WPF-ablakban

Kössön vezérlőket adatokhoz, adjon nekik közös megjelenést, és jelenítsen meg egy listát.

Ez az IDE **Adatok megjelenítése WPF-ablakban** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. WPF-projekt létrehozása {#create}

Válasszon egy WPF-alkalmazást, adjon meg egy nevet, és hozza létre a megoldást. Az „OpenAvalon WPF Application” Windows, macOS és Linux rendszeren is fut.

Gomb az IDE-ben: **Új megoldás**

## 2. Vezérlő kötése egy másikhoz {#bind}

Nyissa meg a MainWindow.xaml fájlt, és írja ezeket a sorokat a \<Grid> és a \</Grid> közé:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

A kötés egy tulajdonságot adatokkal kapcsol össze; itt a szöveg azt követi, amit valaki a fölötte lévő mezőbe ír.

## 3. Azonos megjelenés minden szövegnek {#style}

Írja be ezeket a sorokat a \<Grid> fölé:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

A név nélküli stílus minden olyan TextBlock elemre érvényes, amelyet az ablakba tesz. A később hozzáadott listának saját sablonja van, arra a stílus nem hat. A tervezőnézet azonnal mutatja a változást.

Ezután jelölje késznek ezt a lépést.

## 4. Adatok az ablaknak {#data}

Nyissa meg az ablak kódját. C# esetén az InitializeComponent alá, Visual Basic esetén az osztályon belülre írja a sorokat.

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

Az ablak vezérlői az ablak DataContext tulajdonságában keresik az adataikat.

Ezután jelölje késznek ezt a lépést.

## 5. Megjelenítés listában {#list}

A MainWindow.xaml fájlban írja be ezeket a sorokat a \</StackPanel> fölé:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

A sablon megadja, hogyan néz ki egy elem. A lista a tervezőben üres, mert a program nem fut.

Ezután jelölje késznek ezt a lépést.

## 6. A XAML-forrásgenerátor bekapcsolása {#generator}

A következő két lépéshez C# és az OpenAvalon XAML-forrásgenerátora kell, amely a buildeléskor C#-ra fordítja a XAML-t. Visual Basic-projektben vagy a Microsoft WPF-jét használó projektben hagyja ki őket.

A Projektek panelen kattintson a jobb gombbal a projektre, és válassza a „Projektfájl szerkesztése” lehetőséget. Vegye fel ezt a sort a \<PropertyGroup> elembe, és mentse a fájlt:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

A generátor előzetes verzió.

## 7. C# írása a XAML-ben {#expression}

A MainWindow.xaml fájlban vegye fel ezt a sort a \</StackPanel> fölé:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

A \{= utáni rész egy C#-kifejezés. Egyszer számítódik ki, az ablak létrehozásakor; változó értékhez használjon adatkötést.

Ezután jelölje ezt a lépést késznek.

## 8. Kötés x:Bind segítségével {#xbind}

Az ablak kódjában vegye fel ezeket a sorokat az ablak osztályába:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

A MainWindow.xaml fájlban vegye fel ezeket a sorokat a \</StackPanel> fölé:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

Az x:Bind magából az ablakból olvas, nem annak DataContextjéből, és eseményhez metódust is hívhat. A build ellenőrzi: ha elírja a UserName nevet, a build leáll, és megadja a sort. Alapértelmezés szerint az érték egyszer olvasódik ki; változó értékhez adja hozzá a Mode=OneWay beállítást.

Ezután jelölje ezt a lépést késznek.

## 9. A program futtatása {#run}

Nyomja le az F5 billentyűt. Írjon a mezőbe, és az alatta lévő szöveg követi. A lista ezt mutatja: Basil és Mint. Az utolsó három lépéssel a hét napja és a felhasználóneve is megjelenik, a gomb pedig kiüríti a mezőt.

Gomb az IDE-ben: **Hibakeresés indítása**

## További információ {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
