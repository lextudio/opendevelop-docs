# Designere vizuale

Un designer arată o fereastră sau un formular așa cum se vede, alături de codul lui. OpenDevelop are unul pentru fișierele XAML ale programelor WPF și unul pentru Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Primul dumneavoastră program WPF](walkthroughs/first-wpf-program.md), [Afișați date într-o fereastră WPF](walkthroughs/wpf-data-and-styles.md), [Primul dumneavoastră program Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Vizualizarea de design {#the-design-view}

Când deschideți un fișier `.xaml` sau fișierul principal al unui formular, editorul arată două părți: designul sus și codul dedesubt. Filele de sub design comută între cele două vizualizări. O linie de deasupra filelor spune ce designer a desenat imaginea, de exemplu „Rendered by OpenAvalon design host”.

![Vizualizarea de design a unei ferestre, cu XAML-ul ei dedesubt](../../manual/images/designer.png)

Bara de instrumente de deasupra designului are zoom-ul imaginii. Alegeți **Proprietăți** din meniul **Vizualizare** pentru a vedea proprietățile elementului selectat. **Vizualizare > Schiță** arată elementele sub formă de arbore.

### Dați mai mult spațiu unei părți {#split-bar}

Bara cu file se află între design și cod. Trageți-o pentru a mări una dintre cele două părți. Butoanele ei inversează cele două părți, mută a doua într-o fereastră proprie, le pun una lângă alta sau una deasupra celeilalte și restrâng a doua parte. Nu am încercat încă acest lucru.

### Tastați XAML alături de design {#live-design}

Designul unei ferestre WPF urmează XAML-ul pe care îl tastați dedesubt, la aproximativ o jumătate de secundă după ultima tastă. O modificare din design apare imediat în XAML. Un design deschis arată și controalele modificate după o compilare.

Cât timp XAML-ul are o eroare, rămâne ultimul design complet, iar linia de stare spune ce este greșit. Nu puteți modifica nimic în design până când XAML-ul nu este din nou corect. Fișierul păstrează ce ați tastat.

Nu am încercat încă acest lucru.

::: warning Actualizați de la 6.0.0
În 6.0.0, textul pe care îl tastați după un clic pe fila **Proiectare** poate lipsi din fișierul salvat. Versiunea 6.0.1 remediază acest lucru. Consultați [Actualizări](installation.md#updates).
:::

## Programe WPF {#wpf-programs}

Pe Windows, un program care folosește Microsoft WPF este desenat de gazda de design proprie a Microsoft. Pe macOS și Linux acea gazdă nu există, așa că vizualizarea de design spune că proiectul folosește Microsoft WPF, care rulează numai pe Windows. Un program care folosește OpenAvalon este desenat pe orice sistem. Consultați [Migrarea unui program WPF sau Windows Forms](../ui-framework/migrating.md) și [Primul dumneavoastră program OpenAvalon](../ui-framework/first-program.md).

## Programe Windows Forms {#windows-forms-programs}

Un formular este desenat de gazda de design a OpenAvalon. Filele sunt **Proiectare** și **Sursă**. Consultați [Migrarea unui program WPF sau Windows Forms](../ui-framework/migrating.md#windows-forms) pentru un formular făcut pentru Windows Forms de la Microsoft.

## Editați o fereastră sau un formular {#edit-a-window-or-a-form}

OpenDevelop este el însuși un program OpenAvalon, iar OpenAvalon este designerul care funcționează pe orice sistem. Acești pași au fost încercați cu o fereastră OpenAvalon; urmează diferențele pentru Windows Forms. Designerele Microsoft WPF și Microsoft Windows Forms, care există numai pe Windows, nu au fost încercate.

1. Afișați panoul **Casetă de instrumente**. Listează controalele pe care le puteți adăuga, în grupurile din Visual Studio: **Controale WPF comune** și **Toate controalele WPF** pentru o fereastră WPF. Controalele propriului proiect și ale referințelor lui sunt primele. Derulați lista sau tastați în caseta de sus pentru a o restrânge.
2. Trageți un control din panou pe design. Designerul adaugă un element în XAML și îl selectează. Există și [alte moduri](#place-a-control).
3. Faceți clic pe un element din design pentru a-l selecta sau alegeți-l în **Vizualizare > Schiță**. Panoul **Proprietăți** îi arată proprietățile. Modificați una, cum ar fi `Content` al unui buton, iar XAML-ul se schimbă odată cu ea. Un clic pe bara de titlu a ferestrei desenate selectează fereastra însăși, iar un clic lângă design nu selectează nimic.
4. Apăsați butonul cu fulger din panoul Proprietăți pentru a lista evenimentele elementului. Faceți dublu clic pe numele `Click`, iar designerul adaugă `Click="Button_Click"` în XAML și o metodă goală `Button_Click` în `MainWindow.xaml.cs` și deschide metoda. Pentru a alege [dumneavoastră numele](#event-names), tastați-l lângă eveniment și apăsați Enter.
5. Salvați fișierul. Modificările sunt în fișierele sursă, așa că le puteți citi în fila **XAML**.

Începând cu OpenDevelop 6.0.2, o latură neancorată a elementului selectat arată cu gri distanța până la marginea containerului sau a celulei Grid.

![Panoul Casetă de instrumente lângă o fereastră OpenAvalon](../../manual/images/designer-tools.png)

Un control nou are o dimensiune potrivită tipului său: un buton are lățimea 75 și înălțimea 23, setate în XAML. O etichetă sau o casetă de selectare nu are dimensiune acolo și este atât de mare cât textul ei. Am încercat acest lucru într-o versiune de test 6.0.0 pe macOS, și cu o casetă de text și o casetă listă, prin automatizarea IDE-ului.

<a id="place-a-control"></a>**Alte moduri de a adăuga un control.** Selectați controlul în panoul Casetă de instrumente, apoi faceți clic în design pentru a-l plasa cu dimensiunea lui obișnuită sau desenați-i dreptunghiul cu mouse-ul. Esc renunță la alegere. Un dublu clic sau Enter în panoul Casetă de instrumente îl adaugă în containerul selectat. Toate acestea funcționează și pentru un formular. Nu le-am încercat încă.

**Valori mai ușor de setat în panoul Proprietăți.** Aceasta este pentru ferestrele WPF. Am încercat-o într-o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` și proprietățile care pot fi și goale, cum ar fi `IsChecked` al unei casete de selectare, au o listă derulantă cu valorile cunoscute. Puteți tasta în continuare o valoare, cum ar fi `450` pentru grosime. `TextDecorations` nu putea fi editată înainte.
- `FontFamily` listează fonturile instalate, fiecare scris cu propriile litere. Intrările din `TextDecorations` își arată liniile.
- `RowDefinitions` și `ColumnDefinitions` ale unui `Grid` arată dimensiunile ca text, cum ar fi `40, *, Auto`, și puteți tasta acolo. Butonul de alături deschide câte o linie pentru fiecare rând sau coloană, cu numărul, unitatea și dimensiunea actuală, plus butoane de inserare și ștergere. Când inserați sau ștergeți un rând sau o coloană, controalele din celelalte rămân unde erau. O singură comandă **Anulează** revine asupra unei modificări. Când o dimensiune este legată de date sau toate dimensiunile sunt scrise într-un singur atribut, cum ar fi `RowDefinitions="40,*"`, le puteți modifica numai în XAML. Nu am încercat aceste două cazuri. Acest editor a fost verificat numai pe macOS.

**Meniul Editare.** **Decupează**, **Copiază**, **Lipește**, **Șterge**, **Anulează** și **Refă** funcționează și în design, din meniu și cu tastele lor. Începând cu 6.0.1, funcționează și imediat după un clic pe fila **Proiectare** și din panoul **Schiță**. Shift+clic sau Ctrl+clic adaugă un element la selecție sau îl scoate din ea.

### Dați dumneavoastră numele unui handler de evenimente {#event-names}

Și un nume pe care îl tastați lângă un eveniment în panoul Proprietăți primește metoda lui.

- Apăsați Enter, iar designerul adaugă metoda. Rămâneți în panou. Dacă clasa are deja o metodă cu acest nume, designerul o folosește pe aceea.
- Un nume pe care o metodă nu îl poate avea, cum ar fi `class`, este refuzat, iar panoul arată din nou vechiul nume.
- Ștergeți numele pentru a elimina handlerul de pe element. Metoda rămâne în cod.
- Săgeata de lângă nume listează metodele care se potrivesc cu evenimentul. Alegeți una pentru a o folosi. Funcționează în C# și Visual Basic, nu în F#. F4 deschide lista de la tastatură.

Într-o fereastră WPF, o singură comandă **Anulează** retrage împreună numele și metoda nouă. Am încercat acest lucru în ferestre C#, Visual Basic și [F#](vb-fsharp-desktop.md#events-in-an-f-window) și într-un formular C#. În C#, am încercat și numele unei metode care exista deja și lista într-o fereastră și într-un formular.

### Mutați și redimensionați pe o grilă {#raster}

Un element al unei ferestre WPF pe care îl mutați sau redimensionați se aliniază la o grilă de 8, iar grila se vede în design până când dați drumul. Dacă ați ales altceva într-o versiune mai veche, alegerea rămâne.

Bara de instrumente de deasupra designului are un buton care dezactivează alinierea, o listă cu alte lățimi și un buton care ascunde grila în timp ce trageți. Un alt buton activează și dezactivează ghidajele către alte elemente.

Un formular se aliniază la început la linii de la celelalte controale și nu arată atunci nicio grilă. Pentru a folosi o grilă, alegeți **Aliniere la grilă** pentru **Mod de aliniere** în opțiunile de grilă din **Instrumente > Opțiuni > Designer Windows Forms**. Nu am încercat această setare.

Am încercat mutarea și redimensionarea unui buton într-o fereastră WPF și redimensionarea unuia într-un formular cu primele setări.

### Setați fontul într-un singur loc {#font-area}

Panoul Proprietăți are familia, dimensiunea și stilurile fontului elementului selectat la un loc. Pentru un element WPF sunt în categoria **Text**, iar pentru un control Windows Forms în **Aspect**.

- Alegeți o familie din listă sau tastați-i numele.
- Alegeți sau tastați o dimensiune. Un număr simplu este în pixeli în WPF. Pentru un control Windows Forms păstrează unitatea pe care o are fontul, la început puncte. Puteți tasta și unitatea, cum ar fi `18pt` sau `20px`. Ferestrele WPF stochează pixeli, așa că `18pt` devine `24`.
- Butoanele activează și dezactivează aldinele, cursivele și sublinierea. Un control Windows Forms are și unul pentru tăiere cu o linie.

Un text care nu este o dimensiune nu schimbă nimic. O singură comandă **Anulează** revine asupra unei modificări. Puteți afișa în continuare proprietățile individuale, cum ar fi `FontWeight`, pentru valorile pe care butoanele nu le au. Vedeți numai proprietățile individuale cât timp căutați în panou sau îl sortați după nume.

Am încercat acest lucru cu un bloc de text, un buton și o etichetă, în proiecte WPF și Windows Forms cu OpenAvalon, cu o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului. Dezvoltatorii OpenDevelop l-au încercat pe Windows. Nu am încercat lista familiilor și nici mai multe elemente selectate împreună.

### Setați dimensiunea, poziția și marginile într-un singur loc {#layout-area}

Primele linii ale categoriei **Amplasare** setează amplasarea elementului selectat, pentru elemente WPF și pentru controale Windows Forms.

| Linie | WPF | Windows Forms |
|---|---|---|
| Dimensiune | Câte o casetă pentru lățime și înălțime. O casetă goală înseamnă `Auto` | O casetă cu lățimea și înălțimea |
| Poziție | | `Location`, o casetă cu X și Y |
| Aliniere | Câte patru butoane pentru `HorizontalAlignment` și `VerticalAlignment`. Faceți clic pe cel activ pentru a reveni la valoarea implicită | |
| `Margin`, `Padding` | O casetă cu întreaga valoare: stânga, sus, dreapta, jos | La fel |

- Apăsați Enter sau părăsiți linia pentru a seta o valoare. Esc o readuce pe cea veche. Numerele unei linii sunt setate împreună.
- Pentru a seta toate cele patru laturi deodată, tastați-le în casetă, de exemplu `8,4` pentru stânga și dreapta, apoi sus și jos.
- Butonul de lângă o valoare cu mai multe numere deschide câte o casetă pentru fiecare latură. Nu am încercat acest lucru.
- Windows Forms acceptă aici numai numere întregi. Ce nu este un număr nu schimbă nimic.
- Marcajul de la capătul unei linii arată că elementul însuși setează valoarea. Faceți clic pe el pentru a reveni la valoarea implicită.
- Butonul **...** din prima linie afișează și proprietățile individuale.

Casetele pentru o lățime, o înălțime sau o dimensiune de font într-o fereastră WPF au săgeți și acceptă un cuvânt sau o unitate, cum ar fi `Auto` sau `2in`. O valoare greșită primește un chenar roșu cu motivul în timp ce tastați. Nu am încercat încă acest lucru.

`BorderThickness` și `CornerRadius` într-o fereastră WPF au aceeași casetă în propriile rânduri. Colțurile merg în sensul acelor de ceasornic, începând din stânga sus. O valoare care nu este formată din patru numere, cum ar fi o legare, este afișată ca text.

### Alegeți culori și pensule {#brush-area}

Faceți clic pe culoarea unei proprietăți precum `Background` sau `BackColor` în panoul Proprietăți. Un editor se deschide sub rând, iar fiecare modificare apare imediat în design. Faceți din nou clic pe culoare sau pe cruce pentru a-l închide.

Pentru un element WPF, editorul are aceste file:

- **Fără pensulă** elimină pensula.
- **Culoare uniformă** are un câmp din care alegeți și casete pentru numerele culorii.
- **Gradient** are o bară cu culorile gradientului și un mic indicator sub bară pentru fiecare culoare. Faceți clic pe bară pentru a adăuga o culoare. Trageți indicatorul pentru a o muta sau trageți indicatorul în jos și dați-i drumul pentru a elimina culoarea. Alegeți **Liniar** sau **Radial** deasupra barei. Butoanele de alături inversează gradientul sau merg la culoarea anterioară ori următoare.
- **Imagine** umple proprietatea cu o imagine.
- **Resurse** are pensulele din resursele ferestrei și culorile de sistem.

Un control Windows Forms are numai **Culoare uniformă** și **Resurse**. A doua listează culorile cu nume, cum ar fi `Highlight`.

Într-o casetă, Esc anulează ce ați tastat, iar după Enter rămâneți în casetă.

Cât timp căutați în panou, editorul se deschide tot sub rând. Cât timp sortați panoul după nume, se deschide într-o fereastră proprie. În ambele cazuri liniile de amplasare sunt din nou proprietăți individuale.

O singură comandă **Anulează** revine asupra unei modificări a oricăruia dintre editoare. Am încercat liniile de amplasare, un design anterior al casetelor pentru cele patru laturi, culoarea uniformă și gradientul cu un buton și un chenar în WPF, precum și liniile de amplasare și o culoare cu un buton în Windows Forms. A fost în proiecte cu OpenAvalon, cu o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului. Nu am încercat imaginea, tragerea în bara de gradient sau mai multe elemente selectate împreună.

### Afișați valori exemplu într-o fereastră WPF {#design-data}

Textul care provine dintr-o legare de date este gol în design, deoarece programul nu rulează. Designerul arată valorile pe care le scrieți cu prefixul `d:`. Programul le ignoră.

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

- `d:DataContext` cu `d:DesignInstance` dă legărilor un obiect. Cu `IsDesignTimeCreatable=True`, designerul creează un `Person` și îi arată valorile. Fără el, textele legate rămân goale.
- `d:` în fața unei alte proprietăți, cum ar fi `d:Text`, îi setează valoarea numai în design.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` umple o listă cu elemente inventate. Ele se potrivesc cu legările șablonului de element sau ale coloanelor.
- Un element precum `<d:Button>` există numai în design.

Un `ListBox`, `ListView` sau `DataGrid` pe care îl trageți din panoul Casetă de instrumente primește imediat date exemplu. Pentru a dezactiva acest lucru, debifați **Afișează date exemplu în listele noi** în **Instrumente > Opțiuni > Editor de text > Editor WPF**.

### Modificați proprietățile uzuale direct la element {#suggested-actions}

Un element selectat într-o fereastră WPF are un bec alături. Faceți clic pe el sau apăsați Ctrl+. (tasta punct).

- **Proprietăți comune** are proprietățile pe care le modificați cel mai des, cum ar fi `Text`, `FontSize` și `Margin`. Pentru o listă, `ShowSampleData` activează și dezactivează datele exemplu.
- **Legare** leagă o proprietate de date. Alegeți proprietatea, tastați calea, cum ar fi `Name`, și alegeți **Leagă**. **Elimină** șterge legarea.

Am încercat valorile exemplu și becul într-o fereastră OpenAvalon, într-o compilare de dezvoltare pe macOS cu Apple silicon, prin automatizarea IDE-ului, nu cu mouse-ul sau tastatura.

### Mutați o valoare într-o resursă {#convert-to-resource}

Puteți transforma o valoare a unui element într-o resursă a paginii și apoi o puteți folosi și pentru alte elemente.

1. Selectați elementul, de exemplu un buton cu `Background` roșu.
2. În panoul Proprietăți, faceți clic dreapta pe numele proprietății și alegeți **Convertește în resursă nouă**.
3. Tastați un nume, cum ar fi `Accent`.

Designerul mută valoarea în resursele ferestrei și face referire la ea:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Comanda există numai când elementul însuși setează proprietatea și nu pentru o legare sau o valoare care este deja o resursă. Numele trebuie să fie nou. Resursa ajunge în fișierul pe care îl editați, nu în `App.xaml`.

### Modificați șablonul unui control {#copy-template}

Un șablon spune cum este desenat un control. Puteți porni de la cel pe care îl are controlul acum: faceți clic dreapta pe control în design și alegeți **Editează șablonul > Editează o copie**. Designerul scrie șablonul în resursele ferestrei, cu pensulele și stilurile pe care le folosește, și setează `Template` al controlului. Apoi modificați-l în XAML.

Aceasta adaugă multe linii: un buton primește nouă pensule și un șablon. Numele au un număr, cum ar fi `ButtonTemplate1`. Designerul refuză șabloanele care provin din `App.xaml`, din alt fișier de resurse sau dintr-o bibliotecă de controale.

O singură comandă **Anulează** retrage oricare dintre cele două comenzi. Am încercat-o pe amândouă într-o fereastră OpenAvalon, cu o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului. Șabloanele au fost cele ale unui buton, unei casete de selectare, unei casete combinate editabile și unui glisor, iar programul s-a compilat în continuare. Nu am încercat Microsoft WPF și nici cazurile pe care designerul le refuză pentru un șablon.

### Windows Forms {#windows-forms}

Pașii sunt aceiași cu un formular. Pentru un formular, panoul Casetă de instrumente are grupurile pe care le are Visual Studio pentru Windows Forms, cum ar fi **Controale comune** și **Containere**. Când lăsați un control al altui proiect din soluție, designerul adaugă referința de proiect. Nu am încercat acest lucru. Un buton lăsat pe formular devine un câmp `button1` și cod care îl creează. Un `Text` modificat devine o linie `button1.Text = "Clear";`, iar un eveniment devine o linie precum `button1.Click += ClearClicked;`. Aceste linii sunt în fișierul `.Designer.cs` al formularului. În Visual Basic, metoda primește `Handles Button1.Click` în loc de o asemenea linie; nici acest lucru nu l-am încercat. O modificare atinge numai propriile instrucțiuni din `InitializeComponent`, iar acestea sunt în ordinea în care le scrie Visual Studio. Nu am comparat rezultatul cu Visual Studio.

Un `Font` din panoul Proprietăți se deschide în lista fonturilor instalate, dimensiunea și stilurile, care sunt [întotdeauna vizibile](#font-area). Când un formular numește un font care nu este instalat pe calculatorul dumneavoastră, designerul păstrează acel nume. Nu am încercat acest lucru.

Puteți edita proprietățile pe care un `ToolTip` sau un `ErrorProvider` le dă celorlalte controale. Selectați un control, iar panoul Proprietăți le arată cu numele componentei, de exemplu **ToolTip on toolTip1**. Un text gol elimină sfatul ecran. Am încercat acest lucru pentru un buton într-un proiect C#, într-o compilare de dezvoltare pe macOS cu Apple silicon, prin automatizarea IDE-ului. Dezvoltatorii OpenDevelop spun că funcționează și în proiectele Visual Basic.

**Imaginile și textele proiectului.** Designerul arată o imagine, un text sau o setare pe care formularul o ia din resursele sau setările proiectului, cum ar fi `Properties.Resources.logo`. Nu trebuie să compilați mai întâi proiectul. Pentru a alege o imagine, selectați un control precum `PictureBox` și faceți clic pe **...** de lângă `Image` în panoul Proprietăți. Meniul listează imaginile din resursele proiectului. **Din fișier** pune o altă imagine în resursele formularului, iar **(none)** elimină imaginea. Dacă proiectul nu are imagini, butonul deschide imediat caseta de dialog pentru fișiere. Am încercat o imagine și un text într-un proiect C#, într-o versiune de test 6.0.0 pe macOS, prin automatizarea IDE-ului. Nu am încercat setările, **Din fișier** sau Visual Basic.

![Un formular cu un buton nou selectat și proprietățile lui](../../manual/images/designer-properties.png)

**Mutare, copiere și lipire.**

- Lăsați un control în orice container, cum ar fi o celulă a unui `TableLayoutPanel` sau un panou al unui `SplitContainer`, ori trageți-l dintr-un container în altul. Designerul marchează locul de sub mouse.
- Un control lipit își păstrează dimensiunea, iar un container copiat păstrează ce este în el. Puteți lipi și într-un alt formular.
- **Lipește** pune copia în containerul pe care l-ați selectat.

**Setări, formate și măști.** Rândul **(ApplicationSettings)** din panoul Proprietăți leagă o proprietate de o setare a proiectului. Rândurile `FormatString` ale unei liste și `Mask` ale unui `MaskedTextBox` au un buton care deschide o casetă de dialog cu alegerile uzuale.

**Cod pe care l-ați modificat manual.** Designerul poate modifica sau elimina din `InitializeComponent` cod pe care niciun designer nu îl scrie, cum ar fi `#if` sau o buclă. Bara sa de stare numește prima linie de acest fel. Păstrați codul propriu în constructor, după apelul `InitializeComponent`, sau în altă metodă.

Am încercat acestea într-o versiune de test 6.0.0 pe macOS cu un formular C#, prin automatizarea IDE-ului: un buton într-un `Panel` și o casetă de selectare într-un `FlowLayoutPanel`, un panou copiat împreună cu butonul său în alt container, cele două casete de dialog și avertismentul pentru un `#if`. Nu am încercat tragerea cu mouse-ul, celelalte containere, lipirea în alt formular sau **(ApplicationSettings)**.

**Modificări din exterior.** Începând cu 6.0.1, când alt program modifică formularul, designul arată imediat modificarea. Cât timp codul are o eroare de sintaxă, ultima imagine rămâne, estompată, iar bara de stare indică fișierul și linia. Designul revine când codul este corect.

### Formulare făcute pentru .NET Framework {#net-framework-forms}

.NET folosește un font implicit mai mare decât .NET Framework. Prin urmare, un program arată un formular mai vechi mai mare decât spune codul lui, iar designerul îl arată și el la acea dimensiune. Vedeți acest lucru în cod: `AutoScaleDimensions` este `6, 13` în loc de `7, 15`.

- Deschiderea formularului nu modifică fișierul.
- Prima modificare scrie noile dimensiuni și poziții ale întregului formular, iar bara de stare spune acest lucru. Așteptați-vă la o diferență mare pentru fiecare astfel de formular. O singură comandă **Anulează** readuce totul.
- Aceste formulare își păstrează numerele: formularele localizabile, formularele derivate din alt formular, formularele cu font propriu și toate formularele unui proiect pentru .NET Framework sau cu `ApplicationDefaultFont`.

Aceasta provine din codul programului și din testele lui. Nu am încercat acest lucru în IDE.

### Dublu clic pe un control {#double-click}

Un dublu clic pe un control din design creează handlerul evenimentului său implicit sau îl găsește și deschide codul. Într-un formular, funcționează și pentru o componentă de sub formular, cum ar fi evenimentul `Tick` al unui `Timer`.

Într-o fereastră WPF, un buton primește `Click`, o casetă listă `SelectionChanged`. Textul unui `TextBlock`, `Label`, `TextBox` și al unui element de meniu se editează în schimb pe loc. Textul unui buton îl modificați în panoul Proprietăți.

Aceasta provine din sursa designerelor. Nu am încercat cu mouse-ul.

### Ce s-a încercat {#what-was-tried}

În ambele designere, tragerea și clicul care selectează s-au făcut cu intrare reală de la pointer. Modificarea proprietății și evenimentul au fost rulate prin acțiunile de automatizare ale IDE-ului, nu cu mouse-ul în panoul Proprietăți.

## Dacă vizualizarea de design este goală {#if-the-design-view-is-empty}

Compilați mai întâi soluția. Designerul încarcă programul produs de compilare, așa că un proiect care nu a fost niciodată compilat nu are ce să arate.
