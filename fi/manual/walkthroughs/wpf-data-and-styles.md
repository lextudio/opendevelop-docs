<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Näytä tietoja WPF-ikkunassa

Sido ohjausobjekteja tietoihin, anna niille yhteinen ulkoasu ja näytä luettelo.

Tämä on IDE:n opastus **Näytä tietoja WPF-ikkunassa**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo WPF-projekti {#create}

Valitse WPF-sovellus, anna nimi ja luo ratkaisu. "OpenAvalon WPF Application" toimii Windowsissa, macOS:ssä ja Linuxissa.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Sido ohjausobjekti toiseen {#bind}

Avaa MainWindow.xaml ja kirjoita nämä rivit tunnisteiden \<Grid> ja \</Grid> väliin:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Sidonta yhdistää ominaisuuden tietoihin; tässä teksti seuraa sitä, mitä yläpuolella olevaan ruutuun kirjoitetaan.

## 3. Anna kaikille teksteille sama ulkoasu {#style}

Lisää nämä rivit \<Grid>-rivin yläpuolelle:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Nimetön tyyli koskee jokaista TextBlock-elementtiä, jonka lisäät ikkunaan. Myöhemmin lisättävällä luettelolla on oma mallinsa, johon tyyli ei vaikuta. Suunnittelunäkymä näyttää muutoksen heti.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Anna ikkunalle tietoja {#data}

Avaa ikkunan koodi. Lisää rivit C#:ssa InitializeComponent-rivin alapuolelle ja Visual Basicissa luokan sisään.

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

Ikkunan ohjausobjektit etsivät tietonsa sen DataContextista.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Näytä ne luettelossa {#list}

Lisää MainWindow.xaml-tiedostossa nämä rivit \</StackPanel>-rivin yläpuolelle:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Malli kertoo, miltä yksi kohde näyttää. Luettelo on suunnittelunäkymässä tyhjä, koska ohjelma ei ole käynnissä.

Merkitse sitten tämä vaihe tehdyksi.

## 6. Suorita ohjelma {#run}

Paina F5. Kirjoita ruutuun, niin alla oleva teksti seuraa mukana. Luettelossa näkyvät Basil ja Mint.

Painike IDE:ssä: **Aloita virheenkorjaus**

## Lue lisää {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
