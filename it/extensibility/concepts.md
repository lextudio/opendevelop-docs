# Come funzionano le estensioni

Cinque idee spiegano la maggior parte dell'API.

## 1. I contributi si dichiarano, non si registrano {#1-contributions-are-declared-not-registered}

Un'estensione è composta da classi e proprietà statiche contrassegnate con `[Contribution]`: comandi, finestre degli strumenti, impostazioni e così via. Esattamente una classe deriva da `Extension` e descrive l'estensione nel suo insieme:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Il primo argomento è l'identità dell'estensione. Mantienilo uguale in ogni versione, perché OpenDevelop lo usa per riconoscere gli aggiornamenti.

La compilazione legge le configurazioni e le scrive nel manifesto `.addin`. OpenDevelop può quindi mostrare le tue voci di menu senza caricare il tuo codice. Questo ha una conseguenza: una configurazione viene valutata in fase di compilazione, quindi non deve dipendere da nulla che sia noto solo in fase di esecuzione.

## 2. Un'estensione viene eseguita in un processo proprio {#2-an-extension-runs-in-its-own-process}

Per impostazione predefinita, OpenDevelop avvia la tua estensione in un processo separato la prima volta che viene usato uno dei suoi contributi. Se l'estensione si arresta in modo anomalo, l'IDE continua a funzionare.

Imposta `RequiresInProcessHosting = true` in `ExtensionConfiguration` solo se ti serve qualcosa che funziona soltanto nel processo dell'IDE, come un tipo di progetto o una vista di designer. In tal caso rinunci a quella protezione.

L'API è la stessa in entrambi i casi.

## 3. Tutto è asincrono {#3-everything-is-asynchronous}

Ogni chiamata all'IDE restituisce un `Task` e accetta un `CancellationToken` come ultimo parametro. Il tuo codice viene eseguito su un thread in background e mai sul thread dell'interfaccia utente dell'IDE.

- Passa avanti il token che hai ricevuto.
- Non bloccare con `.Result` o `.Wait()`.

## 4. Ricevi istantanee e apporti le modifiche in batch {#4-you-get-snapshots-and-you-change-things-in-batches}

L'API non ti dà mai un oggetto attivo dell'IDE. Leggi un'*istantanea*, una copia immutabile di un documento o di un progetto in un dato momento. Per modificare qualcosa, invii un *batch* che fa riferimento all'istantanea:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Se l'utente ha digitato qualcosa dopo che hai acquisito l'istantanea, il batch fallisce nel suo insieme e non modifica nulla. Controlla `response.Succeeded`, acquisisci una nuova istantanea e riprova, se ha senso.

## 5. I vincoli sono dati {#5-constraints-are-data}

`EnabledWhen` e `VisibleWhen` decidono quando un comando è disponibile. Sono descrizioni che l'IDE valuta da sé, non codice tuo, quindi la tua estensione non deve essere caricata:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combina i vincoli con `&`, `|` e `!`. `ClientContextKey` elenca i valori che puoi verificare.

## Le aree dell'API {#the-areas-of-the-api}

All'interno di un contributo, `Extensibility` porta a queste aree:

| Area | A che cosa serve |
|---|---|
| `Shell()` | Richieste, finestre di dialogo, selettori di file, avanzamento, Appunti, finestre degli strumenti |
| `Documents()` | Aprire, salvare e chiudere file, ed eventi dei documenti |
| `Editor()` | Il testo, la selezione e le opzioni degli editor aperti, e le modifiche |
| `Workspaces()` | [La soluzione e i suoi progetti](projects.md) |
| `Views()` | Canali del riquadro Output |
| `Languages()` | Diagnostica e server di linguaggio |
| `Settings()` | Lettura e scrittura delle impostazioni |
| `Configuration()` | Dati che la tua estensione memorizza per sé |

## I tuoi servizi {#your-own-services}

Esegui l'override di `InitializeServices` nella classe `Extension` per registrare servizi. I contributi li ricevono tramite i propri costruttori:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versioni {#versions}

L'API ha una versione propria, la *versione del contratto*, indipendente dalla versione di OpenDevelop. Una nuova versione secondaria aggiunge soltanto all'API. Una nuova versione principale può rimuoverne o modificarne delle parti. Un'estensione viene eseguita su ogni OpenDevelop con la stessa versione principale e almeno la versione secondaria con cui è stata compilata. Altrimenti OpenDevelop la disabilita e ne spiega il motivo all'utente. Compila quindi con la versione di OpenDevelop più vecchia che vuoi supportare.

Questa promessa non riguarda:

- l'[API sperimentale](#experimental-api) descritta di seguito
- le classi proprie dell'IDE, come quella indicata da un `HostContribution`. Sono destinate alle estensioni con `RequiresInProcessHosting` e possono cambiare in ogni versione di OpenDevelop.
- i nomi che scrivi come testo: i percorsi di `CommandPlacement.AtPath` e le risorse immagine come `Icons.16x16.FindIcon`. Usa `CommandPlacement.KnownPlacements` e `ImageMoniker.KnownValues` dove puoi.

### API sperimentale {#experimental-api}

Alcuni tipi e membri non offrono alcuna promessa di compatibilità. Il compilatore segnala un errore quando li usi, e il [riferimento API](../../extensibility/reference/README.md) li elenca con il contrassegno **Experimental**:

| Errore | Che cosa contrassegna |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, che aggiunge designer visuali. Lo usano solo i designer propri di OpenDevelop, perché la sua forma cambia ancora. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` e alcuni altri membri, che l'IDE stesso implementa e chiama. Le estensioni non ne hanno bisogno. |
| `ODEXT003` | API propria di OpenDevelop, per la quale VisualStudio.Extensibility non ha nulla di simile. La sua forma non è ancora definitiva. |

Possono cambiare o scomparire in qualsiasi versione, comprese quelle secondarie. Se vuoi distribuire un designer, [apri una issue](https://github.com/lextudio/OpenDevelop/issues) e dicci che cosa ti serve.
