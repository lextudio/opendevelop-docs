<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Scrivi un semplice componente aggiuntivo

Aggiungi un tuo comando al menu "Strumenti" di OpenDevelop.

Questa è la guida passo passo **Scrivi un semplice componente aggiuntivo** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea il progetto del componente aggiuntivo {#create}

Scegli "OpenDevelop Extension", inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Guarda il comando {#look}

Apri HelloCommand.cs dal riquadro "Progetti". \[Contribution\] indica alla compilazione che la classe aggiunge qualcosa all'IDE. CommandConfiguration contiene il nome del comando e il suo menu. ExecuteCommandAsync viene eseguito quando l'utente sceglie il comando.

## 3. Cambia il messaggio {#change}

In ExecuteCommandAsync, sostituisci "Hello from" con un testo a tua scelta.

## 4. Prova il componente aggiuntivo {#run}

Premi F5. Si avvia un secondo OpenDevelop con il tuo componente aggiuntivo e con impostazioni proprie. Scegli il tuo comando nel suo menu "Strumenti".

Pulsante nell’IDE: **Avvia debug**

## 5. Debug del componente aggiuntivo {#breakpoint}

Fai clic nel margine a sinistra della riga che inizia con "string document" per impostare un punto di interruzione, e scegli di nuovo il tuo comando nel secondo OpenDevelop. Il primo mostra dove si è fermato.

## 6. Vai avanti {#more}

La guida mostra come aggiungere finestre degli strumenti, opzioni, funzioni dell'editor e testi in più lingue, e come pubblicare il tuo componente aggiuntivo.

[Apri la guida](../../../extensibility/getting-started.md)
