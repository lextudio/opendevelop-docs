# PowerShell

Il componente aggiuntivo PowerShell aggiunge completamento, controlli, formattazione, guida, esecuzione e debug per gli script PowerShell.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md).

## Che cosa serve {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 o versione successiva (`pwsh`). Il componente aggiuntivo include PowerShell Editor Services, che fornisce il completamento e i controlli. Se `pwsh` è installato dove OpenDevelop non lo trova, sceglilo in **Strumenti > Opzioni > PowerShell**.

## Scrivere uno script {#write-a-script}

Apri un file `.ps1`, `.psm1` o `.psd1`. Ottieni completamento, navigazione e i risultati di PSScriptAnalyzer nell'**Elenco errori**. Il menu di scelta rapida dell'editor contiene anche **Show PowerShell Help** ed **Expand PowerShell Aliases**.

**Format Document** segue lo stile e le opzioni di **Strumenti > Opzioni > PowerShell**. La stessa pagina contiene gli argomenti dei tuoi script e il file delle impostazioni di PSScriptAnalyzer.

## Esecuzione e debug {#run-and-debug}

- **Debug > Run PowerShell Script** esegue lo script nel terminale.
- **F8** esegue le righe selezionate.
- **Debug > Debug PowerShell Script** ne esegue il debug. Lo script viene eseguito in una console PowerShell nel terminale, dove puoi digitare comandi mentre è in pausa.

## Test Pester {#pester-tests}

In un file denominato `*.Tests.ps1`, **Run Pester Tests** esegue il blocco `Describe`, `Context` o `It` in corrispondenza del cursore, o l'intero file. **Debug Pester Tests** fa lo stesso nel debugger. Entrambi richiedono Pester 5 o versione successiva.

## Che cosa è stato provato {#what-was-tried}

Gli sviluppatori hanno installato il componente aggiuntivo con Gestione componenti aggiuntivi in OpenDevelop 6.0.2 su Ubuntu (ARM64) e hanno visto il completamento in un file `.ps1` con PowerShell installato. Il debug e i test Pester non sono stati provati con questa release. Io non ho provato questo componente aggiuntivo.
