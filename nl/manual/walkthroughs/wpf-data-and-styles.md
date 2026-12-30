<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Gegevens tonen in een WPF-venster

Bind besturingselementen aan gegevens, geef ze hetzelfde uiterlijk en toon een lijst.

Dit is de rondleiding **Gegevens tonen in een WPF-venster** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een WPF-project maken {#create}

Kies een WPF-toepassing, voer een naam in en maak de oplossing. "OpenAvalon WPF Application" werkt op Windows, macOS en Linux.

Knop in de IDE: **Nieuwe oplossing**

## 2. Het ene besturingselement aan het andere binden {#bind}

Open MainWindow.xaml en schrijf deze regels tussen \<Grid> en \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Een binding verbindt een eigenschap met gegevens. Hier volgt de tekst wat iemand in het vak erboven typt.

## 3. Alle teksten hetzelfde uiterlijk geven {#style}

Voeg deze regels toe boven \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Een stijl zonder naam geldt voor elke TextBlock die u in het venster zet. De lijst die u later toevoegt, heeft een eigen sjabloon; daarop werkt de stijl niet. De ontwerpweergave toont de wijziging meteen.

Markeer deze stap daarna als voltooid.

## 4. Het venster gegevens geven {#data}

Open de code van het venster. Voeg de regels in C# toe onder InitializeComponent en in Visual Basic binnen de klasse.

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

De besturingselementen van een venster zoeken hun gegevens in de DataContext van dat venster.

Markeer deze stap daarna als voltooid.

## 5. De gegevens in een lijst tonen {#list}

Voeg in MainWindow.xaml deze regels toe boven \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Het sjabloon bepaalt hoe één item eruitziet. In de ontwerper is de lijst leeg, omdat het programma niet wordt uitgevoerd.

Markeer deze stap daarna als voltooid.

## 6. Het programma uitvoeren {#run}

Druk op F5. Typ iets in het vak en de tekst eronder verandert mee. De lijst toont Basil en Mint.

Knop in de IDE: **Foutopsporing starten**

## Meer lezen {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
