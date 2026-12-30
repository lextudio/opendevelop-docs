<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Vis data i et WPF-vindu

Bind kontroller til data, gi dem et felles utseende og vis en liste.

Dette er gjennomgangen **Vis data i et WPF-vindu** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et WPF-prosjekt {#create}

Velg et WPF-program, skriv inn et navn og opprett løsningen. "OpenAvalon WPF Application" virker på Windows, macOS og Linux.

Knapp i IDE-en: **Ny løsning**

## 2. Bind en kontroll til en annen {#bind}

Åpne MainWindow.xaml og skriv disse linjene mellom \<Grid> og \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

En binding knytter en egenskap til data. Her følger teksten det som skrives i boksen over.

## 3. Gi alle tekster samme utseende {#style}

Legg til disse linjene over \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

En stil uten navn gjelder for hver TextBlock du setter inn i vinduet. Listen du legger til senere, har sin egen mal, som stilen ikke virker på. Designvisningen viser endringen med en gang.

Merk deretter trinnet som fullført.

## 4. Gi vinduet noen data {#data}

Åpne koden til vinduet. I C# legger du til linjene under InitializeComponent, i Visual Basic legger du dem til inne i klassen.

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

Kontrollene i et vindu leter etter data i vinduets DataContext.

Merk deretter trinnet som fullført.

## 5. Vis dataene i en liste {#list}

Legg til disse linjene over \</StackPanel> i MainWindow.xaml:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Malen bestemmer hvordan ett element ser ut. Listen er tom i designeren fordi programmet ikke kjører.

Merk deretter trinnet som fullført.

## 6. Kjør programmet {#run}

Trykk på F5. Skriv i boksen, så følger teksten under med. Listen viser Basil og Mint.

Knapp i IDE-en: **Start feilsøking**

## Les mer {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
