# Per iniziare

Questa guida crea un'estensione con un comando, la esegue e indica come proseguire.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Scrivi un semplice componente aggiuntivo](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Prima di iniziare {#before-you-start}

Ti servono:

- OpenDevelop 6.0.0 o successivo, che contiene l'API e i relativi strumenti di compilazione;
- il .NET 11 SDK.

Non ti serve il codice sorgente di OpenDevelop.

## Creare il progetto {#create-the-project}

In OpenDevelop, scegli **File > Nuovo > Soluzione** e seleziona il modello **OpenDevelop Extension**. Crea tre file:

| File | Scopo |
|---|---|
| Il file di progetto | Imposta `OpenDevelopUseExtensibility` e trova l'OpenDevelop installato rispetto al quale compilare |
| `ExtensionEntryPoint.cs` | Indica il nome dell'estensione, la sua versione e il suo autore |
| `HelloCommand.cs` | Un comando nel menu **Strumenti** |

Puoi anche partire da una copia dell'esempio [HelloCommand](../../extensibility/samples/HelloCommand). Gli esempi tengono le impostazioni di progetto condivise in [Directory.Build.props](../../extensibility/samples/Directory.Build.props), quindi copia anche quel file.

## Esaminare il comando {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` indica alla compilazione che questa classe aggiunge qualcosa all'IDE.
- `CommandConfiguration` indica come si chiama il comando e dove compare.
- `ExecuteCommandAsync` viene eseguito quando l'utente sceglie il comando.
- `Extensibility` è la via d'accesso a ogni parte dell'API. `Shell()` è una delle sue aree.

Non c'è alcun manifesto da scrivere. La compilazione crea il file `.addin` dalle tue classi `[Contribution]`.

## Eseguirlo e farne il debug {#run-and-debug-it}

Premi **F5** in OpenDevelop. Si avvia un secondo OpenDevelop con la tua estensione caricata e una configurazione propria, quindi le tue impostazioni normali non vengono toccate. Scegli **Strumenti > Say Hello**; il comando del modello ha un nome simile.

Senza l'IDE, compila il progetto e avvia OpenDevelop con la cartella di output:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Su Windows e Linux usa il percorso del tuo OpenDevelop.

## Se qualcosa non funziona {#if-something-does-not-work}

| Sintomo | Causa |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop non si trova nella posizione predefinita. Imposta `OPENDEVELOP_APP_PATH` sul suo eseguibile. |
| La compilazione trova OpenDevelop, ma non `OpenDevelop.Extensibility` | Quell'OpenDevelop è troppo vecchio. Installa la versione 6.0.0 o successiva. |
| Il comando manca dal menu | La classe non ha l'attributo `[Contribution]`, oppure la sua configurazione non ha un posizionamento. |

## Passi successivi {#next}

Leggi [Come funzionano le estensioni](concepts.md), poi la guida per la parte che ti serve.
