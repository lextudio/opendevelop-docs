<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Daten in einem WPF-Fenster anzeigen

Binden Sie Steuerelemente an Daten, geben Sie ihnen ein einheitliches Aussehen und zeigen Sie eine Liste an.

Dies ist die Einführung **Daten in einem WPF-Fenster anzeigen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein WPF-Projekt anlegen {#create}

Wählen Sie eine WPF-Anwendung, geben Sie einen Namen ein und erstellen Sie die Projektmappe. „OpenAvalon WPF Application“ läuft unter Windows, macOS und Linux.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Ein Steuerelement an ein anderes binden {#bind}

Öffnen Sie MainWindow.xaml und schreiben Sie diese Zeilen zwischen \<Grid> und \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Eine Bindung verbindet eine Eigenschaft mit Daten; hier folgt der Text dem, was jemand in das Feld darüber eingibt.

## 3. Allen Texten dasselbe Aussehen geben {#style}

Fügen Sie diese Zeilen über \<Grid> ein:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Ein Stil ohne Namen gilt für jeden TextBlock, den Sie in das Fenster setzen. Die Liste, die Sie später hinzufügen, hat eine eigene Vorlage; auf sie wirkt der Stil nicht. Die Entwurfsansicht zeigt die Änderung sofort.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Dem Fenster Daten geben {#data}

Öffnen Sie den Code des Fensters. Fügen Sie die Zeilen in C# unter InitializeComponent ein, in Visual Basic innerhalb der Klasse.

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

Die Steuerelemente eines Fensters suchen ihre Daten in dessen DataContext.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Die Daten in einer Liste anzeigen {#list}

Fügen Sie in MainWindow.xaml diese Zeilen über \</StackPanel> ein:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Die Vorlage legt fest, wie ein Element aussieht. Im Designer ist die Liste leer, weil das Programm nicht läuft.

Markieren Sie diesen Schritt dann als erledigt.

## 6. Den XAML-Quellgenerator einschalten {#generator}

Die nächsten zwei Schritte brauchen C# und den XAML-Quellgenerator von OpenAvalon, der XAML beim Erstellen in C# übersetzt. In einem Visual Basic-Projekt oder einem Projekt für Microsofts WPF lassen Sie sie aus.

Klicken Sie im Bereich "Projekte" mit der rechten Maustaste auf das Projekt und wählen Sie "Projektdatei bearbeiten". Fügen Sie diese Zeile in \<PropertyGroup> ein und speichern Sie die Datei:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Der Generator ist eine Vorschau.

## 7. C# in XAML schreiben {#expression}

Fügen Sie in MainWindow.xaml diese Zeile oberhalb von \</StackPanel> ein:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

Was auf \{= folgt, ist ein C#-Ausdruck. Er wird einmal berechnet, wenn das Fenster erstellt wird; verwenden Sie für einen veränderlichen Wert eine Bindung.

Markieren Sie dann diesen Schritt als erledigt.

## 8. Mit x:Bind binden {#xbind}

Fügen Sie der Klasse des Fensters in ihrem Code diese Zeilen hinzu:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

Fügen Sie in MainWindow.xaml diese Zeilen oberhalb von \</StackPanel> ein:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind liest aus dem Fenster selbst, nicht aus seinem DataContext, und kann für ein Ereignis eine Methode aufrufen. Der Build prüft es: Schreiben Sie UserName falsch, bricht der Build ab und nennt die Zeile. Standardmäßig wird der Wert einmal gelesen; fügen Sie für einen veränderlichen Wert Mode=OneWay hinzu.

Markieren Sie dann diesen Schritt als erledigt.

## 9. Das Programm ausführen {#run}

Drücken Sie F5. Geben Sie etwas in das Feld ein, und der Text darunter folgt. Die Liste zeigt Basil und Mint. Mit den letzten drei Schritten sehen Sie außerdem den Wochentag und Ihren Benutzernamen, und die Schaltfläche leert das Feld.

Schaltfläche in der IDE: **Debuggen starten**

## Mehr dazu {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
