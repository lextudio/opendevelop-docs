# Vizuális tervezők

A tervező egy ablakot vagy űrlapot úgy mutat meg, ahogyan kinéz, a kódja mellett. Az OpenDevelopban van egy a WPF-programok XAML-fájljaihoz és egy a Windows Formshoz.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első WPF-program](walkthroughs/first-wpf-program.md), [Adatok megjelenítése WPF-ablakban](walkthroughs/wpf-data-and-styles.md), [Az első Windows Forms-program](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## A tervezőnézet {#the-design-view}

Amikor megnyit egy `.xaml` fájlt vagy egy űrlap fő fájlját, a szerkesztő két részt mutat: fent a tervet, alatta a kódot. A terv alatti fülek váltanak a két nézet között. A fülek fölötti sor megmondja, melyik tervező rajzolta a képet, például „Rendered by OpenAvalon design host”.

![Egy ablak tervezőnézete, alatta az XAML-lel](../../manual/images/designer.png)

A terv fölötti eszköztáron a kép nagyítása található. A kijelölt elem tulajdonságainak megtekintéséhez válassza a **Tulajdonságok** parancsot a **Nézet** menüben. A **Nézet > Vázlat** faként mutatja az elemeket.

### Több hely az egyik résznek {#split-bar}

A fülekkel ellátott sáv a terv és a kód között van. Húzza el, hogy az egyik rész nagyobb legyen. A gombjai felcserélik a két részt, a másodikat saját ablakba helyezik, egymás mellé vagy egymás fölé teszik őket, és összecsukják a másodikat. Ezt még nem próbáltam ki.

### XAML írása a terv mellett {#live-design}

Egy WPF-ablak terve követi az alatta beírt XAML-t, körülbelül fél másodperccel az utolsó billentyűleütés után. A tervben végzett módosítás azonnal megjelenik az XAML-ben. A megnyitott terv összeállítás után a módosított vezérlőket is mutatja.

Amíg az XAML hibás, az utolsó teljes terv marad, és az állapotsor megmondja, mi a baj. Semmit sem módosíthat a tervben, amíg az XAML újra helyes nem lesz. A fájl megtartja, amit beírt.

Ezt még nem próbáltam ki.

::: warning Frissítés a 6.0.0-ról
A 6.0.0-ban a **Tervezés** fülre kattintás után beírt szöveg hiányozhat a mentett fájlból. A 6.0.1-es verzió ezt javítja. Lásd: [Frissítések](installation.md#updates).
:::

## WPF-programok {#wpf-programs}

Windowson a Microsoft WPF-et használó programot a Microsoft saját tervezőgazdája rajzolja meg. macOS-en és Linuxon ez a gazda nem létezik, ezért a tervezőnézet azt írja, hogy a projekt Microsoft WPF-et használ, amely csak Windowson fut. Az OpenAvalont használó program minden rendszeren megrajzolódik. Lásd: [WPF- vagy Windows Forms-program áttelepítése](../ui-framework/migrating.md) és [Az első OpenAvalon-program](../ui-framework/first-program.md).

## Windows Forms-programok {#windows-forms-programs}

Az űrlapot az OpenAvalon tervezőgazdája rajzolja meg. A fülek: **Tervezés** és **Forrás**. A Microsoft Windows Formshoz készült űrlapokról lásd: [WPF- vagy Windows Forms-program áttelepítése](../ui-framework/migrating.md#windows-forms).

## Ablak vagy űrlap szerkesztése {#edit-a-window-or-a-form}

Maga az OpenDevelop is OpenAvalon-program, és az OpenAvalon az a tervező, amely minden rendszeren működik. Ezeket a lépéseket egy OpenAvalon-ablakkal próbáltuk ki; a Windows Forms eltérései alább következnek. A Microsoft WPF és a Microsoft Windows Forms tervezőit, amelyek csak Windowson léteznek, nem próbáltuk ki.

1. Jelenítse meg az **Eszközkészlet** panelt. Ez a hozzáadható vezérlőket a Visual Studio csoportjaiban sorolja fel: WPF-ablaknál a **Gyakori WPF-vezérlők** és a **Minden WPF-vezérlő** csoportban. Először a saját projektje és hivatkozásai vezérlői jönnek. Görgesse a listát, vagy szűkítse a felső mezőbe gépelve.
2. Húzzon egy vezérlőt a panelről a tervre. A tervező elemet ad az XAML-hez, és kijelöli. Van [más mód is](#place-a-control).
3. Kattintson egy elemre a tervben a kijelöléséhez, vagy válassza ki a **Nézet > Vázlat** panelen. A **Tulajdonságok** panel mutatja a tulajdonságait. Módosítson egyet, például egy gomb `Content` tulajdonságát, és vele együtt az XAML is megváltozik. A megrajzolt ablak címsorára kattintva magát az ablakot jelöli ki, a terv mellé kattintva pedig semmit.
4. A Tulajdonságok panelen a villám gombbal listázhatja az elem eseményeit. Kattintson duplán a `Click` névre, és a tervező beírja a `Click="Button_Click"` attribútumot az XAML-be, egy üres `Button_Click` metódust a `MainWindow.xaml.cs` fájlba, és megnyitja a metódust. Ha [saját nevet](#event-names) szeretne adni, írja be az esemény mellé, és nyomja le az Enter billentyűt.
5. Mentse a fájlt. A módosítások a forrásfájlokban vannak, így az **XAML** lapon elolvashatja őket.

Az OpenDevelop 6.0.2-től a kijelölt elem nem horgonyzott oldala szürkén mutatja a tároló vagy a Grid-cella széléig mért távolságot.

![Az Eszközkészlet panel egy OpenAvalon-ablak mellett](../../manual/images/designer-tools.png)

Az új vezérlőnek a típusához illő mérete van: egy gomb 75 széles és 23 magas, ez az XAML-ben van beállítva. A címkének és a jelölőnégyzetnek ott nincs mérete, akkora, amekkora a szövege. Ezt a 6.0.0 egyik tesztverziójában, macOS-en, egy szövegmezővel és egy listamezővel is kipróbáltam az IDE automatizálásán keresztül.

<a id="place-a-control"></a>**Vezérlő hozzáadásának egyéb módjai.** Jelölje ki a vezérlőt az Eszközkészlet panelen, majd kattintson a tervbe, hogy a szokásos méretében helyezze el, vagy rajzolja meg a téglalapját az egérrel. Az Esc megszakítja a választást. Az Eszközkészlet panelen a dupla kattintás vagy az Enter a kijelölt tárolóba teszi. Mindez űrlapnál is működik. Még nem próbáltam ki.

**Egyszerűbb értékek a Tulajdonságok panelen.** Ez a WPF-ablakokra vonatkozik. A 6.0.0 egyik tesztverzióján, Apple-chipes macOS-en próbáltam ki, az IDE automatizálásán keresztül.

- A `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` tulajdonságoknak és az üresen is hagyható tulajdonságoknak, például egy jelölőnégyzet `IsChecked` tulajdonságának legördülő listája van az ismert értékekkel. Továbbra is beírhat értéket, például a vastagsághoz `450`-et. A `TextDecorations` korábban nem volt szerkeszthető.
- A `FontFamily` a telepített betűtípusokat sorolja fel, mindegyiket a saját betűivel írva. A `TextDecorations` bejegyzései megmutatják a vonalaikat.
- Egy `Grid` `RowDefinitions` és `ColumnDefinitions` tulajdonsága szövegként mutatja a méreteket, például `40, *, Auto`, és ott be is írhatja. A mellette lévő gomb minden sorhoz vagy oszlophoz egy sort nyit a számával, egységével és jelenlegi méretével, valamint beszúró és törlő gombokkal. Sor vagy oszlop beszúrásakor vagy törlésekor a többiben lévő vezérlők a helyükön maradnak. Egyetlen **Visszavonás** egy módosítást von vissza. Ha egy méret adathoz van kötve, vagy az összes méret egyetlen attribútumban van megadva, például `RowDefinitions="40,*"`, csak az XAML-ben módosíthatja. Ezt a két esetet nem próbáltam ki. Ezt a szerkesztőt csak macOS-en ellenőriztük.

**A Szerkesztés menü.** A **Kivágás**, **Másolás**, **Beillesztés**, **Törlés**, **Visszavonás** és **Ismétlés** a tervben is működik, a menüből és a billentyűikkel is. A 6.0.1-es verziótól közvetlenül a **Tervezés** fülre kattintás után és a **Vázlat** panelről is működnek. A Shift+kattintás vagy Ctrl+kattintás hozzáad egy elemet a kijelöléshez, vagy kiveszi belőle.

### Eseménykezelő elnevezése {#event-names}

A Tulajdonságok panelen egy esemény mellé beírt név is megkapja a metódusát.

- Nyomja le az Enter billentyűt, és a tervező hozzáadja a metódust. A panelen marad. Ha az osztályban már van ilyen nevű metódus, a tervező azt használja.
- Az a név, amelyet metódus nem viselhet, például `class`, elutasításra kerül, és a panel újra a régi nevet mutatja.
- Törölje a nevet, ha el szeretné távolítani a kezelőt az elemről. A metódus a kódban marad.
- A név melletti nyíl az eseményhez illő metódusokat sorolja fel. Válasszon egyet a használatához. Ez C# és Visual Basic nyelven működik, F#-ban nem. Az F4 a billentyűzetről nyitja meg a listát.

WPF-ablakban egyetlen **Visszavonás** a nevet és az új metódust együtt vonja vissza. Ezt C#-, Visual Basic- és [F#](vb-fsharp-desktop.md#events-in-an-f-window)-ablakokban, valamint egy C#-űrlapon próbáltam ki. C#-ban egy már létező metódus nevét és a listát is kipróbáltam ablakban és űrlapon.

### Áthelyezés és átméretezés rácson {#raster}

Az áthelyezett vagy átméretezett WPF-ablakelem 8-as rácshoz igazodik, és a rács az elengedésig látszik a tervben. Ha egy régebbi verzióban mást választott, a választása megmarad.

A terv fölötti eszköztáron van egy gomb, amely kikapcsolja az igazítást, egy lista más szélességekkel, és egy gomb, amely húzás közben elrejti a rácsot. Egy másik gomb a többi elemhez igazító segédvonalakat kapcsolja be és ki.

Az űrlap eleinte a többi vezérlőnél lévő vonalakhoz igazodik, és nem mutat rácsot. Rács használatához válassza az **Eszközök > Beállítások > Windows Forms-tervező** rácsbeállításaiban az **Igazítási mód** értékeként a **Rácshoz igazítás** lehetőséget. Ezt a beállítást nem próbáltam ki.

Egy gomb áthelyezését és átméretezését WPF-ablakban, egy űrlapon pedig az átméretezését próbáltam ki az alapbeállításokkal.

### A betűtípus beállítása egy helyen {#font-area}

A Tulajdonságok panelen a kijelölt elem betűtípusának családja, mérete és stílusai egy helyen vannak. WPF-elemnél a **Szöveg**, Windows Forms-vezérlőnél a **Megjelenés** kategóriában.

- Válasszon családot a listából, vagy írja be a nevét.
- Válasszon vagy írjon be méretet. A WPF-ben a puszta szám képpontban értendő. Windows Forms-vezérlőnél a betűtípus egységét tartja meg, eleinte a pontot. Az egységet is beírhatja, például `18pt` vagy `20px`. A WPF-ablakok képpontokat tárolnak, ezért a `18pt` értékből `24` lesz.
- Gombok kapcsolják be és ki a félkövér, a dőlt és az aláhúzott stílust. A Windows Forms-vezérlőnek van egy az áthúzáshoz is.

Az a szöveg, amely nem méret, semmit sem módosít. Egyetlen **Visszavonás** egy módosítást von vissza. Az egyes tulajdonságokat, például a `FontWeight` értékét, továbbra is megjelenítheti olyan értékekhez, amelyekhez nincs gomb. Ha keres a panelen, vagy név szerint rendezi, csak az egyes tulajdonságokat látja.

Ezt szövegblokkal, gombbal és címkével próbáltam ki, OpenAvalont használó WPF- és Windows Forms-projektekben, a 6.0.0 egyik tesztverziójával, Apple-chipes macOS-en, az IDE automatizálásán keresztül. Az OpenDevelop fejlesztői Windowson próbálták ki. A családok listáját és több egyszerre kijelölt elemet nem próbáltam ki.

### Méret, pozíció és margók beállítása egy helyen {#layout-area}

Az **Elrendezés** kategória első sorai a kijelölt elem elrendezését állítják be, WPF-elemeknél és Windows Forms-vezérlőknél.

| Sor | WPF | Windows Forms |
|---|---|---|
| Méret | Egy-egy mező a szélességnek és a magasságnak. Az üres mező `Auto` értéket jelent | Egy mező a szélességgel és a magassággal |
| Pozíció | | `Location`, egy mező az X és Y értékkel |
| Igazítás | Négy-négy gomb a `HorizontalAlignment` és a `VerticalAlignment` számára. Az aktív gombra kattintva visszaáll az alapértelmezés | |
| `Margin`, `Padding` | Egy mező a teljes értékkel: bal, felső, jobb, alsó | Ugyanaz |

- Az érték beállításához nyomja le az Enter billentyűt, vagy lépjen ki a sorból. Az Esc visszahozza a régit. Egy sor számai együtt állítódnak be.
- Ha mind a négy oldalt egyszerre szeretné beállítani, írja be őket a mezőbe, például `8,4`: balra és jobbra, majd felülre és alulra.
- A több számot tartalmazó érték melletti gomb oldalanként egy-egy mezőt bont ki. Ezt nem próbáltam ki.
- A Windows Forms itt csak egész számokat fogad el. Ami nem szám, semmit sem módosít.
- A sor végén lévő jel azt mutatja, hogy az elem maga állítja be az értéket. Kattintson rá, hogy visszaálljon az alapértelmezés.
- Az első sorban lévő **...** gomb az egyes tulajdonságokat is megjeleníti.

A WPF-ablakban a szélesség, magasság és betűméret mezőinek nyilai vannak, és szót vagy egységet is elfogadnak, például `Auto` vagy `2in`. A hibás érték gépelés közben piros keretet kap az indoklással. Ezt még nem próbáltam ki.

A WPF-ablakban a `BorderThickness` és a `CornerRadius` a saját sorában ugyanilyen mezőt kap. A sarkok a bal felsőtől az óramutató járása szerint haladnak. A nem négy számból álló érték, például egy kötés, szövegként jelenik meg.

### Színek és ecsetek választása {#brush-area}

Kattintson egy tulajdonság, például a `Background` vagy a `BackColor` színére a Tulajdonságok panelen. A sor alatt szerkesztő nyílik meg, és minden módosítás azonnal látszik a tervben. Kattintson újra a színre vagy a keresztre a bezáráshoz.

WPF-elemnél a szerkesztőnek a következő lapjai vannak:

- A **Nincs ecset** eltávolítja az ecsetet.
- Az **Egyszínű** lapon van egy választómező, valamint mezők a szín számértékeihez.
- A **Színátmenet** lapon van egy sáv az átmenet színeivel, és minden színhez egy kis mutató a sáv alatt. Kattintson a sávra egy szín hozzáadásához. Húzza a mutatóját az áthelyezéshez, vagy húzza lefelé és engedje el a szín eltávolításához. A sáv fölött válassza a **Lineáris** vagy a **Sugárirányú** lehetőséget. A mellettük lévő gombok megfordítják az átmenetet, vagy az előző, illetve következő színre lépnek.
- A **Kép** képpel tölti ki a tulajdonságot.
- Az **Erőforrások** lap az ablak erőforrásainak ecseteit és a rendszerszíneket tartalmazza.

A Windows Forms-vezérlőnek csak **Egyszínű** és **Erőforrások** lapja van. A második a névvel rendelkező színeket sorolja fel, például `Highlight`.

Egy mezőben az Esc visszavonja a beírtat, az Enter után pedig a mezőben marad.

Ha keres a panelen, a szerkesztő továbbra is a sor alatt nyílik meg. Ha név szerint rendezi a panelt, saját ablakban nyílik meg. Mindkét esetben az elrendezés sorai újra egyes tulajdonságok.

Egyetlen **Visszavonás** bármelyik szerkesztő egy módosítását vonja vissza. Kipróbáltam az elrendezés sorait, a négy oldal mezőinek egy korábbi változatát, az egyszínű színt és a színátmenetet egy gombbal és egy kerettel WPF-ben, valamint az elrendezés sorait és egy színt egy gombbal Windows Formsban. Ez OpenAvalont használó projektekben történt, a 6.0.0 egyik tesztverziójával, Apple-chipes macOS-en, az IDE automatizálásán keresztül. A képet, a színátmenet sávján való húzást és több egyszerre kijelölt elemet nem próbáltam ki.

### Mintaértékek megjelenítése WPF-ablakban {#design-data}

Az adatkötésből származó szöveg a tervben üres, mert a program nem fut. A tervező a `d:` előtaggal megadott értékeket mutatja. A program figyelmen kívül hagyja őket.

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

- A `d:DataContext` a `d:DesignInstance` segítségével objektumot ad a kötéseknek. `IsDesignTimeCreatable=True` esetén a tervező létrehoz egy `Person` objektumot, és megjeleníti az értékeit. Enélkül a kötött szövegek üresek maradnak.
- Egy másik tulajdonság elé írt `d:`, például `d:Text`, csak a tervben állítja be az értékét.
- A `d:ItemsSource="{d:SampleData ItemCount=5}"` kitalált elemekkel tölt fel egy listát. Ezek illeszkednek az elemsablon vagy az oszlopok kötéseihez.
- Az olyan elem, mint a `<d:Button>`, csak a tervben létezik.

Az Eszközkészlet panelről behúzott `ListBox`, `ListView` vagy `DataGrid` azonnal mintaadatokat kap. Kikapcsolásához törölje a **Mintaadatok megjelenítése az új listákban** jelölést az **Eszközök > Beállítások > Szövegszerkesztő > WPF-szerkesztő** lapon.

### Gyakori tulajdonságok módosítása az elemnél {#suggested-actions}

A WPF-ablakban kijelölt elem mellett villanykörte látható. Kattintson rá, vagy nyomja le a Ctrl+. (pont) billentyűkombinációt.

- A **Gyakori tulajdonságok** azokat a tulajdonságokat tartalmazza, amelyeket a leggyakrabban módosít, például `Text`, `FontSize` és `Margin`. Listánál a `ShowSampleData` kapcsolja be és ki a mintaadatokat.
- A **Kötés** egy tulajdonságot adathoz köt. Válassza ki a tulajdonságot, írja be az elérési utat, például `Name`, és válassza a **Kötés létrehozása** gombot. Az **Eltávolítás** törli a kötést.

A mintaértékeket és a villanykörtét egy OpenAvalon-ablakban, egy fejlesztői összeállításban, Apple-chipes macOS-en, az IDE automatizálásán keresztül próbáltam ki, nem egérrel vagy billentyűzettel.

### Érték áthelyezése erőforrásba {#convert-to-resource}

Egy elem értékéből a lap erőforrása lehet, amelyet más elemekhez is használhat.

1. Jelölje ki az elemet, például egy piros `Background` hátterű gombot.
2. A Tulajdonságok panelen kattintson a jobb gombbal a tulajdonság nevére, és válassza az **Átalakítás új erőforrássá** parancsot.
3. Írjon be egy nevet, például `Accent`.

A tervező az értéket az ablak erőforrásaiba helyezi át, és hivatkozik rá:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

A parancs csak akkor jelenik meg, ha maga az elem állítja be a tulajdonságot, és nem kötésnél vagy már erőforrásként szereplő értéknél. A névnek újnak kell lennie. Az erőforrás a szerkesztett fájlba kerül, nem az `App.xaml` fájlba.

### Vezérlő sablonjának módosítása {#copy-template}

A sablon megmondja, hogyan rajzolódik meg egy vezérlő. Kiindulhat a vezérlő jelenlegi sablonjából: kattintson a jobb gombbal a vezérlőre a tervben, és válassza a **Sablon szerkesztése > Másolat szerkesztése** parancsot. A tervező az ablak erőforrásaiba írja a sablont a használt ecsetekkel és stílusokkal együtt, és beállítja a vezérlő `Template` tulajdonságát. Ezután módosítsa az XAML-ben.

Ez sok sort ad hozzá: egy gomb kilenc ecsetet és egy sablont kap. A nevekben szám van, például `ButtonTemplate1`. A tervező elutasítja az `App.xaml` fájlból, más erőforrásfájlból vagy vezérlőkönyvtárból származó sablonokat.

Egyetlen **Visszavonás** bármelyik parancsot visszavonja. Mindkettőt egy OpenAvalon-ablakban, a 6.0.0 egyik tesztverziójával, Apple-chipes macOS-en, az IDE automatizálásán keresztül próbáltam ki. A sablonok egy gombé, egy jelölőnégyzeté, egy szerkeszthető kombinált listáé és egy csúszkáé voltak, és a program továbbra is összeállt. A Microsoft WPF-et és azokat az eseteket nem próbáltam ki, amelyekben a tervező elutasít egy sablont.

### Windows Forms {#windows-forms}

Az űrlapnál a lépések ugyanazok. Űrlapnál az Eszközkészlet panelen a Visual Studio Windows Forms-csoportjai szerepelnek, például a **Gyakori vezérlők** és a **Tárolók**. Ha a megoldás egy másik projektjének vezérlőjét dobja rá, a tervező felveszi a projekthivatkozást. Ezt nem próbáltam ki. A ledobott gombból egy `button1` mező és az azt létrehozó kód lesz. A módosított `Text` tulajdonságból `button1.Text = "Clear";` sor, az eseményből pedig például `button1.Click += ClearClicked;` sor lesz. Ezek a sorok az űrlap `.Designer.cs` fájljában vannak. Visual Basicben ilyen sor helyett a metódus kap `Handles Button1.Click` záradékot; ezt sem próbáltam ki. Egy módosítás csak a saját utasításait érinti az `InitializeComponent` metódusban, és azok abban a sorrendben vannak, ahogyan a Visual Studio írja. Az eredményt nem hasonlítottam össze a Visual Studióéval.

A Tulajdonságok panelen egy `Font` a telepített betűtípusok listáját, a méretet és a stílusokat bontja ki, amelyek [mindig látszanak](#font-area). Ha egy űrlap olyan betűtípust nevez meg, amely nincs telepítve a számítógépén, a tervező megtartja ezt a nevet. Ezt nem próbáltam ki.

Szerkesztheti azokat a tulajdonságokat, amelyeket egy `ToolTip` vagy `ErrorProvider` ad a többi vezérlőnek. Jelöljön ki egy vezérlőt, és a Tulajdonságok panel az összetevő nevével együtt mutatja őket, például **ToolTip on toolTip1**. Az üres szöveg eltávolítja az elemleírást. Ezt egy C#-projekt gombján próbáltam ki egy fejlesztői összeállításban, Apple-chipes macOS-en, az IDE automatizálásán keresztül. Az OpenDevelop fejlesztői szerint Visual Basic-projektekben is működik.

**A projekt képei és szövegei.** A tervező megjeleníti azt a képet, szöveget vagy beállítást, amelyet az űrlap a projekt erőforrásaiból vagy beállításaiból vesz, például a `Properties.Resources.logo` erőforrást. A projektet nem kell előbb összeállítani. Kép választásához jelöljön ki egy vezérlőt, például egy `PictureBox` elemet, és kattintson a Tulajdonságok panelen az `Image` melletti **...** gombra. A menü a projekt erőforrásainak képeit sorolja fel. A **Fájlból** parancs egy másik képet tesz az űrlap erőforrásaiba, a **(nincs)** pedig eltávolítja a képet. Ha a projektben nincsenek képek, a gomb azonnal a fájlmegnyitó párbeszédpanelt nyitja meg. Egy képet és egy szöveget próbáltam ki C#-projektben, a 6.0.0 egyik tesztverziójában, macOS-en, az IDE automatizálásán keresztül. A beállításokat, a **Fájlból** parancsot és a Visual Basicet nem próbáltam ki.

![Egy űrlap egy kijelölt új gombbal és annak tulajdonságaival](../../manual/images/designer-properties.png)

**Áthelyezés, másolás és beillesztés.**

- Dobjon egy vezérlőt bármely tárolóba, például egy `TableLayoutPanel` cellájába vagy egy `SplitContainer` paneljébe, vagy húzza egyik tárolóból a másikba. A tervező megjelöli az egér alatti helyet.
- A beillesztett vezérlő megtartja a méretét, a lemásolt tároló pedig megtartja a tartalmát. Másik űrlapra is beillesztheti.
- A **Beillesztés** a kijelölt tárolóba teszi a másolatot.

**Beállítások, formátumok és maszkok.** A Tulajdonságok panel **(ApplicationSettings)** sora a projekt egy beállításához köt egy tulajdonságot. Egy lista `FormatString` és egy `MaskedTextBox` `Mask` sorának van egy gombja, amely a szokásos lehetőségeket kínáló párbeszédpanelt nyit meg.

**Kézzel módosított kód.** A tervező módosíthatja vagy eltávolíthatja az `InitializeComponent` metódus olyan kódját, amelyet tervező nem ír, például egy `#if` utasítást vagy egy ciklust. Az állapotsora megnevezi az első ilyen sort. A saját kódot tartsa a konstruktorban, az `InitializeComponent` hívása után, vagy egy másik metódusban.

Ezeket a 6.0.0 egyik tesztverziójában, macOS-en, egy C#-űrlappal próbáltam ki az IDE automatizálásán keresztül: egy gombot egy `Panel` elemben és egy jelölőnégyzetet egy `FlowLayoutPanel` elemben, egy gombbal együtt másik tárolóba másolt panelt, a két párbeszédpanelt és az `#if` miatti figyelmeztetést. Az egérrel való húzást, a többi tárolót, a másik űrlapra való beillesztést és az **(ApplicationSettings)** sort nem próbáltam ki.

**Külső módosítások.** A 6.0.1-es verziótól, ha egy másik program módosítja az űrlapot, a terv azonnal megmutatja a változást. Amíg a kódban szintaktikai hiba van, az utolsó kép halványítva megmarad, és az állapotsor megnevezi a fájlt és a sort. A terv visszatér, amikor a kód helyes.

### .NET Frameworkhöz készült űrlapok {#net-framework-forms}

A .NET nagyobb alapértelmezett betűtípust használ, mint a .NET Framework. Egy program ezért a régebbi űrlapot nagyobbnak mutatja, mint amit a kódja mond, és a tervező is ebben a méretben mutatja. A kódban látható: az `AutoScaleDimensions` értéke `6, 13` a `7, 15` helyett.

- Az űrlap megnyitása nem módosítja a fájlt.
- Az első módosítása kiírja az egész űrlap új méreteit és pozícióit, és ezt az állapotsor jelzi. Minden ilyen űrlapnál számítson egy nagy eltérésre. Egyetlen **Visszavonás** mindent visszavon.
- Az alábbi űrlapok megtartják a számaikat: a honosítható űrlapok, a másik űrlapból származtatottak, a saját betűtípussal rendelkezők, valamint a .NET Frameworkhöz készült vagy `ApplicationDefaultFont` beállítású projektek minden űrlapja.

Ez a program kódjából és tesztjeiből származik. Az IDE-ben nem próbáltam ki.

### Dupla kattintás egy vezérlőn {#double-click}

A tervben egy vezérlőre való dupla kattintás elkészíti vagy megkeresi az alapértelmezett eseménye kezelőjét, és megnyitja a kódot. Űrlapon ez az űrlap alatti összetevőknél is működik, például egy `Timer` `Tick` eseményénél.

WPF-ablakban egy gomb a `Click`, egy listamező a `SelectionChanged` eseményt kapja. A `TextBlock`, a `Label`, a `TextBox` és a menüelem szövege ehelyett helyben szerkeszthető. Egy gomb szövegét a Tulajdonságok panelen módosíthatja.

Ez a tervezők forráskódjából származik. Egérrel nem próbáltam ki.

### Mit próbáltunk ki {#what-was-tried}

Mindkét tervezőben a húzást és a kijelölő kattintást valódi mutatóbevitellel végeztük. A tulajdonság módosítását és az eseményt az IDE automatizálási műveletein keresztül futtattuk, nem egérrel a Tulajdonságok panelen.

## Ha a tervezőnézet üres {#if-the-design-view-is-empty}

Előbb állítsa össze a megoldást. A tervező az összeállítás által készített programot tölti be, ezért a sosem összeállított projektnek nincs mit mutatnia.
