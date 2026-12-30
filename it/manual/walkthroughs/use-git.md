<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Conserva le versioni con Git

Guarda che cosa hai modificato, esegui il commit e ritrovalo nella cronologia.

Questa è la guida passo passo **Conserva le versioni con Git** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Apri un repository {#open}

Apri una soluzione la cui cartella è un repository Git. Per una soluzione nuova, esegui prima questi comandi nel riquadro "Terminale":

```bash
git init
dotnet new gitignore
```

## 2. Modifica un file {#change}

Modifica alcune righe nell'editor e salva il file. Il margine mostra quali righe sono nuove o modificate.

## 3. Guarda le modifiche {#changes}

Il riquadro "Modifiche Git" elenca i file modificati. Fai doppio clic su uno di essi per confrontarlo con l'ultimo commit.

Pulsante nell’IDE: **Mostra modifiche Git**

## 4. Esegui il commit {#commit}

Nel riquadro "Modifiche Git", prepara con il pulsante più i file che vanno insieme. Scrivi in poche parole che cosa hai fatto e scegli "Commit". Poi segna questo passaggio come completato.

## 5. Guarda la cronologia {#history}

Git Workbench mostra tutti i commit e i rami. Seleziona un commit per vedere che cosa ha modificato.

Pulsante nell’IDE: **Apri Git Workbench**

## 6. Lavora su un ramo {#branch}

Su un ramo puoi provare qualcosa senza toccare la versione principale. In Git Workbench, fai clic con il pulsante destro sul commit più recente e crea un ramo. Per tornare a un altro ramo, fai doppio clic sul suo nome. Poi segna questo passaggio come completato.

## Altre informazioni {#read-more}

- [Git](../../../manual/git.md)
