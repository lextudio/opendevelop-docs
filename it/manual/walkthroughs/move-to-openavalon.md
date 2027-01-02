<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Esegui un programma WPF o Windows Forms su ogni sistema

Passa un programma da WPF o Windows Forms di Microsoft a OpenAvalon. Per molti programmi basta una riga.

Questa è la guida passo passo **Esegui un programma WPF o Windows Forms su ogni sistema** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Prepara il programma {#prepare}

Esegui il commit del tuo lavoro, così potrai tornare indietro. Il progetto deve essere in stile SDK e avere come destinazione .NET 10 o .NET 11. Se il programma è più vecchio, aggiornalo prima su Windows e controlla che funzioni ancora. Poi segna questo passaggio come completato.

## 2. Cambia una riga {#line}

Apri la soluzione. Nel riquadro "Progetti", fai clic con il pulsante destro sul progetto e scegli "Modifica file di progetto". Sostituisci la prima riga con questa, non cambiare altro e salva il file:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.247">
```

## 3. Compilalo {#build}

Premi Ctrl+Maiusc+B. La prima compilazione scarica OpenAvalon. Il tuo XAML e il tuo codice restano come sono. Se la compilazione segnala un errore, cercalo nella guida dell'ultimo passaggio. Poi segna questo passaggio come completato.

## 4. Guarda la progettazione {#design}

Apri una finestra o un form. La visualizzazione di progettazione lo mostra, anche su macOS e Linux. Poi segna questo passaggio come completato.

## 5. Esegui il programma {#run}

Premi F5 e prova ogni finestra. Se puoi, prova il programma anche su un secondo sistema.

Pulsante nell’IDE: **Avvia debug**

## 6. Vai avanti {#more}

La guida elenca ciò che richiede più lavoro, come le chiamate dirette a Windows e i controlli di altre aziende.

[Apri la guida](../../ui-framework/migrating.md)

## Altre informazioni {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
