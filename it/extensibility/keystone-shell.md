# Keystone Shell: prodotti costruiti sull'host di OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell è un esperimento che riduce OpenDevelop a prodotti autonomi. Un prodotto è la finestra di OpenDevelop con il suo caricatore di componenti aggiuntivi, con un nome e un'icona propri, solo le parti dell'IDE di cui ha bisogno e una o più estensioni. Visual Studio aveva la stessa idea nella sua shell isolata. "Keystone Shell" è un nome in codice, come Keystone stesso.

Questa pagina spiega come funziona e perché. Non dice come costruire un prodotto, perché per questo non esiste ancora un SDK.

::: warning Stato
Lo standard è una bozza ed è sperimentale per tutta la serie 6.x. Esistono tre prodotti ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) e [OpenProbe](../tools/openprobe.md)), che ho compilato e provato solo in locale su macOS con Apple silicon. Non c'è nulla da scaricare, e Windows e Linux non sono stati provati.
:::

## L'idea {#the-idea}

Alcune delle cose che fa OpenDevelop sono utili anche senza un IDE intorno: gestire contenitori, leggere una libreria compilata, eseguire il profiling di un programma. Invece di scrivere una seconda app per ciascuna, l'estensione che svolge il lavoro è la stessa che carica l'IDE. Il prodotto aggiunge soltanto un nome, un'icona e un elenco.

Ne discendono quattro regole:

- **Un'estensione, due case.** Un prodotto non contiene codice di funzionalità. Le sue funzionalità vivono in estensioni che si caricano senza modifiche anche nell'IDE, e un'estensione non chiede mai in quale prodotto è in esecuzione. Chiede se una funzionalità è presente.
- **Solo Keystone.** Le estensioni di un prodotto usano solo l'[API di Keystone](concepts.md). Il vecchio sistema di componenti aggiuntivi espone i meccanismi interni dell'host, e uno standard costruito su di esso li congelerebbe.
- **Parti su richiesta.** Un prodotto mostra le finestre dell'host che elenca e nient'altro. Una parte aggiunta da un host successivo è disattivata nei prodotti esistenti, quindi aggiornare l'host non aggiunge mai loro un menu.
- **Nessuno stato condiviso.** Un prodotto ha una propria cartella delle impostazioni, una propria identità a istanza singola, una propria cartella temporanea e un proprio identificatore di bundle macOS. Non legge né scrive mai le impostazioni di OpenDevelop, quindi i due possono essere eseguiti affiancati.

## Che cos'è un prodotto {#what-a-product-is}

Un prodotto è una cartella con un file `product.json` nella radice dell'applicazione. L'host lo legge prima di ogni altra cosa, schermata iniziale compresa. Senza di esso, l'host è OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` è un nome in notazione DNS inversa. La cartella delle impostazioni, l'identità a istanza singola e l'identificatore di bundle ne derivano, quindi non cambia mai.
- `name`, `version`, `publisher` e `icon` sono usati nella barra del titolo, nel menu di macOS, nelle finestre di messaggio e nella finestra Informazioni su. Non esiste un nome di riserva: un prodotto che non ne ha uno non viene compilato.
- `extensions` elenca esattamente le estensioni che vengono caricate. Qualsiasi altra cosa nella cartella viene ignorata.
- `workspace` è l'area di lavoro più grande che il prodotto può aprire: `none`, `folder` o `solution`. L'host non accetta ancora `solution`.
- `updates` è facoltativo. Senza di esso, il prodotto non controlla mai gli aggiornamenti e non usa mai il feed di OpenDevelop.

## Parti {#parts}

Una parte è un pezzo con un nome delle finestre proprie dell'host. Un prodotto nomina le parti, mai percorsi di menu o nomi di classi, quindi l'host può spostare liberamente menu e riquadri. La prima versione ha queste:

| Parte | Che cosa aggiunge |
|---|---|
| (sempre) | La finestra, la barra di stato e i menu File > Esci, Visualizza, Finestra e Aiuto > Informazioni su |
| `options` | Strumenti > Opzioni |
| `themes` | La scelta del tema. Senza, il prodotto segue il sistema |
| `terminal` | Il riquadro Terminale |
| `output` | Il riquadro Output |
| `editor` | Documenti di testo e i menu Modifica, Formato e Cerca |
| `folders` | Apri cartella, Visualizzazione cartella e Attendibilità area di lavoro. Richiede `editor` |
| `decompiler` | Il browser degli assembly e il decompilatore del componente aggiuntivo ILSpy, con le voci di menu di ILSpy. Richiede `editor` |

Anche `properties`, `errors`, `projects` e `debugger` sono nominate nello standard, ma l'host non le implementa ancora. Un nome che l'host non conosce interrompe l'avvio con un messaggio.

Un menu senza voci non viene mostrato. Un menu a cui un'estensione elencata aggiunge voci viene mostrato, anche quando è un menu dell'host che il prodotto altrimenti non avrebbe, come Analisi in OpenProbe.

## Che cosa carica l'host {#what-the-host-loads}

L'host carica solo i componenti aggiuntivi che stanno dietro le parti elencate e le estensioni elencate. I tre componenti aggiuntivi che appartengono all'host stesso vengono filtrati per parte. Che cosa aggiunge un'estensione è affar suo.

Un'estensione può dipendere da un componente aggiuntivo che appartiene a una parte che il prodotto esclude. Il Profiler, ad esempio, dipende dal componente aggiuntivo degli unit test per il comando **Profile Selected Tests**. L'host carica allora l'estensione senza quel componente aggiuntivo e tralascia i riferimenti a esso. Si parla di dipendenza esonerata. I comandi che richiedono la parte mancante devono essere nascosti.

## Richiedere una parte {#asking-for-a-part}

Un'estensione che usa una parte assente riceve una `ExtensibilityUnavailableException` che nomina la parte. Non succede mai semplicemente nulla in silenzio. Per nascondere un comando in un prodotto privo di una parte, usa il vincolo di attivazione:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Legge il valore di contesto `Shell.AbsentParts`, che elenca le parti escluse da un prodotto. Nell'IDE ci sono tutte le parti, quindi il comando compare come prima. `ShellPart` è un'API propria di OpenDevelop, senza corrispettivo nel modello di estensibilità di Visual Studio, quindi è sperimentale e porta la diagnostica `ODEXT003`.

## Perché sono grandi {#why-they-are-big}

Un prodotto compilato finora occupa da 180 a 200 MB decompresso e circa 50 MB compresso. Circa 24 MB sono il runtime .NET che il prodotto include. OpenDevelop stesso occupa 922 MB.

| App | Parti | Decompresso | Compresso |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` e il Profiler | 180 MB | 48 MB |

Queste sono build per macOS su Apple silicon ottenute da una build di debug dell'host. La maggior parte del risparmio viene da ciò che non viene mai caricato: .NET carica un assembly solo quando viene compilato un metodo che lo usa, quindi un host senza progetti non ha bisogno di Roslyn, MSBuild o NuGet, purché nessun percorso di avvio li tocchi. All'interno di un assembly non viene rimosso nulla. L'host trova i tipi per nome da manifesti e XAML, quindi il linker IL e Native AOT non sono applicabili.

## Che cosa manca {#what-is-not-done}

- Windows e Linux. Lo script di creazione dei pacchetti è scritto per questi sistemi ma non vi è stato eseguito.
- Un SDK per i prodotti: un tipo di progetto con controlli in fase di compilazione, F5, creazione dei pacchetti e una verifica di conformità. Oggi un prodotto si impacchetta con uno script del repository di OpenDevelop.
- Le parti che sono soltanto nominate nello standard.
- Nessuna release compila un prodotto, e lo schema non è congelato. Lo sarà dopo che vi sarà stato costruito sopra un secondo prodotto diverso.

## Vedi anche {#see-also}

- [Come funzionano le estensioni](concepts.md)
- [Strumenti autonomi](../tools/README.md): che cosa fanno i tre prodotti.
- La nota di progettazione [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) nel repository di OpenDevelop, che è il testo di riferimento.
