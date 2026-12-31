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

## 6. Slå på XAML-kildegeneratoren {#generator}

De to neste trinnene krever C# og XAML-kildegeneratoren i OpenAvalon, som kompilerer XAML til C# når du bygger. Hopp over dem i et Visual Basic-prosjekt eller et prosjekt for Microsofts WPF.

Høyreklikk på prosjektet i panelet Prosjekter og velg «Rediger prosjektfil». Legg til denne linjen inne i \<PropertyGroup> og lagre filen:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Generatoren er en forhåndsversjon.

## 7. Skriv C# i XAML {#expression}

Legg til denne linjen over \</StackPanel> i MainWindow.xaml:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

Det som følger etter \{=, er et C#-uttrykk. Det beregnes én gang, når vinduet opprettes; bruk en binding for en verdi som endres.

Merk deretter dette trinnet som fullført.

## 8. Bind med x:Bind {#xbind}

Legg til disse linjene i klassen til vinduet, i koden:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

Legg til disse linjene over \</StackPanel> i MainWindow.xaml:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind leser fra selve vinduet, ikke fra DataContext, og kan kalle en metode for en hendelse. Bygget kontrollerer det: staver du UserName feil, stopper bygget og oppgir linjen. Som standard leses verdien én gang; legg til Mode=OneWay for en verdi som endres.

Merk deretter dette trinnet som fullført.

## 9. Kjør programmet {#run}

Trykk på F5. Skriv i boksen, så følger teksten under med. Listen viser Basil og Mint. Med de tre siste trinnene ser du også ukedagen og brukernavnet ditt, og knappen tømmer boksen.

Knapp i IDE-en: **Start feilsøking**

## Les mer {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
