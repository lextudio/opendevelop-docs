# Componenti aggiuntivi

I componenti aggiuntivi aggiungono funzionalità a OpenDevelop, come un designer o un linguaggio. OpenDevelop ne include molti. **Gestione componenti aggiuntivi** ne installa altri e può anche aggiornarli e rimuoverli.

Aprilo con **Strumenti > Gestione componenti aggiuntivi**.

![Gestione componenti aggiuntivi](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Pubblica un componente aggiuntivo](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Gli elenchi {#the-lists}

Il gestore ha tre elenchi:

- **Installati** mostra i componenti aggiuntivi che hai installato. Seleziona **Mostra componenti aggiuntivi preinstallati** per vedere anche quelli forniti con OpenDevelop.
- **Disponibili** mostra i componenti aggiuntivi che puoi installare.
- **Aggiornamenti** mostra le versioni più recenti dei componenti aggiuntivi che hai.

Digita nella casella **Cerca** per restringere un elenco.

## Installare un componente aggiuntivo {#install-an-addin}

Seleziona un componente aggiuntivo in **Disponibili** e scegli **Installa**. Per installarne uno da un file, scegli **Installa da archivio** e seleziona il suo file `.odaddin` o `.addin`. Quando apri un file `.odaddin` con **File > Apri > File**, OpenDevelop chiede anche se installarlo; non l'ho provato. Una modifica ha effetto dopo il riavvio di OpenDevelop. Un componente aggiuntivo si disattiva con **Disabilita** e si rimuove con **Disinstalla**.

## Da dove provengono i componenti aggiuntivi {#where-addins-come-from}

Il gestore elenca i componenti aggiuntivi rilasciati su GitHub da repository che consideri attendibili. All'inizio OpenDevelop 6.0 considera attendibile `lextudio/opendevelop-addins`. Aggiungine altri in **Strumenti > Opzioni > Componenti aggiuntivi > Repository attendibili**, nella forma `owner/repository`. **Strumenti > Opzioni > Componenti aggiuntivi > Generale** contiene l'opzione per controllare automaticamente gli aggiornamenti.

Un componente aggiuntivo viene eseguito all'interno di OpenDevelop con tutti i tuoi diritti, quindi può fare tutto ciò che puoi fare tu. Considera attendibili solo i repository di cui conosci gli autori.

Un componente aggiuntivo che non supporta il tuo sistema viene rifiutato al momento dell'installazione, con un messaggio che indica i sistemi supportati.

## Componenti aggiuntivi del repository opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Il repository `lextudio/opendevelop-addins` pubblica i componenti aggiuntivi che non sono inclusi nel pacchetto di OpenDevelop, come un client HTTP, un profiler, il code coverage, i progetti C++ e il Workflow Designer. Sono meno stabili e ricevono meno supporto di quelli forniti con OpenDevelop. [Componenti aggiuntivi extra (anteprima)](extra-addins.md) li elenca e riporta che cosa si è visto provandoli.

## Scriverne uno tuo {#write-your-own}

Vedi la [guida all'estendibilità](../extensibility/README.md).
