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

## 6. Attivare il generatore di codice sorgente XAML {#generator}

I due passaggi successivi richiedono C# e il generatore di codice sorgente XAML di OpenAvalon, che compila lo XAML in C# durante la compilazione. In un progetto Visual Basic, o in un progetto per il WPF di Microsoft, saltali.

Nel riquadro Progetti fai clic con il pulsante destro del mouse sul progetto e scegli "Modifica file di progetto". Aggiungi questa riga dentro \<PropertyGroup> e salva il file:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Il generatore è in anteprima.

## 7. Scrivere C# nello XAML {#expression}

In MainWindow.xaml aggiungi questa riga sopra \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

Ciò che segue \{= è un'espressione C#. Viene calcolata una volta, quando viene creata la finestra; per un valore che cambia usa un'associazione.

Poi contrassegna questo passaggio come completato.

## 8. Associare con x:Bind {#xbind}

Aggiungi queste righe alla classe della finestra, nel suo codice:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

In MainWindow.xaml aggiungi queste righe sopra \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind legge dalla finestra stessa, non dal suo DataContext, e può chiamare un metodo per un evento. La compilazione lo controlla: scrivi male UserName e la compilazione si ferma indicando la riga. Per impostazione predefinita il valore viene letto una volta; aggiungi Mode=OneWay per un valore che cambia.

Poi contrassegna questo passaggio come completato.

## 9. Esegui il programma {#run}

Premi F5. Scrivi nella casella e il testo sotto cambia di conseguenza. L'elenco mostra Basil e Mint. Con gli ultimi tre passaggi vedi anche il giorno e il tuo nome utente, e il pulsante svuota la casella.

Pulsante nell’IDE: **Avvia debug**

## Altre informazioni {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
