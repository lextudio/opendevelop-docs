# Visuele designers

Een designer toont een venster of formulier zoals het eruitziet, naast de code. OpenDevelop heeft er een voor XAML-bestanden van WPF-programma’s en een voor Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste WPF-programma](walkthroughs/first-wpf-program.md), [Gegevens tonen in een WPF-venster](walkthroughs/wpf-data-and-styles.md), [Uw eerste Windows Forms-programma](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## De ontwerpweergave {#the-design-view}

Wanneer u een `.xaml`-bestand of het hoofdbestand van een formulier opent, toont de editor twee delen: het ontwerp erboven en de code eronder. De tabbladen onder het ontwerp wisselen tussen de twee weergaven. Een regel boven de tabbladen vermeldt welke designer de afbeelding heeft getekend, zoals "Rendered by OpenAvalon design host".

![De ontwerpweergave van een venster, met de XAML eronder](../../manual/images/designer.png)

De werkbalk boven het ontwerp bevat de zoom van de afbeelding. Kies **Eigenschappen** in het menu **Weergave** om de eigenschappen van het geselecteerde element te zien. **Weergave > Overzicht** toont de elementen als boom.

### Een deel meer ruimte geven {#split-bar}

De balk met de tabbladen ligt tussen het ontwerp en de code. Sleep eraan om een van de twee delen groter te maken. De knoppen ervan verwisselen de twee delen, verplaatsen het tweede naar een eigen venster, zetten ze naast of boven elkaar en klappen het tweede weg. Dit heb ik nog niet uitgeprobeerd.

### XAML typen naast het ontwerp {#live-design}

Het ontwerp van een WPF-venster volgt de XAML die u eronder typt, ongeveer een halve seconde na de laatste toets. Een wijziging in het ontwerp verschijnt meteen in de XAML. Een geopend ontwerp toont ook gewijzigde besturingselementen na een build.

Zolang de XAML een fout bevat, blijft het laatste volledige ontwerp staan en vermeldt de statusregel wat er mis is. U kunt niets in het ontwerp wijzigen totdat de XAML weer klopt. Het bestand behoudt wat u hebt getypt.

Dit heb ik nog niet uitgeprobeerd.

::: warning Bijwerken vanaf 6.0.0
In 6.0.0 kan tekst die u typt na een klik op het tabblad **Ontwerp** ontbreken in het opgeslagen bestand. Versie 6.0.1 herstelt dit. Zie [Updates](installation.md#updates).
:::

## WPF-programma’s {#wpf-programs}

Op Windows wordt een programma dat Microsoft WPF gebruikt door de eigen ontwerphost van Microsoft getekend. Op macOS en Linux bestaat die host niet, dus zegt de ontwerpweergave dat het project Microsoft WPF gebruikt, dat alleen op Windows draait. Een programma dat OpenAvalon gebruikt, wordt op elk systeem getekend. Zie [Een WPF- of Windows Forms-programma migreren](../ui-framework/migrating.md) en [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md).

## Windows Forms-programma’s {#windows-forms-programs}

Een formulier wordt door de ontwerphost van OpenAvalon getekend. De tabbladen zijn **Ontwerp** en **Bron**. Zie [Een WPF- of Windows Forms-programma migreren](../ui-framework/migrating.md#windows-forms) voor een formulier dat voor Windows Forms van Microsoft is gemaakt.

## Een venster of formulier bewerken {#edit-a-window-or-a-form}

OpenDevelop is zelf een OpenAvalon-programma, en OpenAvalon is de designer die op elk systeem werkt. Deze stappen zijn uitgeprobeerd met een OpenAvalon-venster; de verschillen voor Windows Forms volgen. De designers van Microsoft WPF en Microsoft Windows Forms, die alleen op Windows bestaan, zijn niet uitgeprobeerd.

1. Toon het venster **Werkset**. Het bevat de besturingselementen die u kunt toevoegen, in de groepen van Visual Studio: **Algemene WPF-besturingselementen** en **Alle WPF-besturingselementen** voor een WPF-venster. De besturingselementen van uw eigen project en van de verwijzingen ervan komen eerst. Blader door de lijst of typ in het vak bovenaan om haar te beperken.
2. Sleep een besturingselement uit het venster op het ontwerp. De designer voegt een element aan de XAML toe en selecteert het. Er zijn [andere manieren](#place-a-control).
3. Klik op een element in het ontwerp om het te selecteren, of kies het in **Weergave > Overzicht**. Het venster **Eigenschappen** toont de eigenschappen. Wijzig er een, zoals `Content` van een knop, en de XAML verandert mee. Een klik op de titelbalk van het getekende venster selecteert het venster zelf, en een klik naast het ontwerp selecteert niets.
4. Druk op de bliksemknop in het venster Eigenschappen om de gebeurtenissen van het element te tonen. Dubbelklik op de naam `Click`, en de designer voegt `Click="Button_Click"` aan de XAML en een lege methode `Button_Click` aan `MainWindow.xaml.cs` toe en opent de methode. Als u [zelf de naam](#event-names) wilt kiezen, typt u die naast de gebeurtenis en drukt u op Enter.
5. Sla het bestand op. De wijzigingen staan in de bronbestanden, dus u kunt ze lezen in het tabblad **XAML**.

Vanaf OpenDevelop 6.0.2 toont een niet-verankerde zijde van het geselecteerde element in grijs de afstand tot de rand van de container of de Grid-cel.

![Het venster Werkset naast een OpenAvalon-venster](../../manual/images/designer-tools.png)

Een nieuw besturingselement heeft een grootte die bij het type past: een knop is 75 breed en 23 hoog, ingesteld in de XAML. Een label of selectievakje heeft daar geen grootte en is zo groot als de tekst. Ik heb dit in een testversie van 6.0.0 op macOS uitgeprobeerd, ook met een tekstvak en een keuzelijst, via de automatisering van de IDE.

<a id="place-a-control"></a>**Andere manieren om een besturingselement toe te voegen.** Selecteer het besturingselement in het venster Werkset en klik in het ontwerp om het met de gebruikelijke grootte te plaatsen, of teken de rechthoek ervan met de muis. Met Esc geeft u de keuze op. Dubbelklikken of Enter in het venster Werkset voegt het toe aan de geselecteerde container. Dit alles werkt ook voor een formulier. Ik heb het nog niet uitgeprobeerd.

**Gemakkelijker waarden invoeren in het venster Eigenschappen.** Dit geldt voor WPF-vensters. Ik heb het uitgeprobeerd op een testversie van 6.0.0 op macOS met Apple silicon, via de automatisering van de IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` en eigenschappen die ook leeg kunnen zijn, zoals `IsChecked` van een selectievakje, hebben een vervolgkeuzelijst met de bekende waarden. U kunt nog steeds een waarde typen, zoals `450` voor een dikte. `TextDecorations` kon eerder niet worden bewerkt.
- `FontFamily` toont de geïnstalleerde lettertypen, elk in zijn eigen letters geschreven. De vermeldingen van `TextDecorations` tonen hun lijnen.
- `RowDefinitions` en `ColumnDefinitions` van een `Grid` tonen de groottes als tekst, zoals `40, *, Auto`, en u kunt daar typen. De knop ernaast opent één regel voor elke rij of kolom, met het nummer, de eenheid en de huidige grootte, en knoppen om in te voegen en te verwijderen. Wanneer u een rij of kolom invoegt of verwijdert, blijven de besturingselementen in de andere waar ze waren. Eén keer **Ongedaan maken** neemt één wijziging terug. Wanneer een grootte aan gegevens is gebonden, of alle groottes in één kenmerk zoals `RowDefinitions="40,*"` zijn geschreven, kunt u ze alleen in de XAML wijzigen. Deze twee gevallen heb ik niet uitgeprobeerd. Deze editor is alleen op macOS gecontroleerd.

**Het menu Bewerken.** **Knippen**, **Kopiëren**, **Plakken**, **Verwijderen**, **Ongedaan maken** en **Opnieuw** werken ook in het ontwerp, vanuit het menu en met hun toetsen. Vanaf 6.0.1 werken ze ook direct na een klik op het tabblad **Ontwerp** en vanuit het venster **Overzicht**. Shift+klik of Ctrl+klik voegt een element toe aan de selectie of haalt het eruit.

### Zelf een gebeurtenis-handler een naam geven {#event-names}

Een naam die u naast een gebeurtenis in het venster Eigenschappen typt, krijgt ook haar methode.

- Druk op Enter, en de designer voegt de methode toe. U blijft in het venster. Als de klasse al een methode met deze naam heeft, gebruikt de designer die.
- Een naam die een methode niet kan hebben, zoals `class`, wordt geweigerd, en het venster toont weer de oude naam.
- Wis de naam om de handler van het element te verwijderen. De methode blijft in uw code.
- De pijl naast de naam toont de methoden die bij de gebeurtenis passen. Kies er een om deze te gebruiken. Dit werkt in C# en Visual Basic, niet in F#. F4 opent de lijst vanaf het toetsenbord.

In een WPF-venster neemt één keer **Ongedaan maken** de naam en de nieuwe methode samen terug. Ik heb dit uitgeprobeerd in C#-, Visual Basic- en [F#](vb-fsharp-desktop.md#events-in-an-f-window)-vensters en in een C#-formulier. In C# heb ik ook de naam van een al bestaande methode uitgeprobeerd, en de lijst in een venster en in een formulier.

### Verplaatsen en vergroten op een raster {#raster}

Een element van een WPF-venster dat u verplaatst of vergroot, klikt vast op een raster van 8, en het raster wordt in het ontwerp getoond totdat u loslaat. Als u in een oudere versie iets anders hebt gekozen, blijft uw keuze behouden.

De werkbalk boven het ontwerp heeft een knop die het vastklikken uitschakelt, een lijst met andere breedtes en een knop die het raster verbergt terwijl u sleept. Een andere knop zet de hulplijnen naar andere elementen aan en uit.

Een formulier klikt eerst vast op lijnen bij de andere besturingselementen en toont dan geen raster. Kies **Uitlijnen op raster** voor **Uitlijningsmodus** in de rasteropties onder **Extra > Opties > Windows Forms Designer** om een raster te gebruiken. Deze instelling heb ik niet uitgeprobeerd.

Ik heb het verplaatsen en vergroten van een knop in een WPF-venster uitgeprobeerd, en het vergroten van een knop in een formulier met de eerste instellingen.

### Het lettertype op één plaats instellen {#font-area}

Het venster Eigenschappen heeft de familie, de grootte en de stijlen van het lettertype van het geselecteerde element bij elkaar op één plaats. Voor een WPF-element staat dat in de categorie **Tekst**, en voor een Windows Forms-besturingselement in **Vormgeving**.

- Kies een familie uit de lijst of typ de naam.
- Kies of typ een grootte. Een getal alleen is in WPF in pixels. Voor een Windows Forms-besturingselement behoudt het de eenheid die het lettertype heeft, eerst punten. U kunt de eenheid ook typen, zoals `18pt` of `20px`. WPF-vensters bewaren pixels, dus `18pt` wordt `24`.
- Knoppen zetten vet, cursief en onderstrepen aan en uit. Een Windows Forms-besturingselement heeft er ook een voor doorhalen.

Een tekst die geen grootte is, wijzigt niets. Eén keer **Ongedaan maken** neemt één wijziging terug. U kunt de afzonderlijke eigenschappen, zoals `FontWeight`, nog steeds tonen voor waarden die de knoppen niet hebben. U ziet alleen de afzonderlijke eigenschappen terwijl u in het venster zoekt of het op naam sorteert.

Ik heb dit uitgeprobeerd met een tekstblok, een knop en een label, in WPF- en Windows Forms-projecten met OpenAvalon, met een testversie van 6.0.0 op macOS met Apple silicon, via de automatisering van de IDE. De ontwikkelaars van OpenDevelop hebben het op Windows uitgeprobeerd. De lijst met families en meerdere samen geselecteerde elementen heb ik niet uitgeprobeerd.

### Grootte, positie en marges op één plaats instellen {#layout-area}

De eerste regels van de categorie **Indeling** stellen de indeling van het geselecteerde element in, voor WPF-elementen en voor Windows Forms-besturingselementen.

| Regel | WPF | Windows Forms |
|---|---|---|
| Grootte | Elk een vak voor de breedte en de hoogte. Een leeg vak betekent `Auto` | Eén vak met de breedte en de hoogte |
| Positie | | `Location`, één vak met X en Y |
| Uitlijning | Elk vier knoppen voor `HorizontalAlignment` en `VerticalAlignment`. Klik op de actieve om terug te gaan naar de standaard | |
| `Margin`, `Padding` | Eén vak met de hele waarde: links, boven, rechts, onder | Hetzelfde |

- Druk op Enter of verlaat de regel om een waarde in te stellen. Esc brengt de oude terug. De getallen van een regel worden samen ingesteld.
- Typ ze in het vak, zoals `8,4` voor links en rechts en daarna boven en onder, om alle vier de zijden in één keer in te stellen.
- De knop naast een waarde met meerdere getallen klapt een vak voor elke zijde uit. Dit heb ik niet uitgeprobeerd.
- Windows Forms accepteert hier alleen gehele getallen. Wat geen getal is, wijzigt niets.
- Het teken aan het einde van een regel toont dat het element zelf de waarde instelt. Klik erop om terug te gaan naar de standaard.
- De knop **...** in de eerste regel toont ook de afzonderlijke eigenschappen.

De vakken voor een breedte, hoogte of lettergrootte in een WPF-venster hebben pijlen en accepteren een woord of eenheid, zoals `Auto` of `2in`. Een verkeerde waarde krijgt tijdens het typen een rode rand met de reden. Dit heb ik nog niet uitgeprobeerd.

`BorderThickness` en `CornerRadius` in een WPF-venster hebben hetzelfde vak in hun eigen rijen. De hoeken gaan met de klok mee vanaf linksboven. Een waarde die niet uit vier getallen bestaat, zoals een binding, wordt als tekst getoond.

### Kleuren en penselen kiezen {#brush-area}

Klik in het venster Eigenschappen op de kleur van een eigenschap zoals `Background` of `BackColor`. Onder de rij wordt een editor geopend, en elke wijziging is meteen in het ontwerp te zien. Klik opnieuw op de kleur, of op het kruisje, om de editor te sluiten.

Voor een WPF-element heeft de editor deze tabbladen:

- **Geen penseel** verwijdert het penseel.
- **Effen kleur** heeft een veld om uit te kiezen en vakken voor de getallen van de kleur.
- **Kleurovergang** heeft een balk met de kleuren van de kleurovergang en onder de balk een kleine aanwijzer voor elke kleur. Klik op de balk om een kleur toe te voegen. Sleep de aanwijzer ervan om deze te verplaatsen, of sleep de aanwijzer omlaag en laat los om de kleur te verwijderen. Kies **Lineair** of **Radiaal** boven de balk. De knoppen ernaast keren de kleurovergang om of gaan naar de vorige of volgende kleur.
- **Afbeelding** vult de eigenschap met een plaatje.
- **Resources** heeft de penselen van de resources van het venster en de systeemkleuren.

Een Windows Forms-besturingselement heeft alleen **Effen kleur** en **Resources**. Het tweede toont de kleuren met een naam, zoals `Highlight`.

In een vak neemt Esc terug wat u hebt getypt, en na Enter blijft u in het vak.

Terwijl u in het venster zoekt, wordt de editor nog steeds onder de rij geopend. Terwijl u het venster op naam sorteert, wordt hij in een eigen venster geopend. In beide gevallen zijn de regels voor indeling weer afzonderlijke eigenschappen.

Eén keer **Ongedaan maken** neemt één wijziging van een van beide editors terug. Ik heb de regels voor indeling, een eerder ontwerp van de vakken voor de vier zijden, de effen kleur en de kleurovergang uitgeprobeerd met een knop en een rand in WPF, en de regels voor indeling en een kleur met een knop in Windows Forms. Dit was in projecten met OpenAvalon, met een testversie van 6.0.0 op macOS met Apple silicon, via de automatisering van de IDE. De afbeelding, het slepen in de kleurovergangsbalk en meerdere samen geselecteerde elementen heb ik niet uitgeprobeerd.

### Voorbeeldwaarden tonen in een WPF-venster {#design-data}

Tekst uit een gegevensbinding is in het ontwerp leeg, omdat het programma niet draait. De designer toont de waarden die u schrijft met het voorvoegsel `d:`. Het programma negeert ze.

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

- `d:DataContext` met `d:DesignInstance` geeft de bindingen een object. Met `IsDesignTimeCreatable=True` maakt de designer een `Person` en toont de waarden ervan. Zonder dit blijven de gebonden teksten leeg.
- `d:` vóór een andere eigenschap, zoals `d:Text`, stelt de waarde alleen in het ontwerp in.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` vult een lijst met verzonnen items. Ze passen bij de bindingen van de itemsjabloon of van de kolommen.
- Een element zoals `<d:Button>` staat alleen in het ontwerp.

Een `ListBox`, `ListView` of `DataGrid` die u uit het venster Werkset sleept, krijgt meteen voorbeeldgegevens. Schakel **Voorbeeldgegevens weergeven in nieuwe lijsten** in **Extra > Opties > Teksteditor > WPF-editor** uit om dat uit te zetten.

### Veelgebruikte eigenschappen bij het element wijzigen {#suggested-actions}

Een geselecteerd element in een WPF-venster heeft een gloeilamp ernaast. Klik erop, of druk op Ctrl+. (de punttoets).

- **Algemene eigenschappen** bevat de eigenschappen die u het vaakst wijzigt, zoals `Text`, `FontSize` en `Margin`. Voor een lijst zet `ShowSampleData` de voorbeeldgegevens aan en uit.
- **Binding** bindt een eigenschap aan gegevens. Kies de eigenschap, typ het pad, zoals `Name`, en kies **Binden**. **Verwijderen** verwijdert de binding.

Ik heb de voorbeeldwaarden en de gloeilamp uitgeprobeerd in een OpenAvalon-venster, in een ontwikkelbuild op macOS met Apple silicon, via de automatisering van de IDE, niet met de muis of het toetsenbord.

### Een waarde naar een resource verplaatsen {#convert-to-resource}

U kunt van een waarde van een element een resource van de pagina maken en die daarna ook voor andere elementen gebruiken.

1. Selecteer het element, bijvoorbeeld een knop met een rode `Background`.
2. Klik in het venster Eigenschappen met de rechtermuisknop op de naam van de eigenschap en kies **Converteren naar nieuwe resource...**.
3. Typ een naam, zoals `Accent`.

De designer verplaatst de waarde naar de resources van het venster en verwijst ernaar:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

De opdracht is er alleen wanneer het element zelf de eigenschap instelt, en niet voor een binding of een waarde die al een resource is. De naam moet nieuw zijn. De resource komt in het bestand dat u bewerkt, niet in `App.xaml`.

### De sjabloon van een besturingselement wijzigen {#copy-template}

Een sjabloon bepaalt hoe een besturingselement wordt getekend. U kunt beginnen met de sjabloon die het besturingselement nu heeft: klik met de rechtermuisknop op het besturingselement in het ontwerp en kies **Sjabloon bewerken > Een kopie bewerken**. De designer schrijft de sjabloon naar de resources van het venster, met de penselen en stijlen die ze gebruikt, en stelt de `Template` van het besturingselement in. Wijzig haar daarna in de XAML.

Dit voegt veel regels toe: een knop krijgt negen penselen en één sjabloon. De namen hebben een nummer, zoals `ButtonTemplate1`. De designer weigert sjablonen die uit `App.xaml`, uit een ander resourcebestand of uit een besturingselementenbibliotheek komen.

Eén keer **Ongedaan maken** neemt elk van beide opdrachten terug. Ik heb beide uitgeprobeerd in een OpenAvalon-venster, met een testversie van 6.0.0 op macOS met Apple silicon, via de automatisering van de IDE. De sjablonen waren die van een knop, een selectievakje, een bewerkbare keuzelijst met invoervak en een schuifregelaar, en het programma werd nog steeds gebouwd. Microsoft WPF heb ik niet uitgeprobeerd, en ook niet de gevallen die de designer voor een sjabloon weigert.

### Windows Forms {#windows-forms}

De stappen zijn met een formulier dezelfde. Voor een formulier heeft het venster Werkset de groepen die Visual Studio voor Windows Forms heeft, zoals **Algemene besturingselementen** en **Containers**. Wanneer u een besturingselement van een ander project van de oplossing neerzet, voegt de designer de projectverwijzing toe. Dat heb ik niet uitgeprobeerd. Een neergezette knop wordt een veld `button1` en code die hem maakt. Een gewijzigde `Text` wordt een regel `button1.Text = "Clear";`, en een gebeurtenis wordt een regel zoals `button1.Click += ClearClicked;`. Deze regels staan in het `.Designer.cs`-bestand van het formulier. In Visual Basic krijgt de methode `Handles Button1.Click` in plaats van zo’n regel; dat heb ik ook niet uitgeprobeerd. Een wijziging raakt alleen de eigen instructies in `InitializeComponent`, en ze staan in de volgorde die Visual Studio schrijft. Ik heb het resultaat niet met Visual Studio vergeleken.

Een `Font` in het venster Eigenschappen wordt uitgeklapt tot de lijst met geïnstalleerde lettertypen, de grootte en de stijlen, die [altijd zichtbaar zijn](#font-area). Wanneer een formulier een lettertype noemt dat niet op uw computer is geïnstalleerd, behoudt de designer die naam. Dit heb ik niet uitgeprobeerd.

U kunt de eigenschappen bewerken die een `ToolTip` of een `ErrorProvider` aan de andere besturingselementen geeft. Selecteer een besturingselement, en het venster Eigenschappen toont ze met de naam van het onderdeel, bijvoorbeeld **ToolTip on toolTip1**. Een lege tekst verwijdert de knopinfo. Ik heb dit uitgeprobeerd voor een knop in een C#-project, in een ontwikkelbuild op macOS met Apple silicon, via de automatisering van de IDE. De ontwikkelaars van OpenDevelop zeggen dat het ook in Visual Basic-projecten werkt.

**Afbeeldingen en teksten van het project.** De designer toont een afbeelding, tekst of instelling die het formulier uit de resources of instellingen van het project haalt, zoals `Properties.Resources.logo`. U hoeft het project niet eerst te bouwen. Selecteer een besturingselement zoals een `PictureBox` en klik in het venster Eigenschappen op **...** naast `Image` om een afbeelding te kiezen. Het menu toont de afbeeldingen uit de resources van het project. **Uit bestand...** zet een andere afbeelding in de resources van het formulier, en **(geen)** verwijdert de afbeelding. Als het project geen afbeeldingen heeft, opent de knop meteen het bestandsdialoogvenster. Ik heb een afbeelding en een tekst in een C#-project uitgeprobeerd, in een testversie van 6.0.0 op macOS, via de automatisering van de IDE. Instellingen, **Uit bestand...** en Visual Basic heb ik niet uitgeprobeerd.

![Een formulier met een nieuwe knop geselecteerd en de eigenschappen ervan](../../manual/images/designer-properties.png)

**Verplaatsen, kopiëren en plakken.**

- Zet een besturingselement in een willekeurige container neer, zoals een cel van een `TableLayoutPanel` of een paneel van een `SplitContainer`, of sleep het van de ene container naar de andere. De designer markeert de plek onder de muis.
- Een geplakt besturingselement behoudt zijn grootte, en een gekopieerde container behoudt wat erin zit. U kunt ook in een ander formulier plakken.
- **Plakken** zet de kopie in de container die u hebt geselecteerd.

**Instellingen, indelingen en maskers.** De rij **(ApplicationSettings)** in het venster Eigenschappen bindt een eigenschap aan een instelling van het project. De rijen `FormatString` van een lijst en `Mask` van een `MaskedTextBox` hebben een knop die een dialoogvenster met de gebruikelijke keuzes opent.

**Code die u met de hand hebt gewijzigd.** De designer kan code in `InitializeComponent` wijzigen of verwijderen die geen enkele designer schrijft, zoals `#if` of een lus. De statusbalk noemt de eerste zo’n regel. Zet eigen code in de constructor, na de aanroep van `InitializeComponent`, of in een andere methode.

Ik heb dit uitgeprobeerd in een testversie van 6.0.0 op macOS met een C#-formulier, via de automatisering van de IDE: een knop in een `Panel` en een selectievakje in een `FlowLayoutPanel`, een gekopieerd paneel met zijn knop in een andere container, de twee dialoogvensters en de waarschuwing voor een `#if`. Slepen met de muis, de andere containers, plakken in een ander formulier en **(ApplicationSettings)** heb ik niet uitgeprobeerd.

**Wijzigingen van buitenaf.** Vanaf 6.0.1 toont het ontwerp een wijziging direct wanneer een ander programma het formulier wijzigt. Zolang de code een syntaxisfout bevat, blijft de laatste weergave gedimd staan en noemt de statusbalk het bestand en de regel. Het ontwerp komt terug wanneer de code in orde is.

### Formulieren die voor .NET Framework zijn gemaakt {#net-framework-forms}

.NET gebruikt een groter standaardlettertype dan .NET Framework. Een programma toont een ouder formulier daarom groter dan de code zegt, en de designer toont het ook in die grootte. U ziet het in de code: `AutoScaleDimensions` is `6, 13` in plaats van `7, 15`.

- Het openen van het formulier wijzigt het bestand niet.
- Uw eerste wijziging schrijft de nieuwe groottes en posities van het hele formulier, en de statusbalk zegt dat. Reken op één groot verschil voor elk zo’n formulier. Eén keer **Ongedaan maken** neemt alles terug.
- Deze formulieren behouden hun getallen: lokaliseerbare formulieren, formulieren die van een ander formulier zijn afgeleid, formulieren met een eigen lettertype en alle formulieren van een project voor .NET Framework of met `ApplicationDefaultFont`.

Dit komt uit de programmacode en de tests ervan. Ik heb het niet in de IDE uitgeprobeerd.

### Dubbelklikken op een besturingselement {#double-click}

Dubbelklikken op een besturingselement in het ontwerp maakt de handler van de standaardgebeurtenis, of zoekt deze, en opent de code. In een formulier werkt dit ook voor een onderdeel onder het formulier, zoals de gebeurtenis `Tick` van een `Timer`.

In een WPF-venster krijgt een knop `Click` en een keuzelijst `SelectionChanged`. De tekst van een `TextBlock`, een `Label`, een `TextBox` en een menu-item wordt in plaats daarvan ter plekke bewerkt. Wijzig de tekst van een knop in het venster Eigenschappen.

Dit komt uit de broncode van de designers. Ik heb het niet met de muis uitgeprobeerd.

### Wat is uitgeprobeerd {#what-was-tried}

In beide designers zijn het slepen en de selecterende klik met echte aanwijzerinvoer uitgevoerd. De eigenschapswijziging en de gebeurtenis zijn via de automatiseringsacties van de IDE uitgevoerd, niet met de muis in het venster Eigenschappen.

## Als de ontwerpweergave leeg is {#if-the-design-view-is-empty}

Bouw eerst de oplossing. De designer laadt het programma dat de build heeft gemaakt, dus een project dat nooit is gebouwd, heeft niets te tonen.
