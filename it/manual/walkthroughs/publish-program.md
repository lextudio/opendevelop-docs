<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Pubblica un'app OpenAvalon

Crea un pacchetto del tuo programma che altri possano installare.

Questa è la guida passo passo **Pubblica un'app OpenAvalon** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Apri o crea il programma {#create}

Apri il tuo progetto OpenAvalon, oppure scegli File > Nuovo > Soluzione e poi "OpenAvalon WPF Application".

## 2. Controlla che funzioni {#run}

Premi F5 e prova il programma. Poi chiudilo.

## 3. Avvia la procedura guidata {#wizard}

Seleziona il progetto nel riquadro "Progetti" e premi questo pulsante, oppure fai clic con il pulsante destro sul progetto e scegli "Pubblica". Scegli che cosa ricevono gli altri: un pacchetto .msix si crea su Windows, un .app o .dmg su macOS, un pacchetto .deb su Linux e macOS.

Pulsante nell’IDE: **Pubblica**

## 4. Descrivi l'applicazione {#about}

Inserisci il nome, l'ID applicazione e la versione. L'ID resta lo stesso per tutte le versioni, per esempio com.example.myapp. Questi valori vengono salvati nel file di progetto. Per un pacchetto Linux inserisci anche il manutentore.

## 5. Decidi sulla firma {#sign}

Un pacchetto firmato si installa senza avvisi. Serve un certificato per Windows o un Developer ID di Apple per macOS. Puoi omettere la firma mentre provi la procedura guidata.

## 6. Ottieni il pacchetto {#result}

L'ultima pagina crea il pacchetto. "Mostra nella cartella" porta al file. La pagina mostra anche il comando, che puoi usare nei tuoi script.

## 7. Provalo su un altro computer {#try}

Installa il pacchetto su un computer senza .NET SDK. Prima di pubblicare di nuovo, aumenta la versione.

## Altre informazioni {#read-more}

- [Publish a program](../../../manual/publishing.md)
