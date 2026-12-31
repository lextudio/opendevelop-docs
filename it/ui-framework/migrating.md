# Migrare un programma WPF o Windows Forms

Per molti programmi la migrazione a [OpenAvalon](openavalon.md) è una riga nel file di progetto. Questa pagina la esegue in OpenDevelop con due piccoli esempi. Le immagini sono di macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Esegui un programma WPF o Windows Forms su ogni sistema](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Prima di iniziare {#before-you-start}

- Usa OpenDevelop 6.0.0 o più recente.
- Esegui il commit del tuo lavoro, così puoi tornare indietro.
- Il file di progetto deve essere in stile SDK: la sua prima riga indica un `Sdk`. [Converti prima un vecchio progetto](../manual/projects.md#sdk-style) su Windows.
- Il progetto deve avere come destinazione .NET 10 o .NET 11. Se ha come destinazione .NET Framework o un .NET precedente, aggiornalo prima su Windows e verifica che funzioni ancora.
- Cerca le parti indicate in [Che cosa richiede più lavoro](#what-needs-more-work).

## WPF {#wpf}

L'esempio è [TipCalculator](../../ui-framework/samples/TipCalculator), una finestra con una casella di testo, un dispositivo di scorrimento e data binding.

### 1. Aprire il progetto {#1-open-the-project}

Scegli **File > Apri > Progetto/soluzione** e seleziona `TipCalculator.csproj`. Su macOS e Linux, la vista di progettazione di `MainWindow.xaml` dice che non può mostrare un progetto per il WPF di Microsoft:

![La vista di progettazione dice che il progetto usa il WPF di Microsoft, che funziona solo su Windows](../../ui-framework/images/wpf-before.png)

Lì non riesce nemmeno **Compila > Compila soluzione**. Il riquadro **Elenco errori** dice che un progetto destinato a Windows non può essere compilato su questo sistema operativo. Su Windows funzionano entrambi.

### 2. Cambiare l'SDK {#2-change-the-sdk}

Fai clic con il pulsante destro sul progetto nel riquadro **Progetti** e scegli **Modifica file di progetto**. Cambia la prima riga e nient'altro:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Salva il file. OpenDevelop ricarica il progetto.

![Il file di progetto con la nuova prima riga e, sotto, gli errori dell'ultima compilazione](../../ui-framework/images/wpf-project-file.png)

Il framework di destinazione resta `net10.0-windows`, e resta anche `UseWPF`. Il programma viene comunque eseguito su tutti i sistemi.

### 3. Compilare e guardare la finestra {#3-build-and-look-at-the-window}

Scegli **Compila > Compila soluzione**. La prima compilazione scarica OpenAvalon. La vista di progettazione di `MainWindow.xaml` mostra quindi la finestra, e la riga sotto di essa indica OpenAvalon:

![La vista di progettazione mostra la finestra del calcolatore delle mance](../../ui-framework/images/wpf-after.png)

### 4. Eseguirlo {#4-run-it}

Scegli **Debug > Esegui senza debugger**. I file XAML e C# sono ancora gli stessi di prima.

## Windows Forms {#windows-forms}

L'esempio è [Notes](../../ui-framework/samples/Notes), un form con una casella di testo, un pulsante e un elenco. I passaggi sono gli stessi, ed è la stessa riga:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` e il framework di destinazione restano invariati.

Dopo la compilazione, la vista di progettazione mostra il form:

![La vista di progettazione mostra il form del programma di note](../../ui-framework/images/winforms-after.png)

## Soluzioni con più progetti {#solutions-with-several-projects}

Scrivi la versione una sola volta, in un file `global.json` nella cartella della soluzione:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

I progetti usano quindi `Sdk="OpenAvalon.Sdk"` senza versione. Se hai già un `global.json`, aggiungi la parte `msbuild-sdks`. Cambia ogni progetto che usa WPF o Windows Forms. I progetti che non usano né l'uno né l'altro restano invariati.

## Se l'editor mostra ancora errori {#if-the-editor-still-shows-errors}

Compila la soluzione. L'editor può segnalare come errori i tipi del nuovo SDK e altri nomi finché una compilazione non ha scaricato i pacchetti e creato il codice mancante.

## Che cosa richiede più lavoro {#what-needs-more-work}

Un programma che si compila non è finito. Queste parti dipendono da Windows, quindi esaminale una per una:

| Il tuo programma usa | Che cosa aspettarsi |
|---|---|
| Funzioni di Windows tramite `DllImport`, handle di finestra (`HWND`) o COM | Non esistono su macOS e Linux. Sostituiscile, oppure chiamale solo su Windows. |
| `D3DImage`, Direct3D o controlli nativi all'interno di una finestra | Non portabili. Prevedi un sostituto. |
| Stampa in un programma WPF | Usa CUPS su macOS e Linux. Testala con i tuoi documenti. |
| Stampa in un programma Windows Forms | Funziona solo su Windows. Da 12.0.0-preview.225, l'anteprima di stampa si apre anche su macOS e Linux, ma lì il suo pulsante **Print** non riesce. |
| `NotifyIcon`, un'icona nell'area di notifica | Il programma viene eseguito su macOS e Linux, ma lì non compare alcuna icona. Non farne l'unico modo per aprire o chiudere una finestra. |
| `RenderTargetBitmap`, ad esempio per salvare una finestra come immagine | Ha funzionato in un piccolo programma su macOS. Testalo sugli altri sistemi. |
| Lettori dello schermo e altri strumenti di accessibilità | Parziali su Windows e macOS, e per ora nulla su Linux. |
| Librerie di altre aziende | Molte funzionano senza modifiche. Testa ciascuna, soprattutto se chiama direttamente Windows. |
| Percorsi dei file | Usa `Path.Combine`. Sulla maggior parte dei sistemi Linux i nomi dei file distinguono maiuscole e minuscole. |

[Che cosa offre OpenAvalon](openavalon.md#what-openavalon-provides) riporta lo stato di ogni parte.

Poi testa il programma su ogni sistema che vuoi supportare.

Se qualcosa funziona con la versione di Microsoft e qui no, [apri un'issue](README.md#getting-help) con un piccolo programma che lo mostri.

Ho provato entrambi gli esempi in una versione di prova della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE: con .NET 11 si sono compilati, aperti nel designer e avviati. Con .NET 10 si sono compilati e avviati. Questo con 12.0.0-preview.220. Con 12.0.0-preview.242 li ho solo compilati. Non ho provato Windows e Linux.
