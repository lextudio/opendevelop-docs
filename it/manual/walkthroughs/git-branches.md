<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Unisci i branch in Git

Lavora su due branch, uniscili e risolvi un conflitto.

Questa è la guida passo passo **Unisci i branch in Git** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Apri un repository per esercitarti {#open}

Apri una soluzione in un repository Git in cui puoi fare prove, con tutto già in un commit. La guida "Conserva le versioni con Git" mostra come crearne uno.

## 2. Crea un branch {#branch}

Fai clic con il pulsante destro sul commit più recente, scegli "Crea branch" e chiama il branch idea. OpenDevelop mostra nel grafico il branch in cui ti trovi.

Pulsante nell’IDE: **Apri Git Workbench**

## 3. Esegui un commit nel branch {#first}

Assicurati che idea sia il branch corrente: se non lo è, fai doppio clic sul suo nome nel grafico. Cambia una riga di un file, salvalo ed esegui il commit nel riquadro "Modifiche Git".

Poi segna questo passaggio come completato.

## 4. Cambia la stessa riga nel branch principale {#second}

Fai doppio clic sul nome del branch principale nel grafico. Il file ha di nuovo il vecchio testo. Cambia la stessa riga in un altro modo, salva ed esegui il commit.

Poi segna questo passaggio come completato.

## 5. Merge {#merge}

Fai clic con il pulsante destro su idea nel grafico e scegli "Merge nel branch corrente". Entrambi i branch hanno cambiato la stessa riga, quindi Git non può decidere, e il riquadro "Modifiche Git" mostra un conflitto. "Interrompi" ti riporterebbe al punto di prima.

Poi segna questo passaggio come completato.

## 6. Risolvi il conflitto {#resolve}

Fai doppio clic sul file nel riquadro "Modifiche Git". Le due versioni sono in alto e il risultato è sotto. Scegli "Sinistra", "Destra" o "Entrambi", oppure scrivi tu la riga. Poi scegli "Segna come risolto" e, nel riquadro "Modifiche Git", "Continua".

Poi segna questo passaggio come completato.

## 7. Guarda il risultato {#look}

Il grafico mostra come i due branch si uniscono. Non hai più bisogno di idea: fai clic con il pulsante destro sul suo nome per eliminarlo. I tuoi commit restano.

Pulsante nell’IDE: **Apri Git Workbench**

## Altre informazioni {#read-more}

- [Git](../../../manual/git.md)
