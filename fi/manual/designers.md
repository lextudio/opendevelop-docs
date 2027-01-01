# Visuaaliset suunnittelijat

Suunnittelija näyttää ikkunan tai lomakkeen sellaisena kuin se näyttää, koodinsa vieressä. OpenDevelopissa on yksi WPF-ohjelmien XAML-tiedostoille ja yksi Windows Formsille.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen WPF-ohjelmasi](walkthroughs/first-wpf-program.md), [Näytä tietoja WPF-ikkunassa](walkthroughs/wpf-data-and-styles.md), [Ensimmäinen Windows Forms -ohjelmasi](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Suunnittelunäkymä {#the-design-view}

Kun avaat `.xaml`-tiedoston tai lomakkeen päätiedoston, editori näyttää kaksi osaa: suunnittelunäkymän ylhäällä ja koodin alhaalla. Suunnittelunäkymän alla olevat välilehdet vaihtavat näkymien välillä. Välilehtien yläpuolella oleva rivi kertoo, mikä suunnittelija piirsi kuvan, esimerkiksi "Rendered by OpenAvalon design host".

![Ikkunan suunnittelunäkymä, XAML alapuolella](../../manual/images/designer.png)

Suunnittelunäkymän yläpuolisella työkalurivillä on kuvan zoomaus. Valitse **Näytä**-valikosta **Ominaisuudet** nähdäksesi valitun elementin ominaisuudet. **Näytä > Jäsennys** näyttää elementit puuna.

### Anna yhdelle osalle lisää tilaa {#split-bar}

Välilehtien palkki on suunnittelunäkymän ja koodin välissä. Vedä sitä, jos haluat suurentaa jompaakumpaa osaa. Sen painikkeet vaihtavat osien paikkaa, siirtävät toisen omaan ikkunaansa, asettavat ne vierekkäin tai päällekkäin ja taittavat toisen piiloon. En ole vielä kokeillut tätä.

### Kirjoita XAML:ää suunnittelunäkymän viereen {#live-design}

WPF-ikkunan suunnittelunäkymä seuraa alapuolella kirjoittamaasi XAML:ää noin puoli sekuntia viimeisen näppäilyn jälkeen. Muutos suunnittelunäkymässä näkyy XAML:ssa heti. Avoin suunnittelunäkymä näyttää myös muuttuneet ohjausobjektit koonnin jälkeen.

Kun XAML:ssa on virhe, viimeisin ehjä suunnittelunäkymä säilyy, ja tilarivi kertoo, mikä on vialla. Suunnittelunäkymässä ei voi muuttaa mitään ennen kuin XAML on taas kunnossa. Tiedosto säilyttää kirjoittamasi.

En ole vielä kokeillut tätä.

::: warning Päivitä versiosta 6.0.0
Versiossa 6.0.0 teksti, jonka kirjoitat napsautettuasi **Suunnittelu**-välilehteä, voi puuttua tallennetusta tiedostosta. Versio 6.0.1 korjaa tämän. Katso [Päivitykset](installation.md#updates).
:::

## WPF-ohjelmat {#wpf-programs}

Windowsissa Microsoftin WPF:ää käyttävän ohjelman piirtää Microsoftin oma suunnitteluisäntä. macOS:ssä ja Linuxissa sitä isäntää ei ole, joten suunnittelunäkymä ilmoittaa, että projekti käyttää Microsoftin WPF:ää, joka toimii vain Windowsissa. OpenAvalonia käyttävä ohjelma piirretään jokaisessa järjestelmässä. Katso [WPF- tai Windows Forms -ohjelman siirtäminen](../ui-framework/migrating.md) ja [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md).

## Windows Forms -ohjelmat {#windows-forms-programs}

Lomakkeen piirtää OpenAvalonin suunnitteluisäntä. Välilehdet ovat **Suunnittelu** ja **Lähde**. Microsoftin Windows Formsille tehdystä lomakkeesta kerrotaan sivulla [WPF- tai Windows Forms -ohjelman siirtäminen](../ui-framework/migrating.md#windows-forms).

## Muokkaa ikkunaa tai lomaketta {#edit-a-window-or-a-form}

OpenDevelop on itsekin OpenAvalon-ohjelma, ja OpenAvalon on suunnittelija, joka toimii jokaisessa järjestelmässä. Näitä vaiheita kokeiltiin OpenAvalon-ikkunalla; Windows Formsin erot kuvataan jäljempänä. Microsoftin WPF:n ja Microsoftin Windows Formsin suunnittelijoita, jotka ovat vain Windowsissa, ei kokeiltu.

1. Näytä **Työkalupakki**-paneeli. Se luettelee lisättävät ohjausobjektit Visual Studion ryhmissä: WPF-ikkunalle **Yleiset WPF-ohjausobjektit** ja **Kaikki WPF-ohjausobjektit**. Oman projektisi ja sen viittausten ohjausobjektit tulevat ensin. Vieritä luetteloa tai rajaa sitä kirjoittamalla yläosan ruutuun.
2. Vedä ohjausobjekti paneelista suunnittelunäkymään. Suunnittelija lisää elementin XAML:ään ja valitsee sen. On myös [muita tapoja](#place-a-control).
3. Valitse elementti napsauttamalla sitä suunnittelunäkymässä tai valitse se kohdassa **Näytä > Jäsennys**. **Ominaisuudet**-paneeli näyttää sen ominaisuudet. Muuta jokin, kuten painikkeen `Content`, niin XAML muuttuu sen mukana. Piirretyn ikkunan otsikkorivin napsautus valitsee itse ikkunan, ja suunnittelunäkymän vieressä napsauttaminen ei valitse mitään.
4. Näytä elementin tapahtumat painamalla Ominaisuudet-paneelin salamapainiketta. Kaksoisnapsauta nimeä `Click`, niin suunnittelija lisää `Click="Button_Click"` XAML:ään ja tyhjän `Button_Click`-metodin tiedostoon `MainWindow.xaml.cs` ja avaa metodin. Jos haluat valita [nimen itse](#event-names), kirjoita se tapahtuman viereen ja paina Enter.
5. Tallenna tiedosto. Muutokset ovat lähdetiedostoissa, joten voit lukea ne **XAML**-välilehdellä.

OpenDevelop 6.0.2:sta alkaen valitun elementin ankkuroimaton sivu näyttää harmaana etäisyytensä säiliön tai Grid-solun reunaan.

![Työkalupakki-paneeli OpenAvalon-ikkunan vieressä](../../manual/images/designer-tools.png)

Uudella ohjausobjektilla on tyyppiinsä sopiva koko: painike on XAML:ssa asetettu 75 leveäksi ja 23 korkeaksi. Otsikolla tai valintaruudulla ei ole siellä kokoa, ja se on tekstinsä kokoinen. Kokeilin tätä version 6.0.0 testiversiolla macOS:ssä, myös tekstiruudulla ja luetteloruudulla, IDE:n automaation kautta.

<a id="place-a-control"></a>**Muita tapoja lisätä ohjausobjekti.** Valitse ohjausobjekti Työkalupakki-paneelista ja napsauta sitten suunnittelunäkymää sijoittaaksesi sen tavallisen kokoisena, tai piirrä sen suorakulmio hiirellä. Esc peruu valinnan. Kaksoisnapsautus tai Enter Työkalupakki-paneelissa lisää sen valittuun säilöön. Kaikki tämä toimii myös lomakkeessa. En ole vielä kokeillut sitä.

**Helpompia arvoja Ominaisuudet-paneelissa.** Tämä koskee WPF-ikkunoita. Kokeilin sitä version 6.0.0 testiversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta.

- Ominaisuuksilla `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` ja ominaisuuksilla, jotka voivat olla myös tyhjiä, kuten valintaruudun `IsChecked`, on avattava luettelo tunnetuista arvoista. Arvon voi yhä kirjoittaa, esimerkiksi `450` painoksi. `TextDecorations`-ominaisuutta ei aiemmin voinut muokata.
- `FontFamily` luettelee asennetut fontit, kukin omilla kirjaimillaan kirjoitettuna. `TextDecorations`-kohdat näyttävät viivansa.
- `Grid`-elementin `RowDefinitions` ja `ColumnDefinitions` näyttävät koot tekstinä, kuten `40, *, Auto`, ja sinne voi kirjoittaa. Viereinen painike avaa yhden rivin kutakin riviä tai saraketta kohden, jossa on sen numero, yksikkö ja nykyinen koko sekä lisäys- ja poistopainikkeet. Kun lisäät tai poistat rivin tai sarakkeen, muissa olevat ohjausobjektit pysyvät paikallaan. Yksi **Kumoa** peruuttaa yhden muutoksen. Kun koko on sidottu dataan tai kaikki koot on kirjoitettu yhteen määritteeseen, kuten `RowDefinitions="40,*"`, niitä voi muuttaa vain XAML:ssa. En kokeillut näitä kahta tapausta. Tätä editoria tarkistettiin vain macOS:ssä.

**Muokkaa-valikko.** **Leikkaa**, **Kopioi**, **Liitä**, **Poista**, **Kumoa** ja **Tee uudelleen** toimivat myös suunnittelunäkymässä, valikosta ja näppäimillään. Versiosta 6.0.1 alkaen ne toimivat myös heti **Suunnittelu**-välilehden napsauttamisen jälkeen sekä **Jäsennys**-paneelista. Shift+napsautus tai Ctrl+napsautus lisää elementin valintaan tai poistaa sen siitä.

### Nimeä tapahtumankäsittelijä itse {#event-names}

Myös Ominaisuudet-paneelissa tapahtuman viereen kirjoittamasi nimi saa metodinsa.

- Paina Enter, niin suunnittelija lisää metodin. Pysyt paneelissa. Jos luokassa on jo tämänniminen metodi, suunnittelija käyttää sitä.
- Nimi, jota metodilla ei voi olla, kuten `class`, hylätään, ja paneeli näyttää taas vanhan nimen.
- Poista käsittelijä elementistä tyhjentämällä nimi. Metodi jää koodiisi.
- Nimen vieressä oleva nuoli luettelee tapahtumaan sopivat metodit. Ota jokin käyttöön valitsemalla se. Tämä toimii C#:ssa ja Visual Basicissa, ei F#:ssa. F4 avaa luettelon näppäimistöltä.

WPF-ikkunassa yksi **Kumoa** peruuttaa sekä nimen että uuden metodin kerralla. Kokeilin tätä C#-, Visual Basic- ja [F#-ikkunoissa](vb-fsharp-desktop.md#events-in-an-f-window) sekä C#-lomakkeessa. C#:ssa kokeilin myös jo olemassa olevan metodin nimeä sekä luetteloa ikkunassa ja lomakkeessa.

### Siirrä ja muuta kokoa ruudukossa {#raster}

WPF-ikkunan elementti, jota siirrät tai jonka kokoa muutat, kohdistuu 8 yksikön ruudukkoon, ja ruudukko näkyy suunnittelunäkymässä, kunnes päästät irti. Jos valitsit vanhemmassa versiossa jotakin muuta, valintasi säilyy.

Suunnittelunäkymän yläpuolisella työkalurivillä on painike, joka poistaa kohdistuksen käytöstä, luettelo muista väleistä sekä painike, joka piilottaa ruudukon vetämisen ajaksi. Toinen painike ottaa muihin elementteihin perustuvat apuviivat käyttöön ja pois.

Lomake kohdistuu aluksi muiden ohjausobjektien viivoihin eikä näytä silloin ruudukkoa. Ruudukon saa käyttöön valitsemalla **Tasaustila**-asetukselle **Kohdista ruudukkoon** ruudukkoasetuksissa kohdassa **Työkalut > Asetukset > Windows Forms -suunnittelu**. En kokeillut tätä asetusta.

Kokeilin painikkeen siirtämistä ja koon muuttamista WPF-ikkunassa sekä koon muuttamista lomakkeessa ensimmäisillä asetuksilla.

### Aseta fontti yhdessä paikassa {#font-area}

Ominaisuudet-paneelissa valitun elementin fontin perhe, koko ja tyylit ovat yhdessä paikassa. WPF-elementillä se on luokassa **Teksti** ja Windows Forms -ohjausobjektilla luokassa **Ulkoasu**.

- Valitse perhe luettelosta tai kirjoita sen nimi.
- Valitse tai kirjoita koko. Pelkkä luku tarkoittaa WPF:ssä pikseleitä. Windows Forms -ohjausobjektilla se säilyttää fontin yksikön, aluksi pisteet. Voit kirjoittaa myös yksikön, kuten `18pt` tai `20px`. WPF-ikkunat tallentavat pikseleitä, joten `18pt` muuttuu arvoksi `24`.
- Painikkeet ottavat lihavoinnin, kursivoinnin ja alleviivauksen käyttöön ja pois. Windows Forms -ohjausobjektilla on myös yliviivauspainike.

Teksti, joka ei ole koko, ei muuta mitään. Yksi **Kumoa** peruuttaa yhden muutoksen. Yksittäiset ominaisuudet, kuten `FontWeight`, voi yhä näyttää arvoille, joita painikkeissa ei ole. Vain yksittäiset ominaisuudet näkyvät, kun haet paneelissa tai lajittelet sen nimen mukaan.

Kokeilin tätä tekstilohkolla, painikkeella ja otsikolla OpenAvalonia käyttävissä WPF- ja Windows Forms -projekteissa version 6.0.0 testiversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta. OpenDevelopin kehittäjät kokeilivat sitä Windowsissa. En kokeillut perheiden luetteloa enkä useaa yhtä aikaa valittua elementtiä.

### Aseta koko, sijainti ja reunukset yhdessä paikassa {#layout-area}

Luokan **Asettelu** ensimmäiset rivit asettavat valitun elementin asettelun WPF-elementeille ja Windows Forms -ohjausobjekteille.

| Rivi | WPF | Windows Forms |
|---|---|---|
| Koko | Oma ruutu leveydelle ja korkeudelle. Tyhjä ruutu tarkoittaa `Auto` | Yksi ruutu, jossa on leveys ja korkeus |
| Sijainti | | `Location`, yksi ruutu, jossa on X ja Y |
| Tasaus | Neljä painiketta kummallekin, `HorizontalAlignment` ja `VerticalAlignment`. Palaa oletukseen napsauttamalla aktiivista | |
| `Margin`, `Padding` | Yksi ruutu, jossa on koko arvo: vasen, ylä, oikea, ala | Sama |

- Aseta arvo painamalla Enter tai poistumalla riviltä. Esc palauttaa vanhan arvon. Rivin luvut asetetaan yhdessä.
- Aseta kaikki neljä sivua kerralla kirjoittamalla ne ruutuun, esimerkiksi `8,4` vasemmalle ja oikealle ja sitten ylös ja alas.
- Usean luvun arvon vieressä oleva painike avaa oman ruudun kullekin sivulle. En ole kokeillut tätä.
- Windows Forms hyväksyy tässä vain kokonaislukuja. Se, mikä ei ole luku, ei muuta mitään.
- Rivin lopussa oleva merkki kertoo, että elementti itse asettaa arvon. Palaa oletukseen napsauttamalla sitä.
- Ensimmäisen rivin painike **...** näyttää myös yksittäiset ominaisuudet.

WPF-ikkunan leveyden, korkeuden ja fonttikoon ruuduissa on nuolet, ja ne hyväksyvät sanan tai yksikön, kuten `Auto` tai `2in`. Virheellinen arvo saa punaisen kehyksen ja syyn näkyviin jo kirjoittaessasi. En ole vielä kokeillut tätä.

WPF-ikkunan `BorderThickness`- ja `CornerRadius`-ominaisuuksilla on sama ruutu omilla riveillään. Kulmat kiertävät myötäpäivään vasemmasta yläkulmasta. Arvo, joka ei ole neljä lukua, kuten sidonta, näytetään tekstinä.

### Valitse värit ja siveltimet {#brush-area}

Napsauta Ominaisuudet-paneelissa ominaisuuden, kuten `Background` tai `BackColor`, väriä. Rivin alle avautuu editori, ja jokainen muutos näkyy suunnittelunäkymässä heti. Sulje se napsauttamalla väriä uudelleen tai rastia.

WPF-elementillä editorissa on nämä välilehdet:

- **Ei sivellintä** poistaa siveltimen.
- **Tasainen väri** sisältää kentän värin poimimiseen ja ruudut värin lukuarvoille.
- **Liukuväri** sisältää palkin, jossa on liukuvärin värit, ja palkin alla pienen osoittimen kullekin värille. Lisää väri napsauttamalla palkkia. Siirrä väriä vetämällä sen osoitinta tai poista väri vetämällä osoitin alas ja päästämällä irti. Valitse palkin yläpuolelta **Lineaarinen** tai **Säteittäinen**. Viereiset painikkeet kääntävät liukuvärin tai siirtyvät edelliseen tai seuraavaan väriin.
- **Kuva** täyttää ominaisuuden kuvalla.
- **Resurssit** sisältää ikkunan resurssien siveltimet ja järjestelmän värit.

Windows Forms -ohjausobjektilla on vain **Tasainen väri** ja **Resurssit**. Jälkimmäinen luettelee nimetyt värit, kuten `Highlight`.

Ruudussa Esc peruu kirjoittamasi, ja Enterin jälkeen pysyt ruudussa.

Kun haet paneelissa, editori avautuu silti rivin alle. Kun lajittelet paneelin nimen mukaan, se avautuu omaan ikkunaansa. Kummassakin tapauksessa asettelun rivit ovat taas yksittäisiä ominaisuuksia.

Yksi **Kumoa** peruuttaa kummankin editorin yhden muutoksen. Kokeilin asettelun rivejä, neljän sivun ruutujen aiempaa rakennetta sekä tasaista väriä ja liukuväriä WPF:n painikkeella ja reunuksella sekä asettelun rivejä ja väriä Windows Formsin painikkeella. Tämä tehtiin OpenAvalonia käyttävissä projekteissa version 6.0.0 testiversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta. En kokeillut kuvaa, vetämistä liukuvärin palkissa enkä useaa yhtä aikaa valittua elementtiä.

### Näytä esimerkkiarvoja WPF-ikkunassa {#design-data}

Tietosidonnasta tuleva teksti on suunnittelunäkymässä tyhjä, koska ohjelma ei ole käynnissä. Suunnittelija näyttää arvot, jotka kirjoitat etuliitteellä `d:`. Ohjelma ohittaa ne.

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

- `d:DataContext` yhdessä `d:DesignInstance`-merkinnän kanssa antaa sidonnoille olion. Arvolla `IsDesignTimeCreatable=True` suunnittelija luo `Person`-olion ja näyttää sen arvot. Ilman sitä sidotut tekstit jäävät tyhjiksi.
- `d:` toisen ominaisuuden edessä, kuten `d:Text`, asettaa sen arvon vain suunnittelunäkymässä.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` täyttää luettelon keksityillä kohteilla. Ne sopivat kohdemallin tai sarakkeiden sidontoihin.
- Elementti, kuten `<d:Button>`, on vain suunnittelunäkymässä.

Työkalupakki-paneelista vetämäsi `ListBox`, `ListView` tai `DataGrid` saa heti mallitiedot. Poista toiminto käytöstä tyhjentämällä **Näytä mallitiedot uusissa luetteloissa** kohdassa **Työkalut > Asetukset > Tekstieditori > WPF-editori**.

### Muuta yleisiä ominaisuuksia elementin kohdalla {#suggested-actions}

WPF-ikkunan valitun elementin vieressä on hehkulamppu. Napsauta sitä tai paina Ctrl+. (pistenäppäin).

- **Yleiset ominaisuudet** sisältää useimmin muuttamasi ominaisuudet, kuten `Text`, `FontSize` ja `Margin`. Luettelolle `ShowSampleData` ottaa mallitiedot käyttöön ja pois.
- **Sidonta** sitoo ominaisuuden dataan. Valitse ominaisuus, kirjoita polku, kuten `Name`, ja valitse **Sido**. **Poista** poistaa sidonnan.

Kokeilin esimerkkiarvoja ja hehkulamppua OpenAvalon-ikkunassa kehitysversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta, en hiirellä enkä näppäimistöllä.

### Siirrä arvo resurssiksi {#convert-to-resource}

Voit muuttaa elementin arvon sivun resurssiksi ja käyttää sitä sitten muissakin elementeissä.

1. Valitse elementti, esimerkiksi painike, jolla on punainen `Background`.
2. Napsauta Ominaisuudet-paneelissa ominaisuuden nimeä hiiren kakkospainikkeella ja valitse **Muunna uudeksi resurssiksi...**.
3. Kirjoita nimi, kuten `Accent`.

Suunnittelija siirtää arvon ikkunan resursseihin ja viittaa siihen:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Komento on tarjolla vain, kun elementti itse asettaa ominaisuuden, eikä sidonnalle tai arvolle, joka on jo resurssi. Nimen on oltava uusi. Resurssi menee muokkaamaasi tiedostoon, ei tiedostoon `App.xaml`.

### Muuta ohjausobjektin mallia {#copy-template}

Malli kertoo, miten ohjausobjekti piirretään. Voit aloittaa ohjausobjektin nykyisestä mallista: napsauta ohjausobjektia suunnittelunäkymässä hiiren kakkospainikkeella ja valitse **Muokkaa mallia > Muokkaa kopiota**. Suunnittelija kirjoittaa mallin ikkunan resursseihin sen käyttämine siveltimineen ja tyyleineen ja asettaa ohjausobjektin `Template`-ominaisuuden. Muuta sitä sitten XAML:ssa.

Tämä lisää paljon rivejä: painike saa yhdeksän sivellintä ja yhden mallin. Nimissä on numero, kuten `ButtonTemplate1`. Suunnittelija hylkää mallit, jotka tulevat tiedostosta `App.xaml`, toisesta resurssitiedostosta tai ohjausobjektikirjastosta.

Yksi **Kumoa** peruuttaa kumman tahansa komennon. Kokeilin molempia OpenAvalon-ikkunassa version 6.0.0 testiversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta. Mallit olivat painikkeen, valintaruudun, muokattavan yhdistelmäruudun ja liukusäätimen, ja ohjelma koostui edelleen. En kokeillut Microsoftin WPF:ää enkä tapauksia, joissa suunnittelija hylkää mallin.

### Windows Forms {#windows-forms}

Vaiheet ovat samat lomakkeella. Lomakkeella Työkalupakki-paneelissa ovat ryhmät, jotka Visual Studiossa on Windows Formsille, kuten **Yleiset ohjausobjektit** ja **Säilöt**. Kun pudotat ratkaisun toisen projektin ohjausobjektin, suunnittelija lisää projektiviittauksen. En ole kokeillut sitä. Pudotetusta painikkeesta tulee kenttä `button1` ja sen luova koodi. Muutetusta `Text`-ominaisuudesta tulee rivi `button1.Text = "Clear";` ja tapahtumasta rivi, kuten `button1.Click += ClearClicked;`. Nämä rivit ovat lomakkeen `.Designer.cs`-tiedostossa. Visual Basicissa metodi saa tällaisen rivin sijasta `Handles Button1.Click` -lausekkeen; en ole kokeillut sitäkään. Muutos koskee vain omia lauseitaan metodissa `InitializeComponent`, ja ne ovat siinä järjestyksessä, jossa Visual Studio kirjoittaa ne. En ole verrannut tulosta Visual Studioon.

Ominaisuudet-paneelin `Font` avautuu asennettujen fonttien luetteloksi, kooksi ja tyyleiksi, jotka ovat [aina näkyvissä](#font-area). Kun lomake nimeää fontin, jota ei ole asennettu tietokoneellesi, suunnittelija säilyttää nimen. En kokeillut tätä.

Voit muokata ominaisuuksia, jotka `ToolTip` tai `ErrorProvider` antaa muille ohjausobjekteille. Valitse ohjausobjekti, niin Ominaisuudet-paneeli näyttää ne komponentin nimen kanssa, esimerkiksi **ToolTip on toolTip1**. Tyhjä teksti poistaa työkaluvihjeen. Kokeilin tätä painikkeella C#-projektissa kehitysversiolla macOS:ssä Apple-sirulla IDE:n automaation kautta. OpenDevelopin kehittäjät sanovat, että se toimii myös Visual Basic -projekteissa.

**Projektin kuvat ja tekstit.** Suunnittelija näyttää kuvan, tekstin tai asetuksen, jonka lomake ottaa projektin resursseista tai asetuksista, kuten `Properties.Resources.logo`. Projektia ei tarvitse koostaa ensin. Valitse kuva valitsemalla ohjausobjekti, kuten `PictureBox`, ja napsauttamalla **...** Ominaisuudet-paneelin `Image`-ominaisuuden vieressä. Valikko luettelee projektin resurssien kuvat. **Tiedostosta...** lisää toisen kuvan lomakkeen resursseihin, ja **(ei mitään)** poistaa kuvan. Jos projektissa ei ole kuvia, painike avaa suoraan tiedostovalintaikkunan. Kokeilin kuvaa ja tekstiä C#-projektissa version 6.0.0 testiversiolla macOS:ssä IDE:n automaation kautta. En kokeillut asetuksia, **Tiedostosta...**-komentoa enkä Visual Basicia.

![Lomake, jossa uusi painike on valittuna ominaisuuksineen](../../manual/images/designer-properties.png)

**Siirrä, kopioi ja liitä.**

- Pudota ohjausobjekti mihin tahansa säilöön, kuten `TableLayoutPanel`-elementin soluun tai `SplitContainer`-elementin paneeliin, tai vedä se säilöstä toiseen. Suunnittelija merkitsee paikan hiiren alla.
- Liitetty ohjausobjekti säilyttää kokonsa, ja kopioitu säilö säilyttää sisältönsä. Voit liittää myös toiseen lomakkeeseen.
- **Liitä** sijoittaa kopion valitsemaasi säilöön.

**Asetukset, muotoilut ja peitteet.** Ominaisuudet-paneelin rivi **(ApplicationSettings)** sitoo ominaisuuden projektin asetukseen. Luettelon `FormatString`-rivillä ja `MaskedTextBox`-ohjausobjektin `Mask`-rivillä on painike, joka avaa valintaikkunan tavallisilla vaihtoehdoilla.

**Käsin muuttamasi koodi.** Suunnittelija voi muuttaa tai poistaa metodin `InitializeComponent` koodia, jota mikään suunnittelija ei kirjoita, kuten `#if`-lausetta tai silmukkaa. Sen tilarivi nimeää ensimmäisen tällaisen rivin. Pidä oma koodisi konstruktorissa, `InitializeComponent`-kutsun jälkeen, tai toisessa metodissa.

Kokeilin näitä version 6.0.0 testiversiolla macOS:ssä C#-lomakkeella IDE:n automaation kautta: painiketta `Panel`-elementissä ja valintaruutua `FlowLayoutPanel`-elementissä, kopioitua paneelia painikkeineen toisessa säilössä, kahta valintaikkunaa ja varoitusta `#if`-lauseesta. En kokeillut vetämistä hiirellä, muita säilöjä, liittämistä toiseen lomakkeeseen enkä **(ApplicationSettings)**-riviä.

**Ulkopuoliset muutokset.** Versiosta 6.0.1 alkaen suunnittelunäkymä näyttää muutoksen heti, kun toinen ohjelma muuttaa lomaketta. Niin kauan kuin koodissa on syntaksivirhe, viimeisin kuva jää näkyviin himmennettynä ja tilarivi ilmoittaa tiedoston ja rivin. Suunnittelunäkymä palaa, kun koodi on kunnossa.

### .NET Frameworkille tehdyt lomakkeet {#net-framework-forms}

.NET käyttää suurempaa oletusfonttia kuin .NET Framework. Siksi ohjelma näyttää vanhemman lomakkeen suurempana kuin sen koodi sanoo, ja myös suunnittelija näyttää sen tässä koossa. Näet sen koodista: `AutoScaleDimensions` on `6, 13` eikä `7, 15`.

- Lomakkeen avaaminen ei muuta tiedostoa.
- Ensimmäinen muutoksesi kirjoittaa koko lomakkeen uudet koot ja sijainnit, ja tilarivi kertoo siitä. Odota yhtä suurta eroa jokaista tällaista lomaketta kohden. Yksi **Kumoa** peruuttaa kaiken.
- Nämä lomakkeet säilyttävät lukunsa: lokalisoitavat lomakkeet, toisesta lomakkeesta periytetyt lomakkeet, lomakkeet, joilla on oma fonttinsa, sekä kaikki lomakkeet projektissa, joka on tehty .NET Frameworkille tai käyttää `ApplicationDefaultFont`-asetusta.

Tämä perustuu ohjelmakoodiin ja sen testeihin. En ole kokeillut sitä IDE:ssä.

### Kaksoisnapsauta ohjausobjektia {#double-click}

Ohjausobjektin kaksoisnapsautus suunnittelunäkymässä tekee sen oletustapahtuman käsittelijän tai etsii sen ja avaa koodin. Lomakkeessa tämä toimii myös lomakkeen alapuolella olevalle komponentille, kuten `Timer`-komponentin `Tick`-tapahtumalle.

WPF-ikkunassa painike saa `Click`-tapahtuman ja luetteloruutu `SelectionChanged`-tapahtuman. `TextBlock`-, `Label`- ja `TextBox`-elementin sekä valikkokohdan tekstiä sen sijaan muokataan paikallaan. Painikkeen tekstiä muutetaan Ominaisuudet-paneelissa.

Tämä perustuu suunnittelijoiden lähdekoodiin. En kokeillut sitä hiirellä.

### Mitä kokeiltiin {#what-was-tried}

Kummassakin suunnittelijassa vetäminen ja valitseva napsautus tehtiin oikealla osoitinsyötteellä. Ominaisuuden muutos ja tapahtuma suoritettiin IDE:n automaatiotoiminnoilla, ei hiirellä Ominaisuudet-paneelissa.

## Jos suunnittelunäkymä on tyhjä {#if-the-design-view-is-empty}

Koosta ratkaisu ensin. Suunnittelija lataa koonnin tekemän ohjelman, joten projektilla, jota ei ole koskaan koostettu, ei ole mitään näytettävää.
