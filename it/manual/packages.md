# Pacchetti NuGet

Un pacchetto NuGet è una libreria che aggiungi a un progetto. OpenDevelop aggiunge, aggiorna e rimuove i pacchetti nella finestra **Gestisci pacchetti** e scrive il risultato nel file di progetto.

Questi passaggi sono stati provati su macOS con un progetto Windows Forms e l'origine pacchetti nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Usa un pacchetto NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Aggiungere un pacchetto {#add-a-package}

1. Seleziona il progetto nel riquadro **Progetti**.
2. Scegli **Progetto > Gestisci pacchetti**. La finestra si apre con la scheda **Disponibili** e un elenco di pacchetti popolari.
3. Digita un nome nella casella di ricerca e premi Invio, oppure scegli un pacchetto dall'elenco. Il pannello a destra mostra i dettagli del pacchetto selezionato, come autore, versione, licenza e dipendenze.
4. Premi **Aggiungi** sulla riga del pacchetto.

![La finestra Gestisci pacchetti con la scheda Disponibili](../../manual/images/manage-packages.png)

OpenDevelop aggiunge una riga al file di progetto, ad esempio:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Il pacchetto viene ripristinato alla compilazione successiva. **Progetto > Ripristina pacchetti** scarica i pacchetti a cui un progetto fa riferimento senza compilare. Fino ad allora la scheda **Installati** indica "Not restored yet" per il pacchetto.

**Ripristina pacchetti** usa l'SDK scelto in **Strumenti > Opzioni > Generale > .NET SDK**. Non viene eseguito in [Modalità con restrizioni](workspace-trust.md). Ho provato entrambe le cose su macOS.

## Rimuovere o aggiornare un pacchetto {#remove-or-update-a-package}

La scheda **Installati** elenca i pacchetti del progetto. Premi **Rimuovi** su una riga per togliere un pacchetto; la sua riga viene rimossa dal file di progetto. La scheda **Aggiornamenti** elenca i pacchetti che hanno una versione più recente. Nella prova era vuota, quindi l'aggiornamento non è stato provato.

La finestra ha altre schede: **Recenti**, **Dipendenze**, **Consolida** e **Pacchetti centrali**. Non sono state provate.

## Pacchetti dell'intera soluzione {#solution-packages}

Dalla versione 6.0.1, **Gestisci pacchetti** funziona anche su tutti i progetti insieme. Seleziona la soluzione nel riquadro **Progetti**, fai clic destro su di essa e scegli **Gestisci pacchetti...**. Funziona sui progetti in stile SDK. Una soluzione con un solo progetto vale come quel progetto.

- **Installati** ha una riga per ogni pacchetto, con la versione più alta usata da un progetto. I dettagli elencano i progetti e le relative versioni.
- **Aggiornamenti** elenca un pacchetto non appena un progetto è rimasto indietro. **Aggiorna tutto** aggiorna tutti i progetti rimasti indietro.
- **Gestisci** su una riga elenca i progetti, ciascuno con una casella di controllo. In **Installati** e **Disponibili**, un segno di spunta indica che il progetto ha il pacchetto: selezionalo per installare il pacchetto, deselezionalo per rimuoverlo. Un progetto che ha il pacchetto mantiene la sua versione. Per cambiare la versione, usa **Aggiornamenti** o **Consolida**. In **Aggiornamenti** puoi selezionare solo i progetti che hanno una versione precedente.

Se la soluzione tiene le versioni in `Directory.Packages.props`, un aggiornamento modifica la versione condivisa. Vale quindi anche per i progetti che non hai selezionato, che vengono ripristinati alla compilazione successiva. Un progetto con `VersionOverride` modifica solo la propria versione. Queste versioni compaiono anche nel gestore pacchetti, nel riquadro **Progetti** e nel riquadro **Proprietà**.

Un progetto con più voci `PackageReference` per uno stesso pacchetto, per esempio una per ogni framework di destinazione, non viene aggiornato. Il messaggio dice di modificare il file di progetto. `packages.config` non è supportato qui.

## Mentre è in corso un'operazione {#package-operations}

Dalla versione 6.0.1, la riga in fondo alla finestra indica che cosa sta succedendo, con una barra di avanzamento sopra. Nomina ogni modifica e il suo numero, per esempio **Aggiornamento di Serilog a 4.4.2 in Lib (2 di 4)**. Prima vengono modificati tutti i progetti, poi vengono ripristinati insieme. Durante il ripristino, la riga mostra il tempo e l'ultima riga dell'output.

Premi **Annulla** accanto alla riga, oppure Esc, per interrompere. Ciò che a quel punto è già ripristinato resta, il resto torna com'era. La chiusura della finestra non annulla.

Se un progetto non può essere ripristinato, il suo file torna com'era prima, come in Visual Studio. Gli altri progetti restano modificati. In `Directory.Packages.props`, le versioni usate dal progetto non riuscito tornano indietro, per tutti i progetti. OpenDevelop non sovrascrive un file che ha altre modifiche, e il messaggio lo segnala.

## Origini dei pacchetti {#package-sources}

L'elenco a discesa sopra la casella di ricerca sceglie dove cercare. L'elenco è quello di **Strumenti > Opzioni > Gestione pacchetti > Origini pacchetti**. Seleziona **Includi prerelease** per vedere le versioni preliminari; non è stato provato.

## Il controllo delle firme {#signatures}

NuGet controlla la firma di un pacchetto prima di installarlo. Quando questo controllo non riesce sul tuo computer benché il pacchetto sia valido, puoi disattivarlo, su macOS e Linux: seleziona **Non verificare le firme dei pacchetti NuGet** in **Strumenti > Opzioni > Gestione pacchetti > Generale**. Senza il controllo nessuno si accorge di un pacchetto contraffatto o modificato, quindi lascialo attivo se non ne hai bisogno. Su Windows, NuGet controlla sempre. Non ho provato questa opzione.

## La console di Gestione pacchetti {#the-package-manager-console}

**Visualizza > Console di Gestione pacchetti** apre una scheda del riquadro **Terminale** chiamata "Package Manager Console" con il nome del progetto. Si è aperta e ha mostrato un prompt vuoto. Non è stato provato che cosa accetta.
