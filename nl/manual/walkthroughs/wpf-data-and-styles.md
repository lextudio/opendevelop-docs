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

Het sjabloon bepaalt hoe één item eruitziet. In de designer is de lijst leeg, omdat het programma niet wordt uitgevoerd.

Markeer deze stap daarna als voltooid.

## 6. De XAML-brongenerator inschakelen {#generator}

De volgende twee stappen hebben C# en de XAML-brongenerator van OpenAvalon nodig, die XAML bij het bouwen naar C# compileert. Sla ze over in een Visual Basic-project of een project voor WPF van Microsoft.

Klik in het deelvenster Projecten met de rechtermuisknop op het project en kies "Projectbestand bewerken". Voeg deze regel toe binnen \<PropertyGroup> en sla het bestand op:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

De generator is een preview.

## 7. C# in de XAML schrijven {#expression}

Voeg in MainWindow.xaml deze regel toe boven \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

Wat na \{= komt, is een C#-expressie. Die wordt één keer berekend, wanneer het venster wordt gemaakt; gebruik een binding voor een waarde die verandert.

Markeer deze stap daarna als voltooid.

## 8. Binden met x:Bind {#xbind}

Voeg deze regels toe aan de klasse van het venster, in de code ervan:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

Voeg in MainWindow.xaml deze regels toe boven \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind leest uit het venster zelf, niet uit de DataContext ervan, en kan voor een gebeurtenis een methode aanroepen. De build controleert het: spel UserName verkeerd en de build stopt en noemt de regel. Standaard wordt de waarde één keer gelezen; voeg Mode=OneWay toe voor een waarde die verandert.

Markeer deze stap daarna als voltooid.

## 9. Het programma uitvoeren {#run}

Druk op F5. Typ iets in het vak en de tekst eronder verandert mee. De lijst toont Basil en Mint. Met de laatste drie stappen ziet u ook de dag en uw gebruikersnaam, en de knop maakt het vak leeg.

Knop in de IDE: **Foutopsporing starten**

## Meer lezen {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
