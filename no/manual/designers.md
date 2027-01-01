# Visuelle designere

En designer viser et vindu eller et skjema slik det ser ut, ved siden av koden. OpenDevelop har en for XAML-filer i WPF-programmer og en for Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Ditt første WPF-program](walkthroughs/first-wpf-program.md), [Vis data i et WPF-vindu](walkthroughs/wpf-data-and-styles.md), [Ditt første Windows Forms-program](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Designvisningen {#the-design-view}

Når du åpner en `.xaml`-fil, eller hovedfilen til et skjema, viser redigeringsprogrammet to deler: designen over og koden under. Fanene under designen bytter mellom de to visningene. En linje over fanene sier hvilken designer som har tegnet bildet, for eksempel «Rendered by OpenAvalon design host».

![Designvisningen av et vindu, med XAML-koden under](../../manual/images/designer.png)

Verktøylinjen over designen har zoomen for bildet. Velg **Egenskaper** på **Vis**-menyen for å se egenskapene til det merkede elementet. **Vis > Disposisjon** viser elementene som et tre.

### Gi den ene delen mer plass {#split-bar}

Linjen med fanene ligger mellom designen og koden. Dra i den for å gjøre en av de to delene større. Knappene på den bytter om de to delene, flytter den andre til et eget vindu, setter dem side om side eller over hverandre og legger den andre bort. Jeg har ikke prøvd dette ennå.

### Skrive XAML ved siden av designen {#live-design}

Designen til et WPF-vindu følger XAML-koden du skriver under den, omtrent et halvt sekund etter siste tastetrykk. En endring i designen vises i XAML-koden med en gang. En åpen design viser også endrede kontroller etter en bygging.

Så lenge XAML-koden har en feil, blir den siste fullstendige designen stående, og statuslinjen sier hva som er galt. Du kan ikke endre noe i designen før XAML-koden er riktig igjen. Filen beholder det du har skrevet.

Jeg har ikke prøvd dette ennå.

::: warning Oppdater fra 6.0.0
I 6.0.0 kan tekst du skriver etter et klikk på fanen **Design**, mangle i den lagrede filen. Versjon 6.0.1 retter dette. Se [Oppdateringer](installation.md#updates).
:::

## WPF-programmer {#wpf-programs}

På Windows tegnes et program som bruker Microsoft WPF, av Microsofts egen designvert. På macOS og Linux finnes ikke den verten, så designvisningen sier at prosjektet bruker Microsoft WPF, som bare kjører på Windows. Et program som bruker OpenAvalon, tegnes på alle systemer. Se [Flytte et WPF- eller Windows Forms-program](../ui-framework/migrating.md) og [Ditt første OpenAvalon-program](../ui-framework/first-program.md).

## Windows Forms-programmer {#windows-forms-programs}

Et skjema tegnes av designverten til OpenAvalon. Fanene er **Design** og **Kildekode**. Se [Flytte et WPF- eller Windows Forms-program](../ui-framework/migrating.md#windows-forms) for et skjema laget for Microsofts Windows Forms.

## Redigere et vindu eller et skjema {#edit-a-window-or-a-form}

OpenDevelop er selv et OpenAvalon-program, og OpenAvalon er designeren som virker på alle systemer. Disse trinnene ble prøvd med et OpenAvalon-vindu; forskjellene for Windows Forms følger etterpå. Designerne til Microsoft WPF og Microsoft Windows Forms, som bare finnes på Windows, ble ikke prøvd.

1. Vis panelet **Verktøykasse**. Det lister opp kontrollene du kan legge til, i gruppene fra Visual Studio: **Vanlige WPF-kontroller** og **Alle WPF-kontroller** for et WPF-vindu. Kontrollene fra ditt eget prosjekt og referansene i det kommer først. Rull i listen, eller skriv i boksen øverst for å begrense den.
2. Dra en kontroll fra panelet til designen. Designeren legger til et element i XAML-koden og merker det. Det finnes [andre måter](#place-a-control).
3. Klikk på et element i designen for å merke det, eller velg det i **Vis > Disposisjon**. Panelet **Egenskaper** viser egenskapene. Endre en, for eksempel `Content` for en knapp, så endres XAML-koden med den. Et klikk på tittellinjen til det tegnede vinduet merker selve vinduet, og et klikk ved siden av designen merker ingenting.
4. Trykk på lynknappen i panelet Egenskaper for å liste opp hendelsene til elementet. Dobbeltklikk på navnet `Click`, så legger designeren til `Click="Button_Click"` i XAML-koden og en tom `Button_Click`-metode i `MainWindow.xaml.cs` og åpner metoden. For å velge [navnet selv](#event-names) skriver du det ved siden av hendelsen og trykker på Enter.
5. Lagre filen. Endringene står i kildefilene, så du kan lese dem på fanen **XAML**.

Fra OpenDevelop 6.0.2 viser en side av det valgte elementet som ikke er forankret, i grått avstanden til kanten av beholderen eller Grid-cellen.

![Panelet Verktøykasse ved siden av et OpenAvalon-vindu](../../manual/images/designer-tools.png)

En ny kontroll har en størrelse som passer typen: En knapp er 75 bred og 23 høy, angitt i XAML-koden. En etikett eller en avmerkingsboks har ingen størrelse der og er så stor som teksten. Jeg prøvde dette i en testversjon av 6.0.0 på macOS, også med en tekstboks og en listeboks, gjennom automatiseringen i IDE-en.

<a id="place-a-control"></a>**Andre måter å legge til en kontroll på.** Merk kontrollen i panelet Verktøykasse, og klikk så i designen for å plassere den med vanlig størrelse, eller tegn rektangelet med musen. Esc avbryter valget. Et dobbeltklikk eller Enter i panelet Verktøykasse legger den til i den merkede beholderen. Alt dette virker for et skjema også. Jeg har ikke prøvd det ennå.

**Enklere verdier i panelet Egenskaper.** Dette gjelder WPF-vinduer. Jeg prøvde det på en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i IDE-en.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` og egenskaper som også kan være tomme, for eksempel `IsChecked` for en avmerkingsboks, har en rullegardinliste med de kjente verdiene. Du kan fortsatt skrive en verdi, for eksempel `450` for en skriftvekt. `TextDecorations` kunne ikke redigeres før.
- `FontFamily` lister opp de installerte skriftene, hver skrevet med sine egne bokstaver. Oppføringene for `TextDecorations` viser strekene sine.
- `RowDefinitions` og `ColumnDefinitions` for en `Grid` viser størrelsene som tekst, for eksempel `40, *, Auto`, og du kan skrive der. Knappen ved siden av åpner én linje for hver rad eller kolonne, med nummeret, enheten og størrelsen nå, og knapper for å sette inn og slette. Når du setter inn eller sletter en rad eller kolonne, blir kontrollene i de andre stående der de var. Ett **Angre** tar tilbake én endring. Når en størrelse er bundet til data, eller alle størrelser er skrevet i ett attributt som `RowDefinitions="40,*"`, kan du bare endre dem i XAML-koden. Jeg prøvde ikke disse to tilfellene. Dette redigeringsfeltet ble bare kontrollert på macOS.

**Rediger-menyen.** **Klipp ut**, **Kopier**, **Lim inn**, **Slett**, **Angre** og **Gjør om** virker i designen også, fra menyen og med tastene. Fra 6.0.1 virker de også rett etter et klikk på fanen **Design** og fra panelet **Disposisjon**. Shift+klikk eller Ctrl+klikk legger et element til i utvalget eller tar det ut.

### Navngi en hendelsesbehandler selv {#event-names}

Et navn du skriver ved siden av en hendelse i panelet Egenskaper, får også sin metode.

- Trykk på Enter, så legger designeren til metoden. Du blir i panelet. Hvis klassen allerede har en metode med dette navnet, bruker designeren den.
- Et navn som en metode ikke kan ha, for eksempel `class`, avvises, og panelet viser det gamle navnet igjen.
- Tøm navnet for å fjerne behandleren fra elementet. Metoden blir stående i koden din.
- Pilen ved siden av navnet lister opp metodene som passer til hendelsen. Velg en for å bruke den. Dette virker i C# og Visual Basic, ikke i F#. F4 åpner listen fra tastaturet.

I et WPF-vindu tar ett **Angre** tilbake navnet og den nye metoden samtidig. Jeg prøvde dette i vinduer med C#, Visual Basic og [F#](vb-fsharp-desktop.md#events-in-an-f-window) og i et C#-skjema. I C# prøvde jeg også navnet til en metode som allerede fantes, og listen i et vindu og i et skjema.

### Flytte og endre størrelse på et rutenett {#raster}

Et element i et WPF-vindu som du flytter eller endrer størrelse på, festes til et rutenett på 8, og rutenettet vises i designen til du slipper. Hvis du valgte noe annet i en eldre versjon, beholdes valget ditt.

Verktøylinjen over designen har en knapp som slår av festingen, en liste med andre bredder og en knapp som skjuler rutenettet mens du drar. En annen knapp slår hjelpelinjene mot andre elementer av og på.

Et skjema festes til å begynne med til linjer ved de andre kontrollene og viser da ikke noe rutenett. For å bruke et rutenett velger du **Juster til rutenett** for **Justeringsmodus** i rutenettalternativene under **Verktøy > Alternativer > Windows Forms-designer**. Jeg prøvde ikke denne innstillingen.

Jeg prøvde å flytte og endre størrelse på en knapp i et WPF-vindu og å endre størrelsen på en i et skjema med de første innstillingene.

### Angi skriften på ett sted {#font-area}

Panelet Egenskaper har familien, størrelsen og stilene for skriften til det merkede elementet samlet på ett sted. For et WPF-element ligger det i kategorien **Tekst**, og for en Windows Forms-kontroll i **Utseende**.

- Velg en familie fra listen, eller skriv navnet.
- Velg eller skriv en størrelse. Et tall alene er i piksler i WPF. For en Windows Forms-kontroll beholder det enheten skriften har, til å begynne med punkter. Du kan også skrive enheten, for eksempel `18pt` eller `20px`. WPF-vinduer lagrer piksler, så `18pt` blir `24`.
- Knapper slår fet, kursiv og understreking av og på. En Windows Forms-kontroll har også en for gjennomstreking.

En tekst som ikke er en størrelse, endrer ingenting. Ett **Angre** tar tilbake én endring. Du kan fortsatt vise de enkelte egenskapene, for eksempel `FontWeight`, for verdier knappene ikke har. Du ser bare de enkelte egenskapene mens du søker i panelet eller sorterer det etter navn.

Jeg prøvde dette med en tekstblokk, en knapp og en etikett, i WPF- og Windows Forms-prosjekter med OpenAvalon, med en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i IDE-en. Utviklerne av OpenDevelop prøvde det på Windows. Jeg prøvde ikke listen over familier eller flere elementer merket samtidig.

### Angi størrelse, plassering og marger på ett sted {#layout-area}

De første linjene i kategorien **Oppsett** angir oppsettet til det merkede elementet, for WPF-elementer og for Windows Forms-kontroller.

| Linje | WPF | Windows Forms |
|---|---|---|
| Størrelse | En boks for bredden og en for høyden. En tom boks betyr `Auto` | Én boks med bredden og høyden |
| Plassering | | `Location`, én boks med X og Y |
| Justering | Fire knapper for hver av `HorizontalAlignment` og `VerticalAlignment`. Klikk på den aktive for å gå tilbake til standarden | |
| `Margin`, `Padding` | Én boks med hele verdien: venstre, topp, høyre, bunn | Det samme |

- Trykk på Enter eller forlat linjen for å angi en verdi. Esc henter tilbake den gamle. Tallene på en linje angis sammen.
- For å angi alle fire sidene på en gang skriver du dem i boksen, for eksempel `8,4` for venstre og høyre og deretter topp og bunn.
- Knappen ved siden av en verdi med flere tall folder ut en boks for hver side. Jeg har ikke prøvd dette.
- Windows Forms tar bare heltall her. Det som ikke er et tall, endrer ingenting.
- Merket i enden av en linje viser at elementet selv angir verdien. Klikk på det for å gå tilbake til standarden.
- Knappen **...** i den første linjen viser også de enkelte egenskapene.

Boksene for bredde, høyde eller skriftstørrelse i et WPF-vindu har piler og tar et ord eller en enhet, for eksempel `Auto` eller `2in`. En gal verdi får en rød ramme med begrunnelsen mens du skriver. Jeg har ikke prøvd dette ennå.

`BorderThickness` og `CornerRadius` i et WPF-vindu har den samme boksen i sine egne rader. Hjørnene går med klokken fra øverst til venstre. En verdi som ikke er fire tall, for eksempel en binding, vises som tekst.

### Velge farger og pensler {#brush-area}

Klikk på fargen til en egenskap som `Background` eller `BackColor` i panelet Egenskaper. Et redigeringsfelt åpnes under raden, og hver endring vises i designen med en gang. Klikk på fargen igjen, eller på krysset, for å lukke det.

For et WPF-element har redigeringsfeltet disse fanene:

- **Ingen pensel** fjerner penselen.
- **Heldekkende farge** har et felt du kan velge fra, og bokser for tallene i fargen.
- **Fargeovergang** har en stolpe med fargene i overgangen og en liten peker under stolpen for hver farge. Klikk på stolpen for å legge til en farge. Dra pekeren for å flytte den, eller dra pekeren ned og slipp for å fjerne fargen. Velg **Lineær** eller **Radial** over stolpen. Knappene ved siden av snur overgangen eller går til fargen foran eller etter.
- **Bilde** fyller egenskapen med et bilde.
- **Ressurser** har penslene i ressursene til vinduet og systemfargene.

En Windows Forms-kontroll har bare **Heldekkende farge** og **Ressurser**. Den andre lister opp fargene med et navn, for eksempel `Highlight`.

I en boks tar Esc tilbake det du skrev, og etter Enter blir du i boksen.

Mens du søker i panelet, åpnes redigeringsfeltet fortsatt under raden. Mens du sorterer panelet etter navn, åpnes det i et eget vindu. I begge tilfellene er linjene for oppsett enkeltegenskaper igjen.

Ett **Angre** tar tilbake én endring i begge redigeringsfeltene. Jeg prøvde linjene for oppsett, en tidligere utforming av boksene for de fire sidene, heldekkende farge og fargeovergang med en knapp og en ramme i WPF, og linjene for oppsett og en farge med en knapp i Windows Forms. Dette var i prosjekter med OpenAvalon, med en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i IDE-en. Jeg prøvde ikke bildet, draing i stolpen for fargeovergangen eller flere elementer merket samtidig.

### Vise eksempelverdier i et WPF-vindu {#design-data}

Tekst som kommer fra en databinding, er tom i designen fordi programmet ikke kjører. Designeren viser verdiene du skriver med prefikset `d:`. Programmet ignorerer dem.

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

- `d:DataContext` med `d:DesignInstance` gir bindingene et objekt. Med `IsDesignTimeCreatable=True` oppretter designeren en `Person` og viser verdiene. Uten den forblir de bundne tekstene tomme.
- `d:` foran en annen egenskap, for eksempel `d:Text`, angir verdien bare i designen.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` fyller en liste med oppdiktede elementer. De passer til bindingene i elementmalen eller i kolonnene.
- Et element som `<d:Button>` finnes bare i designen.

En `ListBox`, `ListView` eller `DataGrid` som du drar fra panelet Verktøykasse, får eksempeldata med en gang. For å slå det av fjerner du merket for **Vis eksempeldata i nye lister** i **Verktøy > Alternativer > Tekstredigeringsprogram > WPF-editor**.

### Endre vanlige egenskaper ved elementet {#suggested-actions}

Et merket element i et WPF-vindu har en lyspære ved siden av. Klikk på den, eller trykk på Ctrl+. (punktumtasten).

- **Vanlige egenskaper** har egenskapene du endrer oftest, for eksempel `Text`, `FontSize` og `Margin`. For en liste slår `ShowSampleData` eksempeldataene av og på.
- **Binding** binder en egenskap til data. Velg egenskapen, skriv banen, for eksempel `Name`, og velg **Bind**. **Fjern** sletter bindingen.

Jeg prøvde eksempelverdiene og lyspæren i et OpenAvalon-vindu, i et utviklingsbygg på macOS med Apple silicon, gjennom automatiseringen i IDE-en, ikke med musen eller tastaturet.

### Flytte en verdi til en ressurs {#convert-to-resource}

Du kan gjøre en verdi i et element om til en ressurs for siden, og så bruke den for andre elementer også.

1. Merk elementet, for eksempel en knapp med rød `Background`.
2. Høyreklikk på navnet til egenskapen i panelet Egenskaper og velg **Konverter til ny ressurs**.
3. Skriv et navn, for eksempel `Accent`.

Designeren flytter verdien til ressursene i vinduet og refererer til den:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Kommandoen finnes bare når elementet selv angir egenskapen, og ikke for en binding eller en verdi som allerede er en ressurs. Navnet må være nytt. Ressursen havner i filen du redigerer, ikke i `App.xaml`.

### Endre malen til en kontroll {#copy-template}

En mal sier hvordan en kontroll tegnes. Du kan starte fra den kontrollen har nå: Høyreklikk på kontrollen i designen og velg **Rediger mal > Rediger en kopi**. Designeren skriver malen til ressursene i vinduet, med penslene og stilene den bruker, og setter `Template` for kontrollen. Endre den så i XAML-koden.

Dette legger til mange linjer: En knapp får ni pensler og én mal. Navnene har et nummer, for eksempel `ButtonTemplate1`. Designeren avviser maler som kommer fra `App.xaml`, fra en annen ressursfil eller fra et kontrollbibliotek.

Ett **Angre** tar tilbake begge kommandoene. Jeg prøvde begge i et OpenAvalon-vindu, med en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i IDE-en. Malene var for en knapp, en avmerkingsboks, en redigerbar kombinasjonsboks og en glidebryter, og programmet kunne fortsatt bygges. Jeg prøvde ikke Microsoft WPF, og ikke tilfellene der designeren avviser en mal.

### Windows Forms {#windows-forms}

Trinnene er de samme for et skjema. For et skjema har panelet Verktøykasse gruppene Visual Studio har for Windows Forms, for eksempel **Vanlige kontroller** og **Beholdere**. Når du slipper en kontroll fra et annet prosjekt i løsningen, legger designeren til prosjektreferansen. Jeg har ikke prøvd det. En knapp du slipper, blir et felt `button1` og kode som oppretter den. En endret `Text` blir en linje `button1.Text = "Clear";`, og en hendelse blir en linje som `button1.Click += ClearClicked;`. Disse linjene står i `.Designer.cs`-filen til skjemaet. I Visual Basic får metoden `Handles Button1.Click` i stedet for en slik linje; det har jeg heller ikke prøvd. En endring berører bare sine egne setninger i `InitializeComponent`, og de står i den rekkefølgen Visual Studio skriver dem. Jeg har ikke sammenlignet resultatet med Visual Studio.

En `Font` i panelet Egenskaper åpnes til listen over installerte skrifter, størrelsen og stilene, som [alltid er synlige](#font-area). Når et skjema navngir en skrift som ikke er installert på datamaskinen, beholder designeren navnet. Jeg prøvde ikke dette.

Du kan redigere egenskapene som en `ToolTip` eller en `ErrorProvider` gir de andre kontrollene. Merk en kontroll, så viser panelet Egenskaper dem med navnet på komponenten, for eksempel **ToolTip on toolTip1**. En tom tekst fjerner verktøytipset. Jeg prøvde det for en knapp i et C#-prosjekt, i et utviklingsbygg på macOS med Apple silicon, gjennom automatiseringen i IDE-en. Utviklerne av OpenDevelop sier at det også virker i Visual Basic-prosjekter.

**Bilder og tekster fra prosjektet.** Designeren viser et bilde, en tekst eller en innstilling som skjemaet henter fra ressursene eller innstillingene i prosjektet, for eksempel `Properties.Resources.logo`. Du trenger ikke å bygge prosjektet først. For å velge et bilde merker du en kontroll som en `PictureBox` og klikker på **...** ved siden av `Image` i panelet Egenskaper. Menyen lister opp bildene i ressursene til prosjektet. **From file...** legger et annet bilde inn i ressursene til skjemaet, og **(none)** fjerner bildet. Hvis prosjektet ikke har noen bilder, åpner knappen fildialogboksen med en gang. Jeg prøvde et bilde og en tekst i et C#-prosjekt, i en testversjon av 6.0.0 på macOS, gjennom automatiseringen i IDE-en. Jeg prøvde ikke innstillinger, **From file...** eller Visual Basic.

![Et skjema med en ny knapp merket, og egenskapene til den](../../manual/images/designer-properties.png)

**Flytte, kopiere og lime inn.**

- Slipp en kontroll i en hvilken som helst beholder, for eksempel en celle i et `TableLayoutPanel` eller et panel i en `SplitContainer`, eller dra den fra én beholder til en annen. Designeren markerer stedet under musen.
- En innlimt kontroll beholder størrelsen, og en kopiert beholder beholder innholdet. Du kan også lime inn i et annet skjema.
- **Lim inn** setter kopien inn i beholderen du har merket.

**Innstillinger, formater og masker.** Raden **(ApplicationSettings)** i panelet Egenskaper binder en egenskap til en innstilling i prosjektet. Radene `FormatString` for en liste og `Mask` for en `MaskedTextBox` har en knapp som åpner en dialogboks med de vanlige valgene.

**Kode du har endret for hånd.** Designeren kan endre eller fjerne kode i `InitializeComponent` som ingen designer skriver, for eksempel `#if` eller en løkke. Statuslinjen navngir den første slike linjen. Ha din egen kode i konstruktøren, etter kallet av `InitializeComponent`, eller i en annen metode.

Jeg prøvde disse i en testversjon av 6.0.0 på macOS med et C#-skjema, gjennom automatiseringen i IDE-en: en knapp i et `Panel` og en avmerkingsboks i et `FlowLayoutPanel`, et kopiert panel med knappen i en annen beholder, de to dialogboksene og advarselen for en `#if`. Jeg prøvde ikke å dra med musen, de andre beholderne, innliming i et annet skjema eller **(ApplicationSettings)**.

**Endringer utenfra.** Fra 6.0.1 viser designen endringen med en gang når et annet program endrer skjemaet. Så lenge koden har en syntaksfeil, blir det siste bildet stående nedtonet, og statuslinjen oppgir filen og linjen. Designen kommer tilbake når koden er riktig.

### Skjemaer laget for .NET Framework {#net-framework-forms}

.NET bruker en større standardskrift enn .NET Framework. Et program viser derfor et eldre skjema større enn koden sier, og designeren viser det også i den størrelsen. Du ser det i koden: `AutoScaleDimensions` er `6, 13` i stedet for `7, 15`.

- Å åpne skjemaet endrer ikke filen.
- Den første endringen din skriver de nye størrelsene og plasseringene for hele skjemaet, og statuslinjen sier det. Regn med en stor diff for hvert slikt skjema. Ett **Angre** tar tilbake alt.
- Disse skjemaene beholder tallene sine: lokaliserbare skjemaer, skjemaer avledet av et annet skjema, skjemaer med en egen skrift og alle skjemaer i et prosjekt for .NET Framework eller med `ApplicationDefaultFont`.

Dette kommer fra programkoden og testene. Jeg har ikke prøvd det i IDE-en.

### Dobbeltklikke på en kontroll {#double-click}

Et dobbeltklikk på en kontroll i designen lager behandleren for standardhendelsen, eller finner den, og åpner koden. I et skjema virker dette også for en komponent under skjemaet, for eksempel hendelsen `Tick` for en `Timer`.

I et WPF-vindu får en knapp `Click`, en listeboks `SelectionChanged`. Teksten i en `TextBlock`, en `Label`, en `TextBox` og et menyelement redigeres i stedet på stedet. Endre teksten til en knapp i panelet Egenskaper.

Dette kommer fra kildekoden til designerne. Jeg prøvde det ikke med musen.

### Hva som ble prøvd {#what-was-tried}

I begge designerne ble draingen og klikket som merker, gjort med virkelige pekerinndata. Endringen av egenskapen og hendelsen ble kjørt gjennom automatiseringshandlingene i IDE-en, ikke med musen i panelet Egenskaper.

## Hvis designvisningen er tom {#if-the-design-view-is-empty}

Bygg løsningen først. Designeren laster inn programmet byggingen har laget, så et prosjekt som aldri har vært bygget, har ingenting å vise.
