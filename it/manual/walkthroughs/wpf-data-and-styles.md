<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Mostra dati in una finestra WPF

Associa i controlli ai dati, dai loro un aspetto comune e mostra un elenco.

Questa è la guida passo passo **Mostra dati in una finestra WPF** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un progetto WPF {#create}

Scegli un'applicazione WPF, inserisci un nome e crea la soluzione. "OpenAvalon WPF Application" funziona su Windows, macOS e Linux.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Associa un controllo a un altro {#bind}

Apri MainWindow.xaml e scrivi queste righe tra \<Grid> e \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Un'associazione collega una proprietà ai dati; qui il testo segue ciò che si scrive nella casella sopra.

## 3. Dai lo stesso aspetto a tutti i testi {#style}

Aggiungi queste righe sopra \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Uno stile senza nome vale per ogni TextBlock che inserisci nella finestra. L'elenco che aggiungerai più avanti ha un modello proprio, a cui lo stile non arriva. La visualizzazione di progettazione mostra subito la modifica.

Poi segna questo passaggio come completato.

## 4. Dai alcuni dati alla finestra {#data}

Apri il codice della finestra. In C#, aggiungi le righe sotto InitializeComponent; in Visual Basic, aggiungile all'interno della classe.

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

I controlli di una finestra cercano i loro dati nel suo DataContext.

Poi segna questo passaggio come completato.

## 5. Mostrali in un elenco {#list}

In MainWindow.xaml, aggiungi queste righe sopra \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Il modello indica l'aspetto di un elemento. Nella finestra di progettazione l'elenco è vuoto, perché il programma non è in esecuzione.

Poi segna questo passaggio come completato.

## 6. Esegui il programma {#run}

Premi F5. Scrivi nella casella e il testo sotto cambia di conseguenza. L'elenco mostra Basil e Mint.

Pulsante nell’IDE: **Avvia debug**

## Altre informazioni {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
