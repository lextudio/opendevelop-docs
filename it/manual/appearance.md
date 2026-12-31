# Tipi di carattere, colori e temi

## Tema dell'IDE {#theme-of-the-ide}

Scegli il tema delle finestre e dei menu in **Strumenti > Opzioni > Generale > Tema dell'IDE**: Visual Studio Chiaro, Scuro o Blu.

Le barre del titolo della finestra e delle finestre di dialogo seguono il tema su Windows. Su Windows 10 sono soltanto chiare o scure. Su Linux lo seguono dove il desktop lascia scegliere al programma. Non l'ho provato.

Con il tema, anche la barra del titolo di una finestra di dialogo su macOS è chiara o scura.

Su macOS, **Strumenti > Opzioni > Generale > macOS Window** stabilisce se il menu si trova nella barra dei menu di macOS e se la finestra è traslucida.

## Domande e avvisi {#message-boxes}

Le finestre con domande e avvisi seguono il tema. Premi Y o N per rispondere a una domanda sì/no, e Ctrl+C per copiare il testo, ad esempio per una segnalazione di bug. Esc annulla, ma una domanda che ha solo **Sì** e **No** resta aperta. Non l'ho ancora provato.

## Carattere dell'editor {#editor-font}

Scegli il tipo di carattere e la dimensione in **Strumenti > Opzioni > Editor di testo > Generale**. La stessa pagina attiva le legature. Il carattere dell'editor non cambia menu e riquadri.

Il carattere predefinito è OpenMono, fornito con OpenDevelop, quindi non è necessario installarlo. Il terminale ha un proprio carattere, in **Strumenti > Opzioni > Generale > Terminale**.

Per usare un altro carattere, installalo prima nel sistema operativo:

- Windows: scegli **Installa** nel menu contestuale del file del carattere.
- macOS: apri il file in Libro Font.
- Linux: copia il file in `~/.local/share/fonts` ed esegui `fc-cache`.

Riavvia OpenDevelop se il carattere non è nell'elenco. Scegli un carattere a spaziatura fissa, altrimenti le colonne del codice non si allineano. I caratteri che il tipo di carattere non contiene, come quelli cinesi o le emoji, vengono mostrati con un altro carattere.

Tieni presente che

- Su Windows, OpenDevelop usa ClearType.
- Su macOS, OpenDevelop usa Core Text per il testo piccolo nell'editor, nei menu e nei riquadri.
- Su Linux, OpenDevelop usa FreeType. Se manca la libreria FreeType di sistema, OpenDevelop usa il renderer incorporato.

## Colori del codice {#colors-of-the-code}

**Strumenti > Opzioni > Editor di testo > Tema di sintassi** sceglie i colori del codice in tutti i file colorati, C# compreso. Scegli un tema per i temi chiari dell'IDE e uno per quelli scuri. L'editor passa dall'uno all'altro insieme all'IDE, e una nuova scelta ha effetto subito.

| Per | Temi |
|---|---|
| Temi chiari dell'IDE | AtomOneLight, HighContrastLight, Light, LightPlus (predefinito), QuietLight, SolarizedLight, VisualStudioLight |
| Tema scuro dell'IDE | Abbys, AtomOneDark, Dark, DarkPlus (predefinito), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Il tema colora anche i nomi noti al servizio di linguaggio, come classi, metodi, parametri e campi.

### I tuoi temi di sintassi {#your-own-syntax-themes}

I temi di sintassi personalizzati sono una novità della 6.0.0. Si trovano nella pagina **Strumenti > Opzioni > Editor di testo > Temi di sintassi personalizzati**. Ogni tema ha un nome e viene conservato finché non lo elimini. Compare in **Tema di sintassi** come "*name* (custom)", tra quelli chiari o tra quelli scuri.

Per cambiare alcuni colori di un tema che ti piace:

1. Scegli il tema in **Tema di sintassi**.
2. In **Temi di sintassi personalizzati**, scegli **Copia corrente** e dai un nome alla copia.
3. Scegli **Modifica colori**. Ogni voce, come Comment, Keyword o class name, ha un colore (`#RRGGBB`), una casella **Grassetto** e **Reimposta**. Un colore vuoto mantiene il colore del tema.
4. Scegli la copia in **Tema di sintassi**.

Per importare un tema da un altro editor, scegli **Importa** in **Temi di sintassi personalizzati** e dai un nome al tema. Ogni importazione crea un nuovo tema. L'importazione accetta:

| File | Note |
|---|---|
| `.vssettings` di Visual Studio | I colori del codice. Lo sfondo di Plain Text determina se è chiaro o scuro. I colori impostati su automatico provengono dal tema Visual Studio Chiaro o Scuro. |
| `.vstheme` di Visual Studio | Solo i colori dell'editor di testo. Il formato non ha il grassetto, quindi nulla è in grassetto. |
| Tema colori `.json` di VS Code | Il suo `type` determina se è chiaro o scuro. Un tipo di codice che il tema lascia senza colore riceve il colore di Light+ o Dark+, non il colore del testo normale. |

Un'estensione di VS Code (`.vsix`) non viene letta. Decomprimila e importa il file `.json` dalla sua cartella `themes`. Non viene letto nemmeno un file `.tmTheme`.

**Rinomina** ed **Elimina** sono nella stessa pagina; Elimina chiede prima conferma. Se elimini il tema in uso, l'editor torna a LightPlus o DarkPlus.

Questi passaggi sono stati verificati in una versione di prova della 6.0.0 su macOS tramite l'automazione dell'IDE, non a mano. La finestra **Modifica colori** stessa non è stata aperta.

**Strumenti > Opzioni > Editor di testo > Evidenziazione** cambia i colori intorno al codice: lo sfondo e il testo normale, la selezione, i numeri di riga, i marcatori e il righello di colonna. Il pulsante di importazione prende questi colori da un file `.vssettings` di Visual Studio e ignora i colori del codice. L'importazione non è stata provata.

Queste impostazioni cambiano solo i colori. Completamento, errori e navigazione non ne dipendono.

## Se un file non ha colori {#if-a-file-has-no-colors}

Il linguaggio di un file viene riconosciuto dalla sua estensione, quindi controlla prima quella. Una soluzione in Modalità con restrizioni ha solo una colorazione di base; vedi [Il tuo primo progetto](first-project.md#open-a-project-you-already-have).
