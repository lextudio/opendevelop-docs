<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Visa data i ett WPF-fönster

Bind kontroller till data, ge dem ett gemensamt utseende och visa en lista.

Det här är genomgången **Visa data i ett WPF-fönster** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett WPF-projekt {#create}

Välj ett WPF-program, ange ett namn och skapa lösningen. "OpenAvalon WPF Application" fungerar på Windows, macOS och Linux.

Knapp i IDE:n: **Ny lösning**

## 2. Bind en kontroll till en annan {#bind}

Öppna MainWindow.xaml och skriv de här raderna mellan \<Grid> och \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

En bindning kopplar en egenskap till data. Här följer texten det som någon skriver i rutan ovanför.

## 3. Ge alla texter samma utseende {#style}

Lägg till de här raderna ovanför \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

En stil utan namn gäller för varje TextBlock som du placerar i fönstret. Listan som du lägger till senare har en egen mall som stilen inte når. Designvyn visar ändringen direkt.

Markera sedan steget som klart.

## 4. Ge fönstret lite data {#data}

Öppna fönstrets kod. I C# lägger du till raderna under InitializeComponent, i Visual Basic lägger du till dem inuti klassen.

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

Kontrollerna i ett fönster söker sina data i fönstrets DataContext.

Markera sedan steget som klart.

## 5. Visa dem i en lista {#list}

Lägg till de här raderna ovanför \</StackPanel> i MainWindow.xaml:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Mallen bestämmer hur ett objekt ser ut. Listan är tom i designern eftersom programmet inte körs.

Markera sedan steget som klart.

## 6. Kör programmet {#run}

Tryck på F5. Skriv i rutan så följer texten under med. Listan visar Basil och Mint.

Knapp i IDE:n: **Starta felsökning**

## Läs mer {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
