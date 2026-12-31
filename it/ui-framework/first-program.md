# Il tuo primo programma OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Questa pagina crea una piccola finestra e la esegue. I passaggi sono gli stessi su Windows, macOS e Linux.

Serve OpenDevelop 6.0.0 o più recente e il .NET 10 SDK o successivo; vedi [Installare OpenDevelop](../manual/installation.md). I pacchetti vengono da nuget.org, quindi non c'è altro da configurare. [OpenAvalon](openavalon.md) spiega che cos'è il framework.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Il tuo primo programma WPF](../manual/walkthroughs/first-wpf-program.md), [Mostra dati in una finestra WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Creare il progetto {#create-the-project}

1. Scegli **File > Nuovo > Soluzione**.
2. Digita `openavalon` nella casella di ricerca e seleziona la **WPF Application** C# di OpenAvalon.
3. Inserisci il nome di progetto `HelloWpf` e scegli una posizione.
4. Imposta l'opzione **Framework** sulla versione di .NET che hai.
5. Scegli **Crea**.

## Usare invece un progetto WPF di Microsoft {#switch-to-librewpf}

L'altro modello **WPF Application** crea un progetto per il WPF di Microsoft, che funziona solo su Windows. Basta una riga per cambiarlo: fai clic con il pulsante destro sul progetto nel riquadro **Progetti**, scegli **Modifica file di progetto** e cambia la prima riga da `<Project Sdk="Microsoft.NET.Sdk">` in:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Il numero dopo la barra è la versione. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) elenca quelle più recenti. [Migrare un programma](migrating.md) contiene altre informazioni su questo.

## Aggiungere del testo {#add-some-text}

Apri `MainWindow.xaml` e sostituisci le ultime righe, da `Title` in poi, con queste:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Compilare ed eseguire {#build-and-run}

1. Scegli **Compila > Compila soluzione**. La prima compilazione scarica i pacchetti e può richiedere alcuni minuti.
2. Seleziona la scheda **Progettazione** di `MainWindow.xaml`. Mostra la finestra con il tuo testo:

   ![La vista di progettazione mostra la finestra con il suo testo](../../ui-framework/images/first-program.png)

3. Scegli **Debug > Esegui senza debugger**. La finestra si apre.

Fino alla prima compilazione, l'editor può segnalare come errori i tipi WPF e altri nomi. La compilazione scarica i pacchetti e crea il codice mancante, dopodiché le segnalazioni scompaiono.

## Passaggi successivi {#next-steps}

- [Migrare un programma che hai già](migrating.md).
- [Modificare il codice](../manual/editor.md) e [Debug](../manual/debugging.md) funzionano come per qualsiasi altro progetto.

Ho provato un progetto di questo modello in una versione di prova della 6.0.0 su macOS con Apple silicon e .NET 11, tramite l'automazione dell'IDE: si è aperto nel designer e si è avviato. Ho creato il progetto dalla riga di comando, non nella finestra di dialogo. Con OpenAvalon 12.0.0-preview.242 l'ho solo compilato su macOS. Su Windows, un nuovo progetto è stato compilato e avviato con 12.0.0-preview.225. Non ho provato Linux.
