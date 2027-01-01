# Designer visuali

Un designer mostra una finestra o un form come appaiono, accanto al loro codice. OpenDevelop ne ha uno per i file XAML dei programmi WPF e uno per Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Il tuo primo programma WPF](walkthroughs/first-wpf-program.md), [Mostra dati in una finestra WPF](walkthroughs/wpf-data-and-styles.md), [Il tuo primo programma Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## La visualizzazione di progettazione {#the-design-view}

Quando apri un file `.xaml`, o il file principale di un form, l'editor mostra due parti: il design in alto e il codice in basso. Le schede sotto il design passano dall'una all'altra delle due visualizzazioni. Una riga sopra le schede dice quale designer ha disegnato l'immagine, ad esempio "Rendered by OpenAvalon design host".

![La visualizzazione di progettazione di una finestra, con sotto lo XAML](../../manual/images/designer.png)

La barra degli strumenti sopra il design contiene lo zoom dell'immagine. Scegli **Proprietà** nel menu **Visualizza** per vedere le proprietà dell'elemento selezionato. **Visualizza > Struttura** mostra gli elementi come albero.

### Dare più spazio a una parte {#split-bar}

La barra con le schede si trova tra il design e il codice. Trascinala per ingrandire una delle due parti. I suoi pulsanti scambiano le due parti, spostano la seconda in una finestra a sé, le mettono affiancate o una sopra l'altra e comprimono la seconda. Non l'ho ancora provato.

### Digitare XAML accanto al design {#live-design}

Il design di una finestra WPF segue lo XAML che digiti sotto, circa mezzo secondo dopo l'ultimo tasto. Una modifica nel design compare subito nello XAML. Un design aperto mostra anche i controlli modificati dopo una compilazione.

Finché lo XAML contiene un errore, resta l'ultimo design completo, e la riga di stato dice che cosa non va. Non puoi modificare nulla nel design finché lo XAML non è di nuovo corretto. Il file conserva ciò che hai digitato.

Non l'ho ancora provato.

::: warning Aggiornamento dalla 6.0.0
Nella 6.0.0, il testo che digiti dopo un clic sulla scheda **Progettazione** può mancare nel file salvato. La versione 6.0.1 risolve il problema. Vedi [Aggiornamenti](installation.md#updates).
:::

## Programmi WPF {#wpf-programs}

Su Windows, un programma che usa Microsoft WPF è disegnato dall'host di progettazione proprio di Microsoft. Su macOS e Linux quell'host non esiste, quindi la visualizzazione di progettazione dice che il progetto usa Microsoft WPF, che funziona solo su Windows. Un programma che usa OpenAvalon viene disegnato su tutti i sistemi. Vedi [Migrare un programma WPF o Windows Forms](../ui-framework/migrating.md) e [Il tuo primo programma OpenAvalon](../ui-framework/first-program.md).

## Programmi Windows Forms {#windows-forms-programs}

Un form è disegnato dall'host di progettazione di OpenAvalon. Le schede sono **Progettazione** e **Codice sorgente**. Per un form creato per Windows Forms di Microsoft, vedi [Migrare un programma WPF o Windows Forms](../ui-framework/migrating.md#windows-forms).

## Modificare una finestra o un form {#edit-a-window-or-a-form}

OpenDevelop stesso è un programma OpenAvalon, e OpenAvalon è il designer che funziona su tutti i sistemi. Questi passaggi sono stati provati con una finestra OpenAvalon; di seguito sono indicate le differenze per Windows Forms. I designer di Microsoft WPF e Microsoft Windows Forms, che esistono solo su Windows, non sono stati provati.

1. Mostra il riquadro **Casella degli strumenti**. Elenca i controlli che puoi aggiungere, nei gruppi di Visual Studio: **Controlli WPF comuni** e **Tutti i controlli WPF** per una finestra WPF. I controlli del tuo progetto e dei suoi riferimenti vengono per primi. Scorri l'elenco, oppure digita nella casella in alto per restringerlo.
2. Trascina un controllo dal riquadro sul design. Il designer aggiunge un elemento allo XAML e lo seleziona. Ci sono [altri modi](#place-a-control).
3. Fai clic su un elemento del design per selezionarlo, oppure sceglilo in **Visualizza > Struttura**. Il riquadro **Proprietà** mostra le sue proprietà. Cambiane una, ad esempio `Content` di un pulsante, e lo XAML cambia di conseguenza. Un clic sulla barra del titolo della finestra disegnata seleziona la finestra stessa, e un clic accanto al design non seleziona nulla.
4. Premi il pulsante con il fulmine nel riquadro Proprietà per elencare gli eventi dell'elemento. Fai doppio clic sul nome `Click` e il designer aggiunge `Click="Button_Click"` allo XAML e un metodo `Button_Click` vuoto a `MainWindow.xaml.cs`, poi apre il metodo. Per scegliere [tu il nome](#event-names), digitalo accanto all'evento e premi Invio.
5. Salva il file. Le modifiche sono nei file sorgente, quindi le puoi leggere nella scheda **XAML**.

A partire da OpenDevelop 6.0.2, un lato non ancorato dell'elemento selezionato mostra in grigio la sua distanza dal bordo del contenitore o della cella Grid.

![Il riquadro Casella degli strumenti accanto a una finestra OpenAvalon](../../manual/images/designer-tools.png)

Un nuovo controllo ha una dimensione adatta al suo tipo: un pulsante è largo 75 e alto 23, impostati nello XAML. Un'etichetta o una casella di controllo non hanno una dimensione lì e sono grandi quanto il loro testo. L'ho provato in una versione di prova della 6.0.0 su macOS, anche con una casella di testo e una casella di riepilogo, tramite l'automazione dell'IDE.

<a id="place-a-control"></a>**Altri modi per aggiungere un controllo.** Seleziona il controllo nel riquadro Casella degli strumenti, poi fai clic nel design per posizionarlo con la dimensione abituale, oppure disegna il suo rettangolo con il mouse. Esc annulla la scelta. Un doppio clic o Invio nel riquadro Casella degli strumenti lo aggiunge al contenitore selezionato. Tutto questo funziona anche per un form. Non l'ho ancora provato.

**Valori più semplici nel riquadro Proprietà.** Vale per le finestre WPF. L'ho provato su una versione di prova della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` e le proprietà che possono anche essere vuote, come `IsChecked` di una casella di controllo, hanno un elenco a discesa con i valori noti. Puoi sempre digitare un valore, come `450` per un peso. Prima `TextDecorations` non era modificabile.
- `FontFamily` elenca i tipi di carattere installati, ciascuno scritto con i propri caratteri. Le voci di `TextDecorations` mostrano le loro linee.
- `RowDefinitions` e `ColumnDefinitions` di una `Grid` mostrano le dimensioni come testo, ad esempio `40, *, Auto`, e lì puoi digitare. Il pulsante accanto apre una riga per ogni riga o colonna, con il suo numero, la sua unità e la dimensione attuale, e pulsanti per inserire ed eliminare. Quando inserisci o elimini una riga o una colonna, i controlli nelle altre restano dov'erano. Un **Annulla** annulla una modifica. Quando una dimensione è associata a dati, o tutte le dimensioni sono scritte in un unico attributo come `RowDefinitions="40,*"`, le puoi modificare solo nello XAML. Non ho provato questi due casi. Questo editor è stato verificato solo su macOS.

**Il menu Modifica.** **Taglia**, **Copia**, **Incolla**, **Elimina**, **Annulla** e **Ripristina** funzionano anche nel design, dal menu e con i rispettivi tasti. Dalla versione 6.0.1 funzionano anche subito dopo un clic sulla scheda **Progettazione** e dal riquadro **Struttura**. Maiusc+clic o Ctrl+clic aggiunge un elemento alla selezione o lo toglie.

### Scegliere il nome di un gestore di eventi {#event-names}

Anche un nome che digiti accanto a un evento nel riquadro Proprietà riceve il proprio metodo.

- Premi Invio e il designer aggiunge il metodo. Tu resti nel riquadro. Se la classe ha già un metodo con questo nome, il designer usa quello.
- Un nome che un metodo non può avere, come `class`, viene rifiutato, e il riquadro mostra di nuovo il vecchio nome.
- Cancella il nome per rimuovere il gestore dall'elemento. Il metodo resta nel tuo codice.
- La freccia accanto al nome elenca i metodi adatti all'evento. Scegline uno per usarlo. Funziona in C# e Visual Basic, non in F#. F4 apre l'elenco da tastiera.

In una finestra WPF, un solo **Annulla** annulla insieme il nome e il nuovo metodo. L'ho provato in finestre C#, Visual Basic e [F#](vb-fsharp-desktop.md#events-in-an-f-window) e in un form C#. In C# ho provato anche il nome di un metodo già esistente e l'elenco in una finestra e in un form.

### Spostare e ridimensionare su un reticolo {#raster}

Un elemento di una finestra WPF che sposti o ridimensioni si allinea a un reticolo di 8, e il reticolo compare nel design finché non rilasci. Se in una versione precedente avevi scelto altro, la tua scelta resta.

La barra degli strumenti sopra il design ha un pulsante che disattiva l'allineamento, un elenco con altre larghezze e un pulsante che nasconde il reticolo mentre trascini. Un altro pulsante attiva e disattiva le guide verso gli altri elementi.

Un form all'inizio si allinea a linee in corrispondenza degli altri controlli, senza mostrare un reticolo. Per usare un reticolo, scegli **Allinea alla griglia** per **Modalità di allineamento** nelle opzioni della griglia in **Strumenti > Opzioni > Progettazione Windows Forms**. Non ho provato questa impostazione.

Ho provato a spostare e ridimensionare un pulsante in una finestra WPF e a ridimensionarne uno in un form con le impostazioni iniziali.

### Impostare il carattere in un unico posto {#font-area}

Il riquadro Proprietà riunisce in un unico posto la famiglia, la dimensione e gli stili del carattere dell'elemento selezionato. Per un elemento WPF è nella categoria **Testo**, per un controllo Windows Forms in **Aspetto**.

- Scegli una famiglia dall'elenco, o digitane il nome.
- Scegli o digita una dimensione. Un numero da solo è in pixel in WPF. Per un controllo Windows Forms mantiene l'unità del carattere, inizialmente punti. Puoi digitare anche l'unità, come `18pt` o `20px`. Le finestre WPF memorizzano pixel, quindi `18pt` diventa `24`.
- Alcuni pulsanti attivano e disattivano grassetto, corsivo e sottolineato. Un controllo Windows Forms ne ha anche uno per il barrato.

Un testo che non è una dimensione non cambia nulla. Un **Annulla** annulla una modifica. Puoi ancora mostrare le singole proprietà, come `FontWeight`, per i valori che i pulsanti non offrono. Mentre cerchi nel riquadro o lo ordini per nome vedi solo le singole proprietà.

L'ho provato con un blocco di testo, un pulsante e un'etichetta, in progetti WPF e Windows Forms con OpenAvalon, con una versione di prova della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE. Gli sviluppatori di OpenDevelop l'hanno provato su Windows. Non ho provato l'elenco delle famiglie né più elementi selezionati insieme.

### Impostare dimensioni, posizione e margini in un unico posto {#layout-area}

Le prime righe della categoria **Layout** impostano il layout dell'elemento selezionato, per gli elementi WPF e per i controlli Windows Forms.

| Riga | WPF | Windows Forms |
|---|---|---|
| Dimensione | Una casella per la larghezza e una per l'altezza. Una casella vuota significa `Auto` | Una casella con larghezza e altezza |
| Posizione | | `Location`, una casella con X e Y |
| Allineamento | Quattro pulsanti ciascuno per `HorizontalAlignment` e `VerticalAlignment`. Fai clic su quello attivo per tornare al valore predefinito | |
| `Margin`, `Padding` | Una casella con il valore intero: sinistra, in alto, destra, in basso | Lo stesso |

- Premi Invio o esci dalla riga per impostare un valore. Esc ripristina quello precedente. I numeri di una riga vengono impostati insieme.
- Per impostare tutti e quattro i lati in una volta, digitali nella casella, ad esempio `8,4` per sinistra e destra, poi alto e basso.
- Il pulsante accanto a un valore con più numeri apre una casella per ogni lato. Non l'ho provato.
- Qui Windows Forms accetta solo numeri interi. Ciò che non è un numero non cambia nulla.
- Il contrassegno alla fine di una riga indica che il valore è impostato dall'elemento stesso. Fai clic su di esso per tornare al valore predefinito.
- Il pulsante **...** nella prima riga mostra anche le singole proprietà.

Le caselle per larghezza, altezza o dimensione del carattere in una finestra WPF hanno frecce e accettano una parola o un'unità, come `Auto` o `2in`. Un valore errato riceve un bordo rosso con il motivo mentre digiti. Non l'ho ancora provato.

`BorderThickness` e `CornerRadius` in una finestra WPF hanno la stessa casella nelle rispettive righe. Gli angoli vanno in senso orario a partire da quello in alto a sinistra. Un valore che non è composto da quattro numeri, come un binding, viene mostrato come testo.

### Scegliere colori e pennelli {#brush-area}

Fai clic sul colore di una proprietà come `Background` o `BackColor` nel riquadro Proprietà. Sotto la riga si apre un editor, e ogni modifica compare subito nel design. Fai di nuovo clic sul colore, o sulla crocetta, per chiuderlo.

Per un elemento WPF l'editor ha queste schede:

- **Nessun pennello** rimuove il pennello.
- **Tinta unita** ha un campo da cui scegliere e caselle per i numeri del colore.
- **Sfumatura** ha una barra con i colori della sfumatura e un piccolo indicatore sotto la barra per ogni colore. Fai clic sulla barra per aggiungere un colore. Trascina il suo indicatore per spostarlo, oppure trascina l'indicatore verso il basso e rilascialo per rimuovere il colore. Scegli **Lineare** o **Radiale** sopra la barra. I pulsanti accanto invertono la sfumatura o passano al colore precedente o successivo.
- **Immagine** riempie la proprietà con un'immagine.
- **Risorse** contiene i pennelli delle risorse della finestra e i colori di sistema.

Un controllo Windows Forms ha solo **Tinta unita** e **Risorse**. La seconda elenca i colori con un nome, come `Highlight`.

In una casella, Esc annulla ciò che hai digitato, e dopo Invio resti nella casella.

Mentre cerchi nel riquadro, l'editor si apre comunque sotto la riga. Mentre il riquadro è ordinato per nome, si apre in una finestra a sé. In entrambi i casi le righe per il layout tornano a essere singole proprietà.

Un **Annulla** annulla una modifica di ciascuno dei due editor. Ho provato le righe per il layout, un design precedente delle caselle per i quattro lati, la tinta unita e la sfumatura con un pulsante e un bordo in WPF, e le righe per il layout e un colore con un pulsante in Windows Forms. Ciò è avvenuto in progetti con OpenAvalon, con una versione di prova della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE. Non ho provato l'immagine, il trascinamento nella barra della sfumatura né più elementi selezionati insieme.

### Mostrare valori di esempio in una finestra WPF {#design-data}

Il testo che proviene da un binding di dati è vuoto nel design, perché il programma non è in esecuzione. Il designer mostra i valori che scrivi con il prefisso `d:`. Il programma li ignora.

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

- `d:DataContext` con `d:DesignInstance` fornisce ai binding un oggetto. Con `IsDesignTimeCreatable=True` il designer crea una `Person` e mostra i suoi valori. Senza, i testi associati restano vuoti.
- `d:` davanti a un'altra proprietà, come `d:Text`, ne imposta il valore solo nel design.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` riempie un elenco con elementi inventati. Si adattano ai binding del modello degli elementi o delle colonne.
- Un elemento come `<d:Button>` esiste solo nel design.

Una `ListBox`, una `ListView` o una `DataGrid` che trascini dal riquadro Casella degli strumenti riceve subito dati di esempio. Per disattivare questo comportamento, deseleziona **Mostra dati di esempio nei nuovi elenchi** in **Strumenti > Opzioni > Editor di testo > Editor WPF**.

### Cambiare le proprietà comuni sull'elemento {#suggested-actions}

Un elemento selezionato in una finestra WPF ha accanto una lampadina. Fai clic su di essa, oppure premi Ctrl+. (il tasto punto).

- **Proprietà comuni** contiene le proprietà che cambi più spesso, come `Text`, `FontSize` e `Margin`. Per un elenco, `ShowSampleData` attiva e disattiva i dati di esempio.
- **Associazione** associa una proprietà a dei dati. Scegli la proprietà, digita il percorso, come `Name`, e scegli **Associa**. **Rimuovi** elimina il binding.

Ho provato i valori di esempio e la lampadina in una finestra OpenAvalon, in una build di sviluppo su macOS con Apple silicon, tramite l'automazione dell'IDE, non con il mouse o la tastiera.

### Spostare un valore in una risorsa {#convert-to-resource}

Puoi trasformare il valore di un elemento in una risorsa della pagina e poi usarlo anche per altri elementi.

1. Seleziona l'elemento, ad esempio un pulsante con un `Background` rosso.
2. Nel riquadro Proprietà, fai clic con il pulsante destro sul nome della proprietà e scegli **Converti in nuova risorsa**.
3. Digita un nome, come `Accent`.

Il designer sposta il valore nelle risorse della finestra e vi fa riferimento:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Il comando è presente solo quando la proprietà è impostata dall'elemento stesso, e non per un binding o un valore che è già una risorsa. Il nome deve essere nuovo. La risorsa va nel file che stai modificando, non in `App.xaml`.

### Cambiare il modello di un controllo {#copy-template}

Un modello definisce come viene disegnato un controllo. Puoi partire da quello che il controllo ha ora: fai clic con il pulsante destro sul controllo nel design e scegli **Modifica modello > Modifica una copia**. Il designer scrive il modello nelle risorse della finestra, con i pennelli e gli stili che usa, e imposta il `Template` del controllo. Poi modificalo nello XAML.

Questo aggiunge molte righe: un pulsante riceve nove pennelli e un modello. I nomi hanno un numero, come `ButtonTemplate1`. Il designer rifiuta i modelli che provengono da `App.xaml`, da un altro file di risorse o da una libreria di controlli.

Un **Annulla** annulla entrambi i comandi. Ho provato entrambi in una finestra OpenAvalon, con una versione di prova della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE. I modelli erano quelli di un pulsante, una casella di controllo, una casella combinata modificabile e un dispositivo di scorrimento, e il programma si compilava ancora. Non ho provato Microsoft WPF, né i casi che il designer rifiuta per un modello.

### Windows Forms {#windows-forms}

I passaggi sono gli stessi con un form. Per un form, il riquadro Casella degli strumenti ha i gruppi che Visual Studio ha per Windows Forms, come **Controlli comuni** e **Contenitori**. Quando rilasci un controllo di un altro progetto della soluzione, il designer aggiunge il riferimento al progetto. Non l'ho provato. Un pulsante rilasciato diventa un campo `button1` e il codice che lo crea. Un `Text` modificato diventa una riga `button1.Text = "Clear";`, e un evento diventa una riga come `button1.Click += ClearClicked;`. Queste righe sono nel file `.Designer.cs` del form. In Visual Basic, il metodo riceve `Handles Button1.Click` invece di una riga del genere; non ho provato nemmeno questo. Una modifica tocca solo le proprie istruzioni in `InitializeComponent`, che sono nell'ordine in cui le scrive Visual Studio. Non ho confrontato il risultato con Visual Studio.

Un `Font` nel riquadro Proprietà si espande nell'elenco dei tipi di carattere installati, nella dimensione e negli stili, che sono [sempre visibili](#font-area). Quando un form indica un carattere non installato sul tuo computer, il designer mantiene quel nome. Non l'ho provato.

Puoi modificare le proprietà che un `ToolTip` o un `ErrorProvider` assegna agli altri controlli. Seleziona un controllo e il riquadro Proprietà le mostra con il nome del componente, ad esempio **ToolTip on toolTip1**. Un testo vuoto rimuove la descrizione comando. L'ho provato per un pulsante in un progetto C#, in una build di sviluppo su macOS con Apple silicon, tramite l'automazione dell'IDE. Gli sviluppatori di OpenDevelop dicono che funziona anche nei progetti Visual Basic.

**Immagini e testi del progetto.** Il designer mostra un'immagine, un testo o un'impostazione che il form prende dalle risorse o dalle impostazioni del progetto, come `Properties.Resources.logo`. Non è necessario compilare prima il progetto. Per scegliere un'immagine, seleziona un controllo come una `PictureBox` e fai clic su **...** accanto a `Image` nel riquadro Proprietà. Il menu elenca le immagini delle risorse del progetto. **Da file** inserisce un'altra immagine nelle risorse del form, e **(nessuna)** rimuove l'immagine. Se il progetto non ha immagini, il pulsante apre subito la finestra di dialogo dei file. Ho provato un'immagine e un testo in un progetto C#, in una versione di prova della 6.0.0 su macOS, tramite l'automazione dell'IDE. Non ho provato le impostazioni, **Da file** né Visual Basic.

![Un form con un nuovo pulsante selezionato e le sue proprietà](../../manual/images/designer-properties.png)

**Spostare, copiare e incollare.**

- Rilascia un controllo in un contenitore qualsiasi, come una cella di un `TableLayoutPanel` o un pannello di uno `SplitContainer`, oppure trascinalo da un contenitore all'altro. Il designer segnala il punto sotto il mouse.
- Un controllo incollato mantiene la sua dimensione, e un contenitore copiato mantiene il suo contenuto. Puoi incollare anche in un altro form.
- **Incolla** inserisce la copia nel contenitore che hai selezionato.

**Impostazioni, formati e maschere.** La riga **(ApplicationSettings)** nel riquadro Proprietà associa una proprietà a un'impostazione del progetto. Le righe `FormatString` di un elenco e `Mask` di una `MaskedTextBox` hanno un pulsante che apre una finestra di dialogo con le scelte abituali.

**Codice che hai modificato a mano.** Il designer può modificare o rimuovere in `InitializeComponent` il codice che nessun designer scrive, come `#if` o un ciclo. La sua barra di stato indica la prima riga di questo tipo. Tieni il tuo codice nel costruttore, dopo la chiamata a `InitializeComponent`, o in un altro metodo.

Ho provato queste funzioni in una versione di prova della 6.0.0 su macOS con un form C#, tramite l'automazione dell'IDE: un pulsante in un `Panel` e una casella di controllo in un `FlowLayoutPanel`, un pannello copiato con il suo pulsante in un altro contenitore, le due finestre di dialogo e l'avviso per un `#if`. Non ho provato il trascinamento con il mouse, gli altri contenitori, l'incollaggio in un altro form né **(ApplicationSettings)**.

**Modifiche dall'esterno.** Dalla versione 6.0.1, quando un altro programma modifica il form, il design mostra subito la modifica. Finché il codice ha un errore di sintassi, resta l'ultima immagine, attenuata, e la barra di stato indica il file e la riga. Il design ritorna quando il codice è corretto.

### Form creati per .NET Framework {#net-framework-forms}

.NET usa un carattere predefinito più grande di .NET Framework. Un programma mostra quindi un form più vecchio più grande di quanto dica il suo codice, e anche il designer lo mostra in quella dimensione. Lo vedi nel codice: `AutoScaleDimensions` è `6, 13` invece di `7, 15`.

- Aprire il form non modifica il file.
- La tua prima modifica scrive le nuove dimensioni e posizioni dell'intero form, e la barra di stato lo dice. Aspettati un grosso diff per ciascun form di questo tipo. Un **Annulla** annulla tutto.
- Questi form mantengono i loro numeri: i form localizzabili, i form derivati da un altro form, i form con un carattere proprio e tutti i form di un progetto per .NET Framework o con `ApplicationDefaultFont`.

Questo deriva dal codice del programma e dai suoi test. Non l'ho provato nell'IDE.

### Fare doppio clic su un controllo {#double-click}

Un doppio clic su un controllo nel design crea il gestore del suo evento predefinito, o lo trova, e apre il codice. In un form, funziona anche per un componente sotto il form, come l'evento `Tick` di un `Timer`.

In una finestra WPF, un pulsante ottiene `Click`, una casella di riepilogo `SelectionChanged`. Il testo di un `TextBlock`, una `Label`, una `TextBox` e una voce di menu si modifica invece direttamente sul posto. Cambia il testo di un pulsante nel riquadro Proprietà.

Questo deriva dal codice sorgente dei designer. Non l'ho provato con il mouse.

### Che cosa è stato provato {#what-was-tried}

In entrambi i designer il trascinamento e il clic di selezione sono stati eseguiti con un vero input del puntatore. La modifica della proprietà e l'evento sono stati eseguiti tramite le azioni di automazione dell'IDE, non con il mouse nel riquadro Proprietà.

## Se la visualizzazione di progettazione è vuota {#if-the-design-view-is-empty}

Compila prima la soluzione. Il designer carica il programma prodotto dalla compilazione, quindi un progetto mai compilato non ha nulla da mostrare.
