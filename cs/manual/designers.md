# Vizuální návrháři

Návrhář ukazuje okno nebo formulář tak, jak vypadá, vedle jeho kódu. OpenDevelop má jeden pro soubory XAML programů WPF a jeden pro Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Váš první program WPF](walkthroughs/first-wpf-program.md), [Zobrazte data v okně WPF](walkthroughs/wpf-data-and-styles.md), [Váš první program Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Návrhové zobrazení {#the-design-view}

Když otevřete soubor `.xaml` nebo hlavní soubor formuláře, editor zobrazí dvě části: nahoře návrh a dole kód. Karty pod návrhem přepínají mezi oběma zobrazeními. Řádek nad kartami říká, který návrhář obrázek vykreslil, například „Rendered by OpenAvalon design host“.

![Návrhové zobrazení okna s jeho XAML pod ním](../../manual/images/designer.png)

Panel nástrojů nad návrhem obsahuje přiblížení obrázku. Chcete-li vidět vlastnosti vybraného prvku, zvolte v nabídce **Zobrazení** položku **Vlastnosti**. **Zobrazení > Osnova** zobrazí prvky jako strom.

### Více místa pro jednu část {#split-bar}

Pruh s kartami leží mezi návrhem a kódem. Přetažením ho můžete jednu ze dvou částí zvětšit. Jeho tlačítka obě části prohodí, přesunou druhou do vlastního okna, umístí je vedle sebe nebo nad sebe a druhou sbalí. To jsem ještě nezkoušel.

### Psaní XAML vedle návrhu {#live-design}

Návrh okna WPF sleduje XAML, který píšete pod ním, asi půl sekundy po posledním stisku klávesy. Změna v návrhu se v XAML projeví okamžitě. Otevřený návrh také po sestavení zobrazí změněné ovládací prvky.

Dokud má XAML chybu, zůstává poslední úplný návrh a stavový řádek říká, co je špatně. Dokud není XAML zase v pořádku, nelze v návrhu nic měnit. Soubor si ponechá, co jste napsali.

To jsem ještě nezkoušel.

::: warning Aktualizace z 6.0.0
Ve verzi 6.0.0 může v uloženém souboru chybět text, který napíšete po kliknutí na kartu **Návrh**. Verze 6.0.1 to opravuje. Viz [Aktualizace](installation.md#updates).
:::

## Programy WPF {#wpf-programs}

Ve Windows program, který používá Microsoft WPF, vykresluje vlastní návrhový hostitel od Microsoftu. V macOS a Linuxu tento hostitel neexistuje, takže návrhové zobrazení uvede, že projekt používá Microsoft WPF, který běží jen ve Windows. Program, který používá OpenAvalon, se vykreslí ve všech systémech. Viz [Migrace programu WPF nebo Windows Forms](../ui-framework/migrating.md) a [Váš první program s OpenAvalon](../ui-framework/first-program.md).

## Programy Windows Forms {#windows-forms-programs}

Formulář vykresluje návrhový hostitel OpenAvalon. Karty jsou **Návrh** a **Zdrojový kód**. U formuláře vytvořeného pro Windows Forms od Microsoftu viz [Migrace programu WPF nebo Windows Forms](../ui-framework/migrating.md#windows-forms).

## Úprava okna nebo formuláře {#edit-a-window-or-a-form}

OpenDevelop je sám programem s OpenAvalon a OpenAvalon je návrhář, který funguje ve všech systémech. Tyto kroky byly vyzkoušeny s oknem OpenAvalon; rozdíly u Windows Forms následují. Návrháři Microsoft WPF a Microsoft Windows Forms, které existují jen ve Windows, vyzkoušeny nebyly.

1. Zobrazte panel **Panel nástrojů**. Uvádí ovládací prvky, které můžete přidat, ve skupinách jako ve Visual Studiu: **Běžné ovládací prvky WPF** a **Všechny ovládací prvky WPF** pro okno WPF. Ovládací prvky vašeho vlastního projektu a jeho odkazů jsou na prvním místě. Seznam posouvejte nebo ho zúžíte psaním do pole nahoře.
2. Přetáhněte ovládací prvek z panelu na návrh. Návrhář přidá do XAML element a vybere ho. Existují i [další způsoby](#place-a-control).
3. Kliknutím na prvek v návrhu ho vyberete, nebo ho zvolte v **Zobrazení > Osnova**. Panel **Vlastnosti** zobrazí jeho vlastnosti. Změňte některou, například `Content` tlačítka, a XAML se změní s ní. Kliknutím na záhlaví vykresleného okna vyberete samotné okno a kliknutím vedle návrhu se nevybere nic.
4. Stisknutím tlačítka s bleskem v panelu Vlastnosti zobrazíte seznam událostí prvku. Dvakrát klikněte na název `Click` a návrhář přidá do XAML `Click="Button_Click"` a do souboru `MainWindow.xaml.cs` prázdnou metodu `Button_Click` a metodu otevře. Chcete-li [název zvolit sami](#event-names), napište ho vedle události a stiskněte Enter.
5. Uložte soubor. Změny jsou ve zdrojových souborech, takže si je můžete přečíst na kartě **XAML**.

Od verze OpenDevelop 6.0.2 neukotvená strana vybraného prvku ukazuje šedě vzdálenost k okraji kontejneru nebo buňky Grid.

![Panel Panel nástrojů vedle okna OpenAvalon](../../manual/images/designer-tools.png)

Nový ovládací prvek má velikost odpovídající jeho typu: tlačítko má v XAML nastaveno šířku 75 a výšku 23. Popisek nebo zaškrtávací políčko tam velikost nemají a jsou tak velké jako jejich text. Vyzkoušel jsem to v testovací verzi 6.0.0 v macOS, i s textovým polem a polem se seznamem, prostřednictvím automatizace IDE.

<a id="place-a-control"></a>**Další způsoby přidání ovládacího prvku.** Vyberte ovládací prvek v panelu Panel nástrojů a potom kliknutím do návrhu ho umístěte v obvyklé velikosti, nebo myší nakreslete jeho obdélník. Klávesou Esc volbu zrušíte. Dvojím kliknutím nebo klávesou Enter v panelu Panel nástrojů ho přidáte do vybraného kontejneru. To vše funguje i u formuláře. Zatím jsem to nezkoušel.

**Snazší zadávání hodnot v panelu Vlastnosti.** Týká se to oken WPF. Vyzkoušel jsem to v testovací verzi 6.0.0 v macOS s čipem Apple prostřednictvím automatizace IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` a vlastnosti, které mohou být i prázdné, například `IsChecked` zaškrtávacího políčka, mají rozevírací seznam se známými hodnotami. Hodnotu můžete stále napsat, například `450` pro tloušťku písma. `TextDecorations` dříve upravit nešlo.
- `FontFamily` uvádí nainstalovaná písma, každé napsané vlastními znaky. Položky `TextDecorations` ukazují své čáry.
- `RowDefinitions` a `ColumnDefinitions` prvku `Grid` zobrazují velikosti jako text, například `40, *, Auto`, a můžete je tam psát. Tlačítko vedle otevře jeden řádek pro každý řádek nebo sloupec s jeho číslem, jednotkou a aktuální velikostí a s tlačítky pro vložení a odstranění. Když řádek nebo sloupec vložíte nebo odstraníte, ovládací prvky v ostatních zůstanou tam, kde byly. Jedno **Zpět** vrátí jednu změnu. Když je velikost svázána s daty nebo jsou všechny velikosti napsány v jednom atributu, například `RowDefinitions="40,*"`, můžete je měnit jen v XAML. Tyto dva případy jsem nezkoušel. Tento editor byl ověřen jen v macOS.

**Nabídka Úpravy.** **Vyjmout**, **Kopírovat**, **Vložit**, **Odstranit**, **Zpět** a **Znovu** fungují i v návrhu, z nabídky i pomocí kláves. Od verze 6.0.1 fungují také hned po kliknutí na kartu **Návrh** a z panelu **Osnova**. Shift+kliknutí nebo Ctrl+kliknutí přidá prvek do výběru, nebo ho z něj odebere.

### Vlastní název obslužné rutiny události {#event-names}

Název, který napíšete vedle události v panelu Vlastnosti, také dostane svou metodu.

- Stiskněte Enter a návrhář metodu přidá. Zůstanete v panelu. Pokud už třída metodu s tímto názvem má, návrhář použije ji.
- Název, který metoda mít nemůže, například `class`, je odmítnut a panel znovu ukáže starý název.
- Smazáním názvu odeberete obslužnou rutinu z prvku. Metoda ve vašem kódu zůstane.
- Šipka vedle názvu vypisuje metody, které k události pasují. Zvolte některou a použije se. Funguje to v C# a Visual Basic, ne v F#. F4 otevře seznam z klávesnice.

V okně WPF jedno **Zpět** vrátí název i novou metodu najednou. Vyzkoušel jsem to v oknech C#, Visual Basic a [F#](vb-fsharp-desktop.md#events-in-an-f-window) a ve formuláři C#. V C# jsem vyzkoušel také název metody, která už existovala, a seznam v okně i ve formuláři.

### Přesouvání a změna velikosti na rastru {#raster}

Prvek okna WPF, který přesouváte nebo měníte jeho velikost, se přichytává k rastru o kroku 8 a rastr je v návrhu vidět, dokud nepustíte tlačítko. Pokud jste ve starší verzi zvolili něco jiného, vaše volba zůstane.

Panel nástrojů nad návrhem má tlačítko, které přichytávání vypne, seznam s jinými šířkami a tlačítko, které skryje rastr během přetahování. Další tlačítko zapíná a vypíná vodicí čáry k ostatním prvkům.

Formulář se zpočátku přichytává k čarám u ostatních ovládacích prvků a žádný rastr nezobrazuje. Chcete-li používat rastr, zvolte v možnostech mřížky v **Nástroje > Možnosti > Návrhář Windows Forms** pro **Režim zarovnání** hodnotu **Přichytit k mřížce**. Toto nastavení jsem nezkoušel.

Vyzkoušel jsem přesouvání a změnu velikosti tlačítka v okně WPF a změnu velikosti ve formuláři s výchozím nastavením.

### Nastavení písma na jednom místě {#font-area}

Panel Vlastnosti má rodinu, velikost a styly písma vybraného prvku pohromadě na jednom místě. U prvku WPF jsou v kategorii **Text** a u ovládacího prvku Windows Forms v kategorii **Vzhled**.

- Zvolte rodinu ze seznamu nebo napište její název.
- Zvolte nebo napište velikost. Samotné číslo je ve WPF v pixelech. U ovládacího prvku Windows Forms zachovává jednotku, kterou písmo má, zpočátku body. Jednotku můžete také napsat, například `18pt` nebo `20px`. Okna WPF ukládají pixely, takže z `18pt` se stane `24`.
- Tlačítka zapínají a vypínají tučné písmo, kurzívu a podtržení. Ovládací prvek Windows Forms má také jedno pro přeškrtnutí.

Text, který není velikostí, nic nezmění. Jedno **Zpět** vrátí jednu změnu. Jednotlivé vlastnosti, například `FontWeight`, můžete stále zobrazit pro hodnoty, které tlačítka nemají. Při hledání v panelu nebo řazení podle názvu vidíte jen jednotlivé vlastnosti.

Vyzkoušel jsem to s textovým blokem, tlačítkem a popiskem v projektech WPF a Windows Forms s OpenAvalon s testovací verzí 6.0.0 v macOS s čipem Apple prostřednictvím automatizace IDE. Vývojáři OpenDevelopu to vyzkoušeli ve Windows. Nezkoušel jsem seznam rodin ani několik prvků vybraných najednou.

### Nastavení velikosti, polohy a okrajů na jednom místě {#layout-area}

První řádky kategorie **Rozložení** nastavují rozložení vybraného prvku, u prvků WPF i ovládacích prvků Windows Forms.

| Řádek | WPF | Windows Forms |
|---|---|---|
| Velikost | Pole pro šířku a pro výšku. Prázdné pole znamená `Auto` | Jedno pole se šířkou a výškou |
| Poloha | | `Location`, jedno pole s X a Y |
| Zarovnání | Po čtyřech tlačítkách pro `HorizontalAlignment` a `VerticalAlignment`. Kliknutím na aktivní se vrátíte k výchozí hodnotě | |
| `Margin`, `Padding` | Jedno pole s celou hodnotou: vlevo, nahoře, vpravo, dole | Totéž |

- Hodnotu nastavíte stisknutím Enter nebo opuštěním řádku. Esc vrátí starou. Čísla na řádku se nastavují společně.
- Chcete-li nastavit všechny čtyři strany najednou, napište je do pole, například `8,4` pro levou a pravou a potom horní a dolní.
- Tlačítko vedle hodnoty s několika čísly rozbalí pole pro každou stranu. To jsem nezkoušel.
- Windows Forms zde přijímá jen celá čísla. Co není číslo, nic nezmění.
- Značka na konci řádku ukazuje, že hodnotu nastavuje sám prvek. Kliknutím na ni se vrátíte k výchozí hodnotě.
- Tlačítko **...** v prvním řádku zobrazí i jednotlivé vlastnosti.

Pole pro šířku, výšku nebo velikost písma v okně WPF mají šipky a přijímají slovo nebo jednotku, například `Auto` nebo `2in`. Chybná hodnota dostane už během psaní červený rámeček s důvodem. To jsem ještě nezkoušel.

`BorderThickness` a `CornerRadius` v okně WPF mají stejné pole ve vlastních řádcích. Rohy jdou po směru hodinových ručiček od levého horního. Hodnota, která není čtyřmi čísly, například vazba, se zobrazuje jako text.

### Volba barev a štětců {#brush-area}

Klikněte v panelu Vlastnosti na barvu vlastnosti, jako je `Background` nebo `BackColor`. Pod řádkem se otevře editor a každá změna se okamžitě projeví v návrhu. Dalším kliknutím na barvu nebo na křížek ho zavřete.

U prvku WPF má editor tyto karty:

- **Žádný štětec** odstraní štětec.
- **Plná barva** má pole pro výběr a políčka pro čísla barvy.
- **Přechod** má pruh s barvami přechodu a pod pruhem malý ukazatel pro každou barvu. Kliknutím na pruh přidáte barvu. Přetažením jejího ukazatele ji přesunete, nebo ukazatel přetáhněte dolů a pusťte, čímž barvu odeberete. Nad pruhem zvolte **Lineární** nebo **Radiální**. Tlačítka vedle nich přechod obrátí nebo přejdou na barvu před nebo za.
- **Obrázek** vyplní vlastnost obrázkem.
- **Prostředky** obsahuje štětce z prostředků okna a systémové barvy.

Ovládací prvek Windows Forms má jen **Plnou barvu** a **Prostředky**. Druhá karta uvádí barvy s názvem, například `Highlight`.

V poli Esc vrátí to, co jste napsali, a po Enter v poli zůstanete.

Když v panelu hledáte, editor se stále otevírá pod řádkem. Když panel řadíte podle názvu, otevírá se ve vlastním okně. V obou případech jsou řádky rozložení opět jednotlivými vlastnostmi.

Jedno **Zpět** vrátí jednu změnu kteréhokoli editoru. Vyzkoušel jsem řádky rozložení, starší podobu polí pro čtyři strany, plnou barvu a přechod s tlačítkem a ohraničením ve WPF a řádky rozložení a barvu s tlačítkem ve Windows Forms. Bylo to v projektech s OpenAvalon s testovací verzí 6.0.0 v macOS s čipem Apple prostřednictvím automatizace IDE. Obrázek, přetahování v pruhu přechodu ani několik prvků vybraných najednou jsem nezkoušel.

### Zobrazení ukázkových hodnot v okně WPF {#design-data}

Text, který pochází z datové vazby, je v návrhu prázdný, protože program neběží. Návrhář zobrazuje hodnoty, které zapíšete s předponou `d:`. Program je ignoruje.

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

- `d:DataContext` s `d:DesignInstance` dává vazbám objekt. S `IsDesignTimeCreatable=True` návrhář vytvoří `Person` a zobrazí jeho hodnoty. Bez toho zůstanou svázané texty prázdné.
- `d:` před jinou vlastností, například `d:Text`, nastaví její hodnotu jen v návrhu.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` naplní seznam vymyšlenými položkami. Odpovídají vazbám šablony položky nebo sloupců.
- Element jako `<d:Button>` je jen v návrhu.

`ListBox`, `ListView` nebo `DataGrid`, který přetáhnete z panelu Panel nástrojů, hned dostane ukázková data. Chcete-li to vypnout, zrušte zaškrtnutí **Zobrazovat ukázková data v nových seznamech** v **Nástroje > Možnosti > Textový editor > Editor WPF**.

### Změna běžných vlastností přímo u prvku {#suggested-actions}

Vybraný prvek v okně WPF má vedle sebe žárovku. Klikněte na ni nebo stiskněte Ctrl+. (klávesu tečka).

- **Běžné vlastnosti** obsahuje vlastnosti, které měníte nejčastěji, například `Text`, `FontSize` a `Margin`. U seznamu `ShowSampleData` zapíná a vypíná ukázková data.
- **Vazba** sváže vlastnost s daty. Zvolte vlastnost, napište cestu, například `Name`, a zvolte **Svázat**. **Odebrat** vazbu odstraní.

Ukázkové hodnoty a žárovku jsem vyzkoušel v okně OpenAvalon ve vývojovém sestavení v macOS s čipem Apple prostřednictvím automatizace IDE, ne myší ani klávesnicí.

### Přesunutí hodnoty do prostředku {#convert-to-resource}

Hodnotu prvku můžete změnit na prostředek stránky a pak ji použít i pro další prvky.

1. Vyberte prvek, například tlačítko s červeným `Background`.
2. V panelu Vlastnosti klikněte pravým tlačítkem na název vlastnosti a zvolte **Převést na nový prostředek...**.
3. Napište název, například `Accent`.

Návrhář přesune hodnotu do prostředků okna a odkazuje se na ni:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Příkaz je k dispozici jen tehdy, když vlastnost nastavuje sám prvek, a ne u vazby ani u hodnoty, která už prostředkem je. Název musí být nový. Prostředek jde do souboru, který upravujete, ne do `App.xaml`.

### Změna šablony ovládacího prvku {#copy-template}

Šablona určuje, jak se ovládací prvek vykresluje. Můžete začít od té, kterou prvek má nyní: klikněte na prvek v návrhu pravým tlačítkem a zvolte **Upravit šablonu > Upravit kopii**. Návrhář zapíše šablonu do prostředků okna se štětci a styly, které používá, a nastaví `Template` ovládacího prvku. Potom ji měňte v XAML.

Přidá to mnoho řádků: tlačítko dostane devět štětců a jednu šablonu. Názvy mají číslo, například `ButtonTemplate1`. Návrhář odmítá šablony, které pocházejí z `App.xaml`, z jiného souboru prostředků nebo z knihovny ovládacích prvků.

Jedno **Zpět** vrátí kterýkoli z obou příkazů. Oba jsem vyzkoušel v okně OpenAvalon s testovací verzí 6.0.0 v macOS s čipem Apple prostřednictvím automatizace IDE. Šlo o šablony tlačítka, zaškrtávacího políčka, upravitelného pole se seznamem a posuvníku a program se stále sestavil. Microsoft WPF jsem nezkoušel a ani případy, které návrhář u šablony odmítá.

### Windows Forms {#windows-forms}

S formulářem jsou kroky stejné. U formuláře má panel Panel nástrojů skupiny, jaké má Visual Studio pro Windows Forms, například **Společné ovládací prvky** a **Kontejnery**. Když pustíte ovládací prvek z jiného projektu řešení, návrhář přidá odkaz na projekt. To jsem nezkoušel. Puštěné tlačítko se stane polem `button1` a kódem, který ho vytvoří. Změněný `Text` se stane řádkem `button1.Text = "Clear";` a událost řádkem jako `button1.Click += ClearClicked;`. Tyto řádky jsou v souboru `.Designer.cs` formuláře. Ve Visual Basic dostane metoda místo takového řádku `Handles Button1.Click`; ani to jsem nezkoušel. Změna se dotkne jen vlastních příkazů v `InitializeComponent` a ty jsou v pořadí, v jakém je zapisuje Visual Studio. Výsledek jsem s Visual Studiem neporovnal.

`Font` v panelu Vlastnosti se rozbalí na seznam nainstalovaných písem, velikost a styly, které jsou [vždy viditelné](#font-area). Když formulář jmenuje písmo, které ve vašem počítači není nainstalováno, návrhář tento název ponechá. To jsem nezkoušel.

Můžete upravovat vlastnosti, které `ToolTip` nebo `ErrorProvider` dává ostatním ovládacím prvkům. Vyberte ovládací prvek a panel Vlastnosti je zobrazí s názvem komponenty, například **ToolTip na toolTip1**. Prázdný text popisek odstraní. Vyzkoušel jsem to u tlačítka v projektu C# ve vývojovém sestavení v macOS s čipem Apple prostřednictvím automatizace IDE. Vývojáři OpenDevelopu uvádějí, že to funguje i v projektech Visual Basic.

**Obrázky a texty projektu.** Návrhář zobrazuje obrázek, text nebo nastavení, které formulář bere z prostředků nebo nastavení projektu, například `Properties.Resources.logo`. Projekt nemusíte nejdřív sestavit. Chcete-li zvolit obrázek, vyberte ovládací prvek, například `PictureBox`, a klikněte na **...** vedle `Image` v panelu Vlastnosti. Nabídka uvádí obrázky z prostředků projektu. **Ze souboru...** vloží do prostředků formuláře jiný obrázek a **(žádný)** obrázek odstraní. Pokud projekt žádné obrázky nemá, tlačítko rovnou otevře dialogové okno souboru. Vyzkoušel jsem obrázek a text v projektu C# v testovací verzi 6.0.0 v macOS prostřednictvím automatizace IDE. Nastavení, **Ze souboru...** ani Visual Basic jsem nezkoušel.

![Formulář s vybraným novým tlačítkem a jeho vlastnostmi](../../manual/images/designer-properties.png)

**Přesouvání, kopírování a vkládání.**

- Pusťte ovládací prvek do libovolného kontejneru, například do buňky `TableLayoutPanel` nebo panelu `SplitContainer`, nebo ho přetáhněte z jednoho kontejneru do druhého. Návrhář označí místo pod myší.
- Vložený ovládací prvek si zachová velikost a zkopírovaný kontejner to, co je v něm. Vkládat můžete i do jiného formuláře.
- **Vložit** dá kopii do kontejneru, který jste vybrali.

**Nastavení, formáty a masky.** Řádek **(ApplicationSettings)** v panelu Vlastnosti sváže vlastnost s nastavením projektu. Řádky `FormatString` seznamu a `Mask` prvku `MaskedTextBox` mají tlačítko, které otevře dialogové okno s obvyklými možnostmi.

**Ručně změněný kód.** Návrhář může změnit nebo odstranit kód v `InitializeComponent`, který žádný návrhář nezapisuje, například `#if` nebo cyklus. Jeho stavový řádek jmenuje první takový řádek. Vlastní kód mějte v konstruktoru za voláním `InitializeComponent` nebo v jiné metodě.

Tyto věci jsem vyzkoušel v testovací verzi 6.0.0 v macOS s formulářem C# prostřednictvím automatizace IDE: tlačítko v `Panel` a zaškrtávací políčko ve `FlowLayoutPanel`, zkopírovaný panel s tlačítkem v jiném kontejneru, obě dialogová okna a upozornění na `#if`. Přetahování myší, ostatní kontejnery, vkládání do jiného formuláře ani **(ApplicationSettings)** jsem nezkoušel.

**Změny zvenčí.** Od verze 6.0.1 platí, že když formulář změní jiný program, návrh změnu hned zobrazí. Dokud je v kódu syntaktická chyba, zůstává zobrazený poslední obraz, ztlumený, a stavový řádek uvádí soubor a řádek. Návrh se vrátí, jakmile je kód v pořádku.

### Formuláře vytvořené pro .NET Framework {#net-framework-forms}

.NET používá větší výchozí písmo než .NET Framework. Program proto zobrazí starší formulář větší, než říká jeho kód, a návrhář ho v této velikosti zobrazí také. V kódu to poznáte: `AutoScaleDimensions` je `6, 13` místo `7, 15`.

- Otevření formuláře soubor nemění.
- Vaše první změna zapíše nové velikosti a polohy celého formuláře a stavový řádek to uvede. U každého takového formuláře počítejte s jedním velkým rozdílem. Jedno **Zpět** vrátí všechno.
- Tyto formuláře si svá čísla ponechají: lokalizovatelné formuláře, formuláře odvozené od jiného formuláře, formuláře s vlastním písmem a všechny formuláře projektu pro .NET Framework nebo s `ApplicationDefaultFont`.

Vychází to z kódu programu a jeho testů. V IDE jsem to nezkoušel.

### Dvojité kliknutí na ovládací prvek {#double-click}

Dvojí kliknutí na ovládací prvek v návrhu vytvoří obslužnou rutinu jeho výchozí události, nebo ji najde, a otevře kód. Ve formuláři to funguje i pro komponentu pod formulářem, například pro událost `Tick` komponenty `Timer`.

V okně WPF dostane tlačítko `Click` a pole se seznamem `SelectionChanged`. Text prvků `TextBlock`, `Label`, `TextBox` a položky nabídky se místo toho upravuje přímo na místě. Text tlačítka změňte v panelu Vlastnosti.

Vychází to ze zdrojového kódu návrhářů. Myší jsem to nezkoušel.

### Co bylo vyzkoušeno {#what-was-tried}

V obou návrhářích bylo přetahování a kliknutí, které vybírá, provedeno skutečným vstupem ukazatele. Změna vlastnosti a událost byly spuštěny akcemi automatizace IDE, ne myší v panelu Vlastnosti.

## Když je návrhové zobrazení prázdné {#if-the-design-view-is-empty}

Nejdřív sestavte řešení. Návrhář načítá program, který sestavení vytvořilo, takže projekt, který nikdy nebyl sestaven, nemá co zobrazit.
