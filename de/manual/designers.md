# Visuelle Designer

Ein Designer zeigt ein Fenster oder Formular so, wie es aussieht, neben seinem Code. OpenDevelop hat einen für XAML-Dateien von WPF-Programmen und einen für Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihr erstes WPF-Programm](walkthroughs/first-wpf-program.md), [Daten in einem WPF-Fenster anzeigen](walkthroughs/wpf-data-and-styles.md), [Ihr erstes Windows Forms-Programm](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Die Entwurfsansicht {#the-design-view}

Wenn Sie eine `.xaml`-Datei oder die Hauptdatei eines Formulars öffnen, zeigt der Editor zwei Teile: oben den Entwurf und unten den Code. Die Registerkarten unter dem Entwurf wechseln zwischen den beiden Ansichten. Eine Zeile über den Registerkarten sagt, welcher Designer das Bild gezeichnet hat, etwa „Rendered by OpenAvalon design host“.

![Die Entwurfsansicht eines Fensters mit seinem XAML darunter](../../manual/images/designer.png)

Die Symbolleiste über dem Entwurf enthält den Zoom des Bildes. Wählen Sie **Eigenschaften** im Menü **Ansicht**, um die Eigenschaften des ausgewählten Elements zu sehen. **Ansicht > Gliederung** zeigt die Elemente als Baum.

### Einem Teil mehr Platz geben {#split-bar}

Die Leiste mit den Registerkarten liegt zwischen Entwurf und Code. Ziehen Sie sie, um einen der beiden Teile größer zu machen. Ihre Schaltflächen vertauschen die beiden Teile, verschieben den zweiten in ein eigenes Fenster, stellen sie nebeneinander oder übereinander und klappen den zweiten weg. Das habe ich noch nicht ausprobiert.

### XAML neben dem Entwurf tippen {#live-design}

Der Entwurf eines WPF-Fensters folgt dem XAML, das Sie darunter eingeben, etwa eine halbe Sekunde nach der letzten Taste. Eine Änderung im Entwurf erscheint sofort im XAML. Ein geöffneter Entwurf zeigt geänderte Steuerelemente auch nach einem Build.

Solange das XAML einen Fehler hat, bleibt der letzte vollständige Entwurf stehen, und die Statuszeile sagt, was falsch ist. Sie können im Entwurf nichts ändern, bis das XAML wieder stimmt. Die Datei behält, was Sie getippt haben.

Das habe ich noch nicht ausprobiert.

::: warning Von 6.0.0 aktualisieren
In 6.0.0 kann Text, den Sie nach einem Klick auf die Registerkarte **Entwurf** eingeben, in der gespeicherten Datei fehlen. Version 6.0.1 behebt das. Siehe [Updates](installation.md#updates).
:::

## WPF-Programme {#wpf-programs}

Unter Windows wird ein Programm, das Microsoft WPF verwendet, von Microsofts eigenem Designhost gezeichnet. Unter macOS und Linux gibt es diesen Host nicht, daher meldet die Entwurfsansicht, dass das Projekt Microsoft WPF verwendet, das nur unter Windows läuft. Ein Programm, das OpenAvalon verwendet, wird auf jedem System gezeichnet. Siehe [Ein WPF- oder Windows Forms-Programm migrieren](../ui-framework/migrating.md) und [Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md).

## Windows Forms-Programme {#windows-forms-programs}

Ein Formular wird vom Designhost von OpenAvalon gezeichnet. Die Registerkarten sind **Entwurf** und **Quellcode**. Zu einem Formular, das für Microsofts Windows Forms erstellt wurde, siehe [Ein WPF- oder Windows Forms-Programm migrieren](../ui-framework/migrating.md#windows-forms).

## Ein Fenster oder Formular bearbeiten {#edit-a-window-or-a-form}

OpenDevelop ist selbst ein OpenAvalon-Programm, und OpenAvalon ist der Designer, der auf jedem System funktioniert. Diese Schritte wurden mit einem OpenAvalon-Fenster ausprobiert; die Unterschiede bei Windows Forms folgen. Die Designer von Microsoft WPF und Microsoft Windows Forms, die es nur unter Windows gibt, wurden nicht ausprobiert.

1. Blenden Sie den Bereich **Toolbox** ein. Er listet die Steuerelemente auf, die Sie hinzufügen können, in den Gruppen von Visual Studio: **Allgemeine WPF-Steuerelemente** und **Alle WPF-Steuerelemente** bei einem WPF-Fenster. Die Steuerelemente Ihres eigenen Projekts und seiner Verweise kommen zuerst. Scrollen Sie durch die Liste, oder geben Sie im Feld oben etwas ein, um sie einzugrenzen.
2. Ziehen Sie ein Steuerelement aus dem Bereich auf den Entwurf. Der Designer fügt dem XAML ein Element hinzu und wählt es aus. Es gibt [andere Wege](#place-a-control).
3. Klicken Sie im Entwurf auf ein Element, um es auszuwählen, oder wählen Sie es unter **Ansicht > Gliederung**. Der Bereich **Eigenschaften** zeigt seine Eigenschaften. Ändern Sie eine, etwa `Content` einer Schaltfläche, und das XAML ändert sich mit. Ein Klick auf die Titelleiste des gezeichneten Fensters wählt das Fenster selbst aus, und ein Klick neben den Entwurf wählt nichts aus.
4. Drücken Sie im Bereich „Eigenschaften“ die Blitzschaltfläche, um die Ereignisse des Elements aufzulisten. Doppelklicken Sie auf den Namen `Click`, und der Designer fügt dem XAML `Click="Button_Click"` und `MainWindow.xaml.cs` eine leere Methode `Button_Click` hinzu und öffnet die Methode. Um [den Namen selbst zu wählen](#event-names), tippen Sie ihn neben das Ereignis und drücken Enter.
5. Speichern Sie die Datei. Die Änderungen stehen in den Quelldateien, sodass Sie sie auf der Registerkarte **XAML** lesen können.

Ab OpenDevelop 6.0.2 zeigt eine nicht verankerte Seite des ausgewählten Elements in Grau ihren Abstand zum Rand des Containers oder der Grid-Zelle.

![Der Bereich „Toolbox“ neben einem OpenAvalon-Fenster](../../manual/images/designer-tools.png)

Ein neues Steuerelement hat eine zu seinem Typ passende Größe: Eine Schaltfläche ist 75 breit und 23 hoch, im XAML festgelegt. Eine Bezeichnung oder ein Kontrollkästchen hat dort keine Größe und ist so groß wie sein Text. Ich habe das in einer Testversion von 6.0.0 unter macOS ausprobiert, auch mit einem Textfeld und einem Listenfeld, über die Automatisierung der IDE.

<a id="place-a-control"></a>**Andere Wege, ein Steuerelement hinzuzufügen.** Wählen Sie das Steuerelement im Bereich „Toolbox“ aus und klicken Sie dann in den Entwurf, um es mit seiner üblichen Größe zu platzieren, oder zeichnen Sie sein Rechteck mit der Maus. Esc hebt die Wahl auf. Ein Doppelklick oder Enter im Bereich „Toolbox“ fügt es dem ausgewählten Container hinzu. All das funktioniert auch bei einem Formular. Ich habe es noch nicht ausprobiert.

**Einfachere Werte im Bereich „Eigenschaften“.** Dies gilt für WPF-Fenster. Ich habe es mit einer Testversion von 6.0.0 unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` und Eigenschaften, die auch leer sein können, etwa `IsChecked` eines Kontrollkästchens, haben eine Dropdownliste mit den bekannten Werten. Sie können dennoch einen Wert eintippen, etwa `450` für eine Schriftstärke. `TextDecorations` ließ sich früher nicht bearbeiten.
- `FontFamily` listet die installierten Schriftarten auf, jede in ihren eigenen Buchstaben. Die Einträge von `TextDecorations` zeigen ihre Linien.
- `RowDefinitions` und `ColumnDefinitions` eines `Grid` zeigen die Größen als Text, etwa `40, *, Auto`, und Sie können dort tippen. Die Schaltfläche daneben öffnet je eine Zeile für jede Zeile oder Spalte, mit ihrer Nummer, ihrer Einheit und ihrer aktuellen Größe sowie Schaltflächen zum Einfügen und Löschen. Wenn Sie eine Zeile oder Spalte einfügen oder löschen, bleiben die Steuerelemente in den anderen dort, wo sie waren. Ein **Rückgängig** nimmt eine Änderung zurück. Ist eine Größe an Daten gebunden oder stehen alle Größen in einem Attribut wie `RowDefinitions="40,*"`, können Sie sie nur im XAML ändern. Diese beiden Fälle habe ich nicht ausprobiert. Dieser Editor wurde nur unter macOS geprüft.

**Das Menü „Bearbeiten“.** **Ausschneiden**, **Kopieren**, **Einfügen**, **Löschen**, **Rückgängig** und **Wiederherstellen** funktionieren auch im Entwurf, über das Menü und mit ihren Tasten. Ab 6.0.1 funktionieren sie auch direkt nach einem Klick auf die Registerkarte **Entwurf** und aus dem Bereich **Gliederung**. Umschalt+Klick oder Strg+Klick fügt ein Element der Auswahl hinzu oder entfernt es daraus.

### Einen Ereignishandler selbst benennen {#event-names}

Auch ein Name, den Sie im Bereich „Eigenschaften“ neben ein Ereignis tippen, erhält seine Methode.

- Drücken Sie Enter, und der Designer fügt die Methode hinzu. Sie bleiben im Bereich. Hat die Klasse bereits eine Methode mit diesem Namen, verwendet der Designer diese.
- Ein Name, den eine Methode nicht haben kann, etwa `class`, wird abgelehnt, und der Bereich zeigt wieder den alten Namen.
- Löschen Sie den Namen, um den Handler vom Element zu entfernen. Die Methode bleibt in Ihrem Code.
- Der Pfeil neben dem Namen listet die Methoden auf, die zum Ereignis passen. Wählen Sie eine, um sie zu verwenden. Das funktioniert in C# und Visual Basic, nicht in F#. F4 öffnet die Liste über die Tastatur.

In einem WPF-Fenster nimmt ein **Rückgängig** den Namen und die neue Methode zusammen zurück. Ich habe das in C#-, Visual Basic- und [F#](vb-fsharp-desktop.md#events-in-an-f-window)-Fenstern und in einem C#-Formular ausprobiert. In C# habe ich auch den Namen einer bereits vorhandenen Methode und die Liste in einem Fenster und in einem Formular ausprobiert.

### Am Raster verschieben und die Größe ändern {#raster}

Ein Element eines WPF-Fensters, das Sie verschieben oder dessen Größe Sie ändern, rastet an einem Raster von 8 ein, und das Raster wird im Entwurf angezeigt, bis Sie loslassen. Haben Sie in einer älteren Version etwas anderes gewählt, bleibt Ihre Wahl erhalten.

Die Symbolleiste über dem Entwurf hat eine Schaltfläche, die das Einrasten ausschaltet, eine Liste mit anderen Weiten und eine Schaltfläche, die das Raster beim Ziehen ausblendet. Eine weitere Schaltfläche schaltet die Hilfslinien zu anderen Elementen ein und aus.

Ein Formular rastet zunächst an Linien an den anderen Steuerelementen ein und zeigt dann kein Raster. Um ein Raster zu verwenden, wählen Sie in den Rasteroptionen unter **Extras > Optionen > Windows Forms-Designer** für **Ausrichtungsmodus** den Wert **Am Gitter einrasten**. Diese Einstellung habe ich nicht ausprobiert.

Ich habe das Verschieben und Ändern der Größe einer Schaltfläche in einem WPF-Fenster und das Ändern der Größe einer Schaltfläche in einem Formular mit den ersten Einstellungen ausprobiert.

### Die Schriftart an einer Stelle festlegen {#font-area}

Der Bereich „Eigenschaften“ hat Familie, Größe und Schriftschnitte der Schriftart des ausgewählten Elements zusammen an einer Stelle. Bei einem WPF-Element steht sie in der Kategorie **Text**, bei einem Windows Forms-Steuerelement in **Darstellung**.

- Wählen Sie eine Familie aus der Liste, oder tippen Sie ihren Namen ein.
- Wählen Sie eine Größe, oder tippen Sie sie ein. Eine Zahl allein ist in WPF in Pixeln. Bei einem Windows Forms-Steuerelement behält sie die Einheit, die die Schriftart hat, zunächst Punkt. Sie können auch die Einheit eingeben, etwa `18pt` oder `20px`. WPF-Fenster speichern Pixel, daher wird aus `18pt` der Wert `24`.
- Schaltflächen schalten Fett, Kursiv und Unterstreichen ein und aus. Ein Windows Forms-Steuerelement hat auch eine für Durchstreichen.

Ein Text, der keine Größe ist, ändert nichts. Ein **Rückgängig** nimmt eine Änderung zurück. Für Werte, die die Schaltflächen nicht haben, können Sie weiterhin die einzelnen Eigenschaften anzeigen, etwa `FontWeight`. Nur die einzelnen Eigenschaften sehen Sie, während Sie im Bereich suchen oder ihn nach Namen sortieren.

Ich habe das mit einem Textblock, einer Schaltfläche und einer Bezeichnung in WPF- und Windows Forms-Projekten mit OpenAvalon ausprobiert, mit einer Testversion von 6.0.0 unter macOS mit Apple Silicon, über die Automatisierung der IDE. Die Entwickler von OpenDevelop haben es unter Windows ausprobiert. Die Liste der Familien und mehrere gemeinsam ausgewählte Elemente habe ich nicht ausprobiert.

### Größe, Position und Ränder an einer Stelle festlegen {#layout-area}

Die ersten Zeilen der Kategorie **Layout** legen das Layout des ausgewählten Elements fest, für WPF-Elemente und für Windows Forms-Steuerelemente.

| Zeile | WPF | Windows Forms |
|---|---|---|
| Größe | Je ein Feld für Breite und Höhe. Ein leeres Feld bedeutet `Auto` | Ein Feld mit Breite und Höhe |
| Position | | `Location`, ein Feld mit X und Y |
| Ausrichtung | Je vier Schaltflächen für `HorizontalAlignment` und `VerticalAlignment`. Klicken Sie auf die aktive, um zum Standard zurückzukehren | |
| `Margin`, `Padding` | Ein Feld mit dem gesamten Wert: links, oben, rechts, unten | Dasselbe |

- Drücken Sie Enter oder verlassen Sie die Zeile, um einen Wert zu setzen. Esc holt den alten zurück. Die Zahlen einer Zeile werden zusammen gesetzt.
- Um alle vier Seiten auf einmal zu setzen, tippen Sie sie in das Feld, etwa `8,4` für links und rechts, dann oben und unten.
- Die Schaltfläche neben einem Wert mit mehreren Zahlen klappt für jede Seite ein Feld auf. Das habe ich nicht ausprobiert.
- Windows Forms nimmt hier nur ganze Zahlen. Was keine Zahl ist, ändert nichts.
- Die Markierung am Ende einer Zeile zeigt, dass das Element selbst den Wert setzt. Klicken Sie darauf, um zum Standard zurückzukehren.
- Die Schaltfläche **...** in der ersten Zeile zeigt auch die einzelnen Eigenschaften.

Die Felder für eine Breite, eine Höhe oder eine Schriftgröße in einem WPF-Fenster haben Pfeile und nehmen ein Wort oder eine Einheit an, etwa `Auto` oder `2in`. Ein falscher Wert erhält beim Tippen einen roten Rahmen mit dem Grund. Das habe ich noch nicht ausprobiert.

`BorderThickness` und `CornerRadius` in einem WPF-Fenster haben in ihren eigenen Zeilen dasselbe Feld. Die Ecken gehen von oben links im Uhrzeigersinn. Ein Wert, der nicht aus vier Zahlen besteht, etwa eine Bindung, wird als Text angezeigt.

### Farben und Pinsel wählen {#brush-area}

Klicken Sie im Bereich „Eigenschaften“ auf die Farbe einer Eigenschaft wie `Background` oder `BackColor`. Unter der Zeile öffnet sich ein Editor, und jede Änderung wird sofort im Entwurf angezeigt. Klicken Sie erneut auf die Farbe oder auf das Kreuz, um ihn zu schließen.

Für ein WPF-Element hat der Editor diese Registerkarten:

- **Kein Pinsel** entfernt den Pinsel.
- **Volltonfarbe** hat ein Feld zum Auswählen und Felder für die Zahlen der Farbe.
- **Farbverlauf** hat eine Leiste mit den Farben des Verlaufs und unter der Leiste einen kleinen Zeiger für jede Farbe. Klicken Sie auf die Leiste, um eine Farbe hinzuzufügen. Ziehen Sie ihren Zeiger, um sie zu verschieben, oder ziehen Sie den Zeiger nach unten und lassen los, um die Farbe zu entfernen. Wählen Sie über der Leiste **Linear** oder **Radial**. Die Schaltflächen daneben kehren den Verlauf um oder gehen zur vorherigen oder nächsten Farbe.
- **Bild** füllt die Eigenschaft mit einem Bild.
- **Ressourcen** enthält die Pinsel der Ressourcen des Fensters und die Systemfarben.

Ein Windows Forms-Steuerelement hat nur **Volltonfarbe** und **Ressourcen**. Die zweite listet die Farben mit Namen auf, etwa `Highlight`.

In einem Feld nimmt Esc zurück, was Sie getippt haben, und nach Enter bleiben Sie im Feld.

Während Sie im Bereich suchen, öffnet sich der Editor weiterhin unter der Zeile. Während Sie den Bereich nach Namen sortieren, öffnet er sich in einem eigenen Fenster. In beiden Fällen sind die Zeilen für das Layout wieder einzelne Eigenschaften.

Ein **Rückgängig** nimmt eine Änderung eines der beiden Editoren zurück. Ich habe die Zeilen für das Layout, einen früheren Entwurf der Felder für die vier Seiten, die Volltonfarbe und den Farbverlauf mit einer Schaltfläche und einem Rahmen in WPF sowie die Zeilen für das Layout und eine Farbe mit einer Schaltfläche in Windows Forms ausprobiert. Das war in Projekten mit OpenAvalon, mit einer Testversion von 6.0.0 unter macOS mit Apple Silicon, über die Automatisierung der IDE. Das Bild, das Ziehen in der Verlaufsleiste und mehrere gemeinsam ausgewählte Elemente habe ich nicht ausprobiert.

### Beispielwerte in einem WPF-Fenster anzeigen {#design-data}

Text, der aus einer Datenbindung stammt, ist im Entwurf leer, weil das Programm nicht läuft. Der Designer zeigt die Werte, die Sie mit dem Präfix `d:` schreiben. Das Programm ignoriert sie.

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` mit `d:DesignInstance` gibt den Bindungen ein Objekt. Mit `IsDesignTimeCreatable=True` erzeugt der Designer eine `Person` und zeigt ihre Werte. Ohne diese Angabe bleiben die gebundenen Texte leer.
- `d:` vor einer anderen Eigenschaft, etwa `d:Text`, setzt ihren Wert nur im Entwurf.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` füllt eine Liste mit erfundenen Elementen. Sie passen zu den Bindungen der Elementvorlage oder der Spalten.
- Ein Element wie `<d:Button>` gibt es nur im Entwurf.

Eine `ListBox`, `ListView` oder `DataGrid`, die Sie aus dem Bereich „Toolbox“ ziehen, erhält sofort Beispieldaten. Um das auszuschalten, deaktivieren Sie **Beispieldaten in neuen Listen anzeigen** unter **Extras > Optionen > Text-Editor > WPF-Editor**.

### Häufige Eigenschaften am Element ändern {#suggested-actions}

Ein ausgewähltes Element in einem WPF-Fenster hat eine Glühbirne neben sich. Klicken Sie darauf, oder drücken Sie Strg+. (die Punkttaste).

- **Allgemeine Eigenschaften** enthält die Eigenschaften, die Sie am häufigsten ändern, etwa `Text`, `FontSize` und `Margin`. Bei einer Liste schaltet `ShowSampleData` die Beispieldaten ein und aus.
- **Bindung** bindet eine Eigenschaft an Daten. Wählen Sie die Eigenschaft, geben Sie den Pfad ein, etwa `Name`, und wählen Sie **Binden**. **Entfernen** löscht die Bindung.

Ich habe die Beispielwerte und die Glühbirne in einem OpenAvalon-Fenster in einem Entwicklungsbuild unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert, nicht mit Maus oder Tastatur.

### Einen Wert in eine Ressource verschieben {#convert-to-resource}

Sie können einen Wert eines Elements in eine Ressource der Seite umwandeln und ihn dann auch für andere Elemente verwenden.

1. Wählen Sie das Element aus, zum Beispiel eine Schaltfläche mit rotem `Background`.
2. Klicken Sie im Bereich „Eigenschaften“ mit der rechten Maustaste auf den Namen der Eigenschaft und wählen Sie **In neue Ressource umwandeln**.
3. Geben Sie einen Namen ein, etwa `Accent`.

Der Designer verschiebt den Wert in die Ressourcen des Fensters und verweist darauf:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Den Befehl gibt es nur, wenn das Element selbst die Eigenschaft setzt, und nicht für eine Bindung oder einen Wert, der bereits eine Ressource ist. Der Name muss neu sein. Die Ressource kommt in die Datei, die Sie bearbeiten, nicht in `App.xaml`.

### Die Vorlage eines Steuerelements ändern {#copy-template}

Eine Vorlage sagt, wie ein Steuerelement gezeichnet wird. Sie können von der ausgehen, die das Steuerelement jetzt hat: Klicken Sie im Entwurf mit der rechten Maustaste auf das Steuerelement und wählen Sie **Vorlage bearbeiten > Kopie bearbeiten**. Der Designer schreibt die Vorlage mit den verwendeten Pinseln und Stilen in die Ressourcen des Fensters und setzt die `Template` des Steuerelements. Ändern Sie sie dann im XAML.

Das fügt viele Zeilen hinzu: Eine Schaltfläche erhält neun Pinsel und eine Vorlage. Die Namen haben eine Nummer, etwa `ButtonTemplate1`. Der Designer lehnt Vorlagen ab, die aus `App.xaml`, aus einer anderen Ressourcendatei oder aus einer Steuerelementbibliothek stammen.

Ein **Rückgängig** nimmt jeden der beiden Befehle zurück. Ich habe beide in einem OpenAvalon-Fenster ausprobiert, mit einer Testversion von 6.0.0 unter macOS mit Apple Silicon, über die Automatisierung der IDE. Die Vorlagen waren die einer Schaltfläche, eines Kontrollkästchens, eines bearbeitbaren Kombinationsfelds und eines Schiebereglers, und das Programm ließ sich weiterhin erstellen. Microsoft WPF und die Fälle, die der Designer bei einer Vorlage ablehnt, habe ich nicht ausprobiert.

### Windows Forms {#windows-forms}

Die Schritte sind bei einem Formular dieselben. Bei einem Formular hat der Bereich „Toolbox“ die Gruppen, die Visual Studio für Windows Forms hat, etwa **Allgemeine Steuerelemente** und **Container**. Wenn Sie ein Steuerelement eines anderen Projekts der Projektmappe ablegen, fügt der Designer den Projektverweis hinzu. Das habe ich nicht ausprobiert. Eine abgelegte Schaltfläche wird zu einem Feld `button1` und Code, der es erzeugt. Ein geänderter `Text` wird zu einer Zeile `button1.Text = "Clear";`, und ein Ereignis wird zu einer Zeile wie `button1.Click += ClearClicked;`. Diese Zeilen stehen in der Datei `.Designer.cs` des Formulars. In Visual Basic erhält die Methode anstelle einer solchen Zeile `Handles Button1.Click`; auch das habe ich nicht ausprobiert. Eine Änderung berührt nur ihre eigenen Anweisungen in `InitializeComponent`, und sie stehen in der Reihenfolge, die Visual Studio schreibt. Ich habe das Ergebnis nicht mit Visual Studio verglichen.

Eine `Font` im Bereich „Eigenschaften“ klappt in die Liste der installierten Schriftarten, die Größe und die Schriftschnitte auf, die [immer sichtbar](#font-area) sind. Nennt ein Formular eine Schriftart, die auf Ihrem Computer nicht installiert ist, behält der Designer diesen Namen. Das habe ich nicht ausprobiert.

Sie können die Eigenschaften bearbeiten, die ein `ToolTip` oder ein `ErrorProvider` den anderen Steuerelementen gibt. Wählen Sie ein Steuerelement aus, und der Bereich „Eigenschaften“ zeigt sie mit dem Namen der Komponente, zum Beispiel **ToolTip on toolTip1**. Ein leerer Text entfernt den Tooltip. Ich habe es bei einer Schaltfläche in einem C#-Projekt in einem Entwicklungsbuild unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert. Die Entwickler von OpenDevelop sagen, dass es auch in Visual Basic-Projekten funktioniert.

**Bilder und Texte des Projekts.** Der Designer zeigt ein Bild, einen Text oder eine Einstellung, die das Formular aus den Ressourcen oder Einstellungen des Projekts bezieht, etwa `Properties.Resources.logo`. Sie müssen das Projekt vorher nicht erstellen. Um ein Bild zu wählen, wählen Sie ein Steuerelement wie eine `PictureBox` aus und klicken im Bereich „Eigenschaften“ neben `Image` auf **...**. Das Menü listet die Bilder der Ressourcen des Projekts auf. **Aus Datei** legt ein anderes Bild in die Ressourcen des Formulars, und **(keine)** entfernt das Bild. Hat das Projekt keine Bilder, öffnet die Schaltfläche sofort den Dateidialog. Ich habe ein Bild und einen Text in einem C#-Projekt in einer Testversion von 6.0.0 unter macOS über die Automatisierung der IDE ausprobiert. Einstellungen, **Aus Datei** und Visual Basic habe ich nicht ausprobiert.

![Ein Formular mit einer neuen ausgewählten Schaltfläche und deren Eigenschaften](../../manual/images/designer-properties.png)

**Verschieben, kopieren und einfügen.**

- Legen Sie ein Steuerelement in einem beliebigen Container ab, etwa in einer Zelle eines `TableLayoutPanel` oder einem Bereich eines `SplitContainer`, oder ziehen Sie es von einem Container in einen anderen. Der Designer markiert die Stelle unter der Maus.
- Ein eingefügtes Steuerelement behält seine Größe, und ein kopierter Container behält, was darin ist. Sie können auch in ein anderes Formular einfügen.
- **Einfügen** setzt die Kopie in den ausgewählten Container.

**Einstellungen, Formate und Masken.** Die Zeile **(ApplicationSettings)** im Bereich „Eigenschaften“ bindet eine Eigenschaft an eine Einstellung des Projekts. Die Zeilen `FormatString` einer Liste und `Mask` einer `MaskedTextBox` haben eine Schaltfläche, die einen Dialog mit den üblichen Auswahlmöglichkeiten öffnet.

**Code, den Sie von Hand geändert haben.** Der Designer kann Code in `InitializeComponent` ändern oder entfernen, den kein Designer schreibt, etwa `#if` oder eine Schleife. Seine Statusleiste nennt die erste solche Zeile. Halten Sie eigenen Code im Konstruktor, nach dem Aufruf von `InitializeComponent`, oder in einer anderen Methode.

Ich habe diese Punkte in einer Testversion von 6.0.0 unter macOS mit einem C#-Formular über die Automatisierung der IDE ausprobiert: eine Schaltfläche in einem `Panel` und ein Kontrollkästchen in einem `FlowLayoutPanel`, ein kopiertes Panel mit seiner Schaltfläche in einem anderen Container, die beiden Dialoge und die Warnung für ein `#if`. Das Ziehen mit der Maus, die anderen Container, das Einfügen in ein anderes Formular und **(ApplicationSettings)** habe ich nicht ausprobiert.

**Änderungen von außen.** Wenn ein anderes Programm das Formular ändert, zeigt der Entwurf ab 6.0.1 die Änderung sofort an. Solange der Code einen Syntaxfehler hat, bleibt das letzte Bild abgeblendet stehen, und die Statusleiste nennt die Datei und die Zeile. Der Entwurf kommt zurück, wenn der Code wieder stimmt.

### Formulare für .NET Framework {#net-framework-forms}

.NET verwendet eine größere Standardschriftart als .NET Framework. Ein Programm zeigt daher ein älteres Formular größer, als sein Code angibt, und der Designer zeigt es ebenfalls in dieser Größe. Sie sehen es im Code: `AutoScaleDimensions` ist `6, 13` statt `7, 15`.

- Das Öffnen des Formulars ändert die Datei nicht.
- Ihre erste Änderung schreibt die neuen Größen und Positionen des gesamten Formulars, und die Statusleiste sagt das. Rechnen Sie für jedes solche Formular mit einem großen Diff. Ein **Rückgängig** nimmt alles zurück.
- Diese Formulare behalten ihre Zahlen: lokalisierbare Formulare, von einem anderen Formular abgeleitete Formulare, Formulare mit eigener Schriftart und alle Formulare eines Projekts für .NET Framework oder mit `ApplicationDefaultFont`.

Das stammt aus dem Programmcode und seinen Tests. Ich habe es nicht in der IDE ausprobiert.

### Doppelklick auf ein Steuerelement {#double-click}

Ein Doppelklick auf ein Steuerelement im Entwurf erzeugt den Handler seines Standardereignisses oder findet ihn und öffnet den Code. In einem Formular funktioniert das auch bei einer Komponente unter dem Formular, etwa beim Ereignis `Tick` eines `Timer`.

In einem WPF-Fenster erhält eine Schaltfläche `Click`, ein Listenfeld `SelectionChanged`. Der Text eines `TextBlock`, eines `Label`, einer `TextBox` und eines Menüeintrags wird stattdessen direkt an Ort und Stelle bearbeitet. Den Text einer Schaltfläche ändern Sie im Bereich „Eigenschaften“.

Das stammt aus dem Quellcode der Designer. Ich habe es nicht mit der Maus ausprobiert.

### Was ausprobiert wurde {#what-was-tried}

In beiden Designern wurden das Ziehen und der Klick zum Auswählen mit echter Zeigereingabe durchgeführt. Die Änderung der Eigenschaft und das Ereignis wurden über die Automatisierungsaktionen der IDE ausgeführt, nicht mit der Maus im Bereich „Eigenschaften“.

## Wenn die Entwurfsansicht leer ist {#if-the-design-view-is-empty}

Erstellen Sie zuerst die Projektmappe. Der Designer lädt das vom Build erzeugte Programm, sodass ein noch nie erstelltes Projekt nichts anzuzeigen hat.
