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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Il pacchetto viene ripristinato alla compilazione successiva. **Progetto > Ripristina pacchetti** scarica i pacchetti a cui un progetto fa riferimento senza compilare. Fino ad allora la scheda **Installati** indica "Not restored yet" per il pacchetto.

**Ripristina pacchetti** usa l'SDK scelto in **Strumenti > Opzioni > Generale > .NET SDK**. Non viene eseguito in [Modalità con restrizioni](workspace-trust.md). Ho provato entrambe le cose su macOS.

## Rimuovere o aggiornare un pacchetto {#remove-or-update-a-package}

La scheda **Installati** elenca i pacchetti del progetto. Premi **Rimuovi** su una riga per togliere un pacchetto; la sua riga viene rimossa dal file di progetto. La scheda **Aggiornamenti** elenca i pacchetti che hanno una versione più recente. Nella prova era vuota, quindi l'aggiornamento non è stato provato.

La finestra ha altre schede: **Recenti**, **Dipendenze**, **Consolida** e **Pacchetti centrali**. Non sono state provate.

## Origini dei pacchetti {#package-sources}

L'elenco a discesa sopra la casella di ricerca sceglie dove cercare. L'elenco è quello di **Strumenti > Opzioni > Gestione pacchetti > Origini pacchetti**. Seleziona **Includi prerelease** per vedere le versioni preliminari; non è stato provato.

## Il controllo delle firme {#signatures}

NuGet controlla la firma di un pacchetto prima di installarlo. Quando questo controllo non riesce sul tuo computer benché il pacchetto sia valido, puoi disattivarlo, su macOS e Linux: seleziona **Non verificare le firme dei pacchetti NuGet** in **Strumenti > Opzioni > Gestione pacchetti > Generale**. Senza il controllo nessuno si accorge di un pacchetto contraffatto o modificato, quindi lascialo attivo se non ne hai bisogno. Su Windows, NuGet controlla sempre. Non ho provato questa opzione.

## La console di Gestione pacchetti {#the-package-manager-console}

**Visualizza > Console di Gestione pacchetti** apre una scheda del riquadro **Terminale** chiamata "Package Manager Console" con il nome del progetto. Si è aperta e ha mostrato un prompt vuoto. Non è stato provato che cosa accetta.
