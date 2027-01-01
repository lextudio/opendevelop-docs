# Visuella designers

En designer visar ett fönster eller ett formulär så som det ser ut, bredvid dess kod. OpenDevelop har en för XAML-filer i WPF-program och en för Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Ditt första WPF-program](walkthroughs/first-wpf-program.md), [Visa data i ett WPF-fönster](walkthroughs/wpf-data-and-styles.md), [Ditt första Windows Forms-program](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Designvyn {#the-design-view}

När du öppnar en `.xaml`-fil, eller huvudfilen för ett formulär, visar redigeraren två delar: designen överst och koden nedanför. Flikarna under designen växlar mellan de två vyerna. En rad ovanför flikarna anger vilken designer som ritade bilden, till exempel ”Renderad av designervärden OpenAvalon”.

![Designvyn för ett fönster, med dess XAML nedanför](../../manual/images/designer.png)

Verktygsfältet ovanför designen har bildens zoom. Välj **Egenskaper** på menyn **Visa** för att se egenskaperna för det markerade elementet. **Visa > Disposition** visar elementen som ett träd.

### Ge en del mer utrymme {#split-bar}

Listen med flikarna ligger mellan designen och koden. Dra i den för att göra en av de två delarna större. Dess knappar byter plats på de två delarna, flyttar den andra till ett eget fönster, lägger dem bredvid eller ovanför varandra och fäller ihop den andra. Detta har jag inte provat än.

### Skriv XAML bredvid designen {#live-design}

Designen av ett WPF-fönster följer den XAML som du skriver nedanför, ungefär en halv sekund efter den sista tangenten. En ändring i designen syns direkt i XAML-koden. En öppen design visar även ändrade kontroller efter ett bygge.

Så länge XAML-koden har ett fel står den senaste fullständiga designen kvar, och statusraden säger vad som är fel. Du kan inte ändra något i designen förrän XAML-koden är rätt igen. Filen behåller det du skrev.

Detta har jag inte provat än.

::: warning Uppdatera från 6.0.0
I 6.0.0 kan text som du skriver efter ett klick på fliken **Design** saknas i den sparade filen. Version 6.0.1 rättar detta. Se [Uppdateringar](installation.md#updates).
:::

## WPF-program {#wpf-programs}

I Windows ritas ett program som använder Microsoft WPF av Microsofts egen designervärd. På macOS och Linux finns inte den värden, så designvyn säger att projektet använder Microsoft WPF, som endast körs i Windows. Ett program som använder OpenAvalon ritas på alla system. Se [Migrera ett WPF- eller Windows Forms-program](../ui-framework/migrating.md) och [Ditt första OpenAvalon-program](../ui-framework/first-program.md).

## Windows Forms-program {#windows-forms-programs}

Ett formulär ritas av OpenAvalons designervärd. Flikarna är **Design** och **Källkod**. Se [Migrera ett WPF- eller Windows Forms-program](../ui-framework/migrating.md#windows-forms) för ett formulär som gjordes för Microsofts Windows Forms.

## Redigera ett fönster eller ett formulär {#edit-a-window-or-a-form}

OpenDevelop är självt ett OpenAvalon-program, och OpenAvalon är den designer som fungerar på alla system. Dessa steg har provats med ett OpenAvalon-fönster; skillnaderna för Windows Forms följer. Designerna för Microsoft WPF och Microsoft Windows Forms, som bara finns i Windows, har inte provats.

1. Visa panelen **Verktygslåda**. Den listar de kontroller som du kan lägga till, i samma grupper som i Visual Studio: **Vanliga WPF-kontroller** och **Alla WPF-kontroller** för ett WPF-fönster. Kontrollerna från ditt eget projekt och dess referenser kommer först. Rulla i listan, eller skriv i rutan överst för att begränsa den.
2. Dra en kontroll från panelen till designen. Designern lägger till ett element i XAML-koden och markerar det. Det finns [andra sätt](#place-a-control).
3. Klicka på ett element i designen för att markera det, eller välj det under **Visa > Disposition**. Panelen **Egenskaper** visar dess egenskaper. Ändra en, till exempel `Content` för en knapp, så ändras XAML-koden med den. Ett klick på namnlisten i det ritade fönstret markerar själva fönstret, och ett klick bredvid designen markerar ingenting.
4. Tryck på blixtknappen i panelen Egenskaper för att lista elementets händelser. Dubbelklicka på namnet `Click`, så lägger designern till `Click="Button_Click"` i XAML-koden och en tom metod `Button_Click` i `MainWindow.xaml.cs`, och öppnar metoden. Vill du [välja namnet själv](#event-names) skriver du det bredvid händelsen och trycker på Retur.
5. Spara filen. Ändringarna finns i källfilerna, så du kan läsa dem på fliken **XAML**.

Från och med OpenDevelop 6.0.2 visar en oförankrad sida av det markerade elementet i grått avståndet till kanten på behållaren eller Grid-cellen.

![Panelen Verktygslåda bredvid ett OpenAvalon-fönster](../../manual/images/designer-tools.png)

En ny kontroll har en storlek som passar dess typ: en knapp är 75 bred och 23 hög, angivet i XAML-koden. En etikett eller en kryssruta har ingen storlek där och är så stor som sin text. Jag provade detta i en testversion av 6.0.0 på macOS, även med en textruta och en listruta, genom utvecklingsmiljöns automatisering.

<a id="place-a-control"></a>**Andra sätt att lägga till en kontroll.** Markera kontrollen i panelen Verktygslåda och klicka sedan i designen för att placera den med dess vanliga storlek, eller rita dess rektangel med musen. Esc avbryter valet. Ett dubbelklick eller Retur i panelen Verktygslåda lägger till den i den markerade behållaren. Allt detta fungerar även för ett formulär. Jag har inte provat det än.

**Enklare värden i panelen Egenskaper.** Detta gäller WPF-fönster. Jag provade det i en testversion av 6.0.0 på macOS med Apple silicon, genom utvecklingsmiljöns automatisering.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` och egenskaper som även kan vara tomma, till exempel `IsChecked` för en kryssruta, har en listruta med de kända värdena. Du kan fortfarande skriva ett värde, till exempel `450` för en vikt. `TextDecorations` gick inte att redigera tidigare.
- `FontFamily` listar de installerade teckensnitten, vart och ett skrivet med sina egna bokstäver. Posterna för `TextDecorations` visar sina linjer.
- `RowDefinitions` och `ColumnDefinitions` för en `Grid` visar storlekarna som text, till exempel `40, *, Auto`, och du kan skriva där. Knappen bredvid öppnar en rad för varje rad eller kolumn, med dess nummer, enhet och nuvarande storlek, och knappar för att infoga och ta bort. När du infogar eller tar bort en rad eller kolumn står kontrollerna i de andra kvar där de var. Ett **Ångra** tar tillbaka en ändring. När en storlek är bunden till data, eller alla storlekar skrivs i ett enda attribut som `RowDefinitions="40,*"`, kan du bara ändra dem i XAML-koden. Jag har inte provat de två fallen. Den här redigeraren har kontrollerats endast på macOS.

**Menyn Redigera.** **Klipp ut**, **Kopiera**, **Klistra in**, **Ta bort**, **Ångra** och **Gör om** fungerar även i designen, från menyn och med sina tangenter. Från 6.0.1 fungerar de också direkt efter ett klick på fliken **Design** och från panelen **Disposition**. Skift+klick eller Ctrl+klick lägger till ett element i markeringen eller tar bort det ur den.

### Namnge en händelsehanterare själv {#event-names}

Ett namn som du skriver bredvid en händelse i panelen Egenskaper får också sin metod.

- Tryck på Retur, så lägger designern till metoden. Du stannar kvar i panelen. Om klassen redan har en metod med det namnet använder designern den.
- Ett namn som en metod inte kan ha, till exempel `class`, avvisas, och panelen visar det gamla namnet igen.
- Rensa namnet för att ta bort hanteraren från elementet. Metoden stannar kvar i din kod.
- Pilen bredvid namnet listar de metoder som passar händelsen. Välj en för att använda den. Det fungerar i C# och Visual Basic, inte i F#. F4 öppnar listan från tangentbordet.

I ett WPF-fönster tar ett **Ångra** tillbaka både namnet och den nya metoden. Jag provade detta i fönster för C#, Visual Basic och [F#](vb-fsharp-desktop.md#events-in-an-f-window) och i ett formulär för C#. I C# provade jag även namnet på en metod som redan fanns, och listan i ett fönster och i ett formulär.

### Flytta och ändra storlek på ett rutnät {#raster}

Ett element i ett WPF-fönster som du flyttar eller ändrar storlek på fäster mot ett rutnät på 8, och rutnätet syns i designen tills du släpper. Om du har valt något annat i en äldre version finns ditt val kvar.

Verktygsfältet ovanför designen har en knapp som stänger av fästningen, en lista med andra bredder och en knapp som döljer rutnätet medan du drar. En annan knapp slår på och av hjälplinjerna mot andra element.

Ett formulär fäster från början mot linjer vid de andra kontrollerna och visar då inget rutnät. Vill du använda ett rutnät väljer du **Fäst mot rutnät** för **Justeringsläge** i rutnätsalternativen under **Verktyg > Inställningar > Windows Forms-designer**. Jag har inte provat den inställningen.

Jag provade att flytta och ändra storlek på en knapp i ett WPF-fönster, och att ändra storlek på en i ett formulär med de första inställningarna.

### Ange teckensnittet på ett ställe {#font-area}

Panelen Egenskaper har familjen, storleken och stilarna för det markerade elementets teckensnitt samlade på ett ställe. För ett WPF-element finns det i kategorin **Text**, och för en Windows Forms-kontroll i **Utseende**.

- Välj en familj i listan, eller skriv dess namn.
- Välj eller skriv en storlek. Ett tal ensamt är i pixlar i WPF. För en Windows Forms-kontroll behåller det den enhet som teckensnittet har, från början punkter. Du kan även skriva enheten, till exempel `18pt` eller `20px`. WPF-fönster lagrar pixlar, så `18pt` blir `24`.
- Knappar slår på och av fetstil, kursiv och understrykning. En Windows Forms-kontroll har även en för genomstrykning.

En text som inte är en storlek ändrar ingenting. Ett **Ångra** tar tillbaka en ändring. Du kan fortfarande visa de enskilda egenskaperna, till exempel `FontWeight`, för värden som knapparna inte har. Du ser bara de enskilda egenskaperna medan du söker i panelen eller sorterar den efter namn.

Jag provade detta med ett textblock, en knapp och en etikett, i WPF- och Windows Forms-projekt med OpenAvalon, med en testversion av 6.0.0 på macOS med Apple silicon, genom utvecklingsmiljöns automatisering. OpenDevelops utvecklare har provat det på Windows. Jag har inte provat listan med familjer eller flera element markerade samtidigt.

### Ange storlek, position och marginaler på ett ställe {#layout-area}

De första raderna i kategorin **Layout** anger det markerade elementets layout, för WPF-element och för Windows Forms-kontroller.

| Rad | WPF | Windows Forms |
|---|---|---|
| Size | En ruta vardera för bredden och höjden. En tom ruta betyder `Auto` | En ruta med bredden och höjden |
| Position | | `Location`, en ruta med X och Y |
| Justering | Fyra knappar vardera för `HorizontalAlignment` och `VerticalAlignment`. Klicka på den aktiva för att gå tillbaka till standardvärdet | |
| `Margin`, `Padding` | En ruta med hela värdet: vänster, topp, höger, botten | Detsamma |

- Tryck på Retur eller lämna raden för att ange ett värde. Esc tar tillbaka det gamla. Talen på en rad anges tillsammans.
- För att ange alla fyra sidorna samtidigt skriver du dem i rutan, till exempel `8,4` för vänster och höger, sedan topp och botten.
- Knappen bredvid ett värde med flera tal fäller ut en ruta för varje sida. Detta har jag inte provat.
- Windows Forms tar bara heltal här. Det som inte är ett tal ändrar ingenting.
- Markeringen i slutet av en rad visar att elementet självt anger värdet. Klicka på den för att gå tillbaka till standardvärdet.
- Knappen **...** på den första raden visar även de enskilda egenskaperna.

Rutorna för en bredd, en höjd eller en teckenstorlek i ett WPF-fönster har pilar och tar ett ord eller en enhet, till exempel `Auto` eller `2in`. Ett felaktigt värde får en röd ram med orsaken medan du skriver. Detta har jag inte provat än.

`BorderThickness` och `CornerRadius` i ett WPF-fönster har samma ruta på sina egna rader. Hörnen går medurs från övre vänstra hörnet. Ett värde som inte är fyra tal, till exempel en bindning, visas som text.

### Välj färger och penslar {#brush-area}

Klicka på färgen för en egenskap som `Background` eller `BackColor` i panelen Egenskaper. En redigerare öppnas under raden, och varje ändring syns direkt i designen. Klicka på färgen igen, eller på krysset, för att stänga den.

För ett WPF-element har redigeraren dessa flikar:

- **Ingen pensel** tar bort penseln.
- **Enfärgad** har ett fält att välja i och rutor för färgens tal.
- **Toning** har en stapel med toningens färger och en liten pekare under stapeln för varje färg. Klicka på stapeln för att lägga till en färg. Dra dess pekare för att flytta den, eller dra pekaren nedåt och släpp för att ta bort färgen. Välj **Linjär** eller **Radiell** ovanför stapeln. Knapparna bredvid vänder på toningen eller går till färgen före eller efter.
- **Bild** fyller egenskapen med en bild.
- **Resurser** har penslarna i fönstrets resurser och systemfärgerna.

En Windows Forms-kontroll har bara **Enfärgad** och **Resurser**. Den andra listar färgerna med ett namn, till exempel `Highlight`.

I en ruta tar Esc tillbaka det du har skrivit, och efter Retur stannar du kvar i rutan.

Medan du söker i panelen öppnas redigeraren fortfarande under raden. Medan du sorterar panelen efter namn öppnas den i ett eget fönster. I båda fallen är raderna för layout enskilda egenskaper igen.

Ett **Ångra** tar tillbaka en ändring i någon av redigerarna. Jag provade raderna för layout, en tidigare utformning av rutorna för de fyra sidorna, den enfärgade färgen och toningen med en knapp och en kant i WPF, och raderna för layout och en färg med en knapp i Windows Forms. Detta var i projekt med OpenAvalon, med en testversion av 6.0.0 på macOS med Apple silicon, genom utvecklingsmiljöns automatisering. Jag har inte provat bilden, att dra i toningsstapeln eller flera element markerade samtidigt.

### Visa exempelvärden i ett WPF-fönster {#design-data}

Text som kommer från en databindning är tom i designen, eftersom programmet inte körs. Designern visar de värden som du skriver med prefixet `d:`. Programmet bortser från dem.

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

- `d:DataContext` med `d:DesignInstance` ger bindningarna ett objekt. Med `IsDesignTimeCreatable=True` skapar designern en `Person` och visar dess värden. Utan det förblir de bundna texterna tomma.
- `d:` före en annan egenskap, till exempel `d:Text`, anger dess värde endast i designen.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` fyller en lista med påhittade objekt. De passar bindningarna i objektmallen eller i kolumnerna.
- Ett element som `<d:Button>` finns bara i designen.

En `ListBox`, `ListView` eller `DataGrid` som du drar från panelen Verktygslåda får exempeldata direkt. För att stänga av det avmarkerar du **Visa exempeldata i nya listor** under **Verktyg > Inställningar > Textredigerare > WPF-redigerare**.

### Ändra vanliga egenskaper vid elementet {#suggested-actions}

Ett markerat element i ett WPF-fönster har en glödlampa bredvid sig. Klicka på den, eller tryck på Ctrl+. (punkttangenten).

- **Vanliga egenskaper** har de egenskaper som du oftast ändrar, till exempel `Text`, `FontSize` och `Margin`. För en lista slår `ShowSampleData` på och av exempeldatan.
- **Bindning** binder en egenskap till data. Välj egenskapen, skriv sökvägen, till exempel `Name`, och välj **Bind**. **Ta bort** tar bort bindningen.

Jag provade exempelvärdena och glödlampan i ett OpenAvalon-fönster, i ett utvecklingsbygge på macOS med Apple silicon, genom utvecklingsmiljöns automatisering, inte med musen eller tangentbordet.

### Flytta ett värde till en resurs {#convert-to-resource}

Du kan göra om ett värde hos ett element till en resurs för sidan och sedan använda den även för andra element.

1. Markera elementet, till exempel en knapp med röd `Background`.
2. I panelen Egenskaper högerklickar du på egenskapens namn och väljer **Konvertera till ny resurs...**.
3. Skriv ett namn, till exempel `Accent`.

Designern flyttar värdet till fönstrets resurser och refererar till det:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Kommandot finns bara när elementet självt anger egenskapen, och inte för en bindning eller ett värde som redan är en resurs. Namnet måste vara nytt. Resursen hamnar i den fil som du redigerar, inte i `App.xaml`.

### Ändra mallen för en kontroll {#copy-template}

En mall anger hur en kontroll ritas. Du kan utgå från den som kontrollen har nu: högerklicka på kontrollen i designen och välj **Redigera mall > Redigera en kopia**. Designern skriver mallen till fönstrets resurser, med de penslar och format som den använder, och anger kontrollens `Template`. Ändra den sedan i XAML-koden.

Detta lägger till många rader: en knapp får nio penslar och en mall. Namnen har ett nummer, till exempel `ButtonTemplate1`. Designern avvisar mallar som kommer från `App.xaml`, från en annan resursfil eller från ett kontrollbibliotek.

Ett **Ångra** tar tillbaka vartdera kommandot. Jag provade båda i ett OpenAvalon-fönster, med en testversion av 6.0.0 på macOS med Apple silicon, genom utvecklingsmiljöns automatisering. Mallarna var de för en knapp, en kryssruta, en redigerbar kombinationsruta och ett skjutreglage, och programmet gick fortfarande att bygga. Jag har inte provat Microsoft WPF, och inte heller de fall där designern avvisar en mall.

### Windows Forms {#windows-forms}

Stegen är desamma med ett formulär. För ett formulär har panelen Verktygslåda de grupper som Visual Studio har för Windows Forms, till exempel **Vanliga kontroller** och **Behållare**. När du släpper en kontroll från ett annat projekt i lösningen lägger designern till projektreferensen. Det har jag inte provat. En släppt knapp blir ett fält `button1` och kod som skapar den. En ändrad `Text` blir en rad `button1.Text = "Clear";`, och en händelse blir en rad som `button1.Click += ClearClicked;`. Dessa rader finns i formulärets `.Designer.cs`-fil. I Visual Basic får metoden `Handles Button1.Click` i stället för en sådan rad; det har jag inte heller provat. En ändring rör bara sina egna instruktioner i `InitializeComponent`, och de står i den ordning som Visual Studio skriver dem. Jag har inte jämfört resultatet med Visual Studio.

En `Font` i panelen Egenskaper fälls ut till listan med installerade teckensnitt, storleken och stilarna, som [alltid syns](#font-area). När ett formulär namnger ett teckensnitt som inte är installerat på din dator behåller designern det namnet. Det har jag inte provat.

Du kan redigera de egenskaper som en `ToolTip` eller en `ErrorProvider` ger de andra kontrollerna. Markera en kontroll, så visar panelen Egenskaper dem med komponentens namn, till exempel **ToolTip on toolTip1**. En tom text tar bort knappbeskrivningen. Jag provade det för en knapp i ett C#-projekt, i ett utvecklingsbygge på macOS med Apple silicon, genom utvecklingsmiljöns automatisering. OpenDevelops utvecklare säger att det även fungerar i Visual Basic-projekt.

**Projektets bilder och texter.** Designern visar en bild, en text eller en inställning som formuläret tar från projektets resurser eller inställningar, till exempel `Properties.Resources.logo`. Du behöver inte bygga projektet först. För att välja en bild markerar du en kontroll, till exempel en `PictureBox`, och klickar på **...** bredvid `Image` i panelen Egenskaper. Menyn listar bilderna i projektets resurser. **Från fil...** lägger in en annan bild i formulärets resurser, och **(ingen)** tar bort bilden. Om projektet inte har några bilder öppnar knappen fildialogrutan direkt. Jag provade en bild och en text i ett C#-projekt, i en testversion av 6.0.0 på macOS, genom utvecklingsmiljöns automatisering. Jag har inte provat inställningar, **Från fil...** eller Visual Basic.

![Ett formulär med en ny knapp markerad och dess egenskaper](../../manual/images/designer-properties.png)

**Flytta, kopiera och klistra in.**

- Släpp en kontroll i valfri behållare, till exempel en cell i en `TableLayoutPanel` eller en panel i en `SplitContainer`, eller dra den från en behållare till en annan. Designern markerar platsen under musen.
- En inklistrad kontroll behåller sin storlek, och en kopierad behållare behåller det som finns i den. Du kan även klistra in i ett annat formulär.
- **Klistra in** lägger kopian i den behållare som du har markerat.

**Inställningar, format och masker.** Raden **(ApplicationSettings)** i panelen Egenskaper binder en egenskap till en inställning i projektet. Raderna `FormatString` för en lista och `Mask` för en `MaskedTextBox` har en knapp som öppnar en dialogruta med de vanliga valen.

**Kod som du har ändrat för hand.** Designern kan ändra eller ta bort kod i `InitializeComponent` som ingen designer skriver, till exempel `#if` eller en slinga. Dess statusrad namnger den första sådana raden. Håll egen kod i konstruktorn, efter anropet av `InitializeComponent`, eller i en annan metod.

Jag provade dessa i en testversion av 6.0.0 på macOS med ett C#-formulär, genom utvecklingsmiljöns automatisering: en knapp i en `Panel` och en kryssruta i en `FlowLayoutPanel`, en kopierad panel med dess knapp i en annan behållare, de två dialogrutorna och varningen för ett `#if`. Jag har inte provat att dra med musen, de andra behållarna, att klistra in i ett annat formulär eller **(ApplicationSettings)**.

**Ändringar utifrån.** Från 6.0.1 visar designen ändringen direkt när ett annat program ändrar formuläret. Så länge koden har ett syntaxfel ligger den senaste bilden kvar, nedtonad, och statusfältet anger filen och raden. Designen kommer tillbaka när koden är rätt.

### Formulär gjorda för .NET Framework {#net-framework-forms}

.NET använder ett större standardteckensnitt än .NET Framework. Ett program visar därför ett äldre formulär större än vad koden säger, och designern visar det också i den storleken. Du ser det i koden: `AutoScaleDimensions` är `6, 13` i stället för `7, 15`.

- Att öppna formuläret ändrar inte filen.
- Din första ändring skriver de nya storlekarna och positionerna för hela formuläret, och statusraden säger det. Räkna med en stor diff för varje sådant formulär. Ett **Ångra** tar tillbaka allt.
- Dessa formulär behåller sina tal: lokaliserbara formulär, formulär härledda från ett annat formulär, formulär med ett eget teckensnitt och alla formulär i ett projekt för .NET Framework eller med `ApplicationDefaultFont`.

Detta kommer från programkoden och dess tester. Jag har inte provat det i utvecklingsmiljön.

### Dubbelklicka på en kontroll {#double-click}

Ett dubbelklick på en kontroll i designen skapar hanteraren för dess standardhändelse, eller hittar den, och öppnar koden. I ett formulär fungerar det även för en komponent under formuläret, till exempel händelsen `Tick` för en `Timer`.

I ett WPF-fönster får en knapp `Click`, en listruta `SelectionChanged`. Texten för en `TextBlock`, en `Label`, en `TextBox` och ett menyobjekt redigeras i stället på plats. Ändra texten på en knapp i panelen Egenskaper.

Detta kommer från designernas källkod. Jag har inte provat det med musen.

### Vad som har provats {#what-was-tried}

I båda designerna gjordes dragningen och klicket som markerar med verklig pekarinmatning. Egenskapsändringen och händelsen kördes genom utvecklingsmiljöns automatiseringsåtgärder, inte med musen i panelen Egenskaper.

## Om designvyn är tom {#if-the-design-view-is-empty}

Bygg lösningen först. Designern läser in det program som bygget skapade, så ett projekt som aldrig har byggts har ingenting att visa.
