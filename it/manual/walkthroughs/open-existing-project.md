<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Apri un progetto che hai già

Porta una soluzione o una cartella da un altro editor, poi compila ed esegui il programma.

Questa è la guida passo passo **Apri un progetto che hai già** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Aprilo {#open}

Scegli una soluzione (.sln o .slnx) o un file di progetto. OpenDevelop lavora con i progetti in stile SDK: la loro prima riga indica un Sdk. I progetti più vecchi vanno prima convertiti.

Pulsante nell’IDE: **Apri progetto/soluzione**

## 2. Decidi se è attendibile {#trust}

La compilazione di un progetto può eseguire codice dalla sua cartella, perciò OpenDevelop prima chiede. Scegli "Considera attendibile la cartella" se sai da dove viene il codice. Nella modalità con restrizioni puoi leggere e modificare, ma non compilare né eseguire. Strumenti > Attendibilità area di lavoro cambia la tua decisione. Poi segna questo passaggio come completato.

## 3. Compilalo {#build}

Premi F8. Se qualcosa non va, il riquadro "Elenco errori" lo elenca; fai doppio clic su una voce per andare al punto. Se .NET SDK manca o non è quello giusto, scegline un altro in Strumenti > Opzioni > .NET SDK. Poi segna questo passaggio come completato.

## 4. Eseguilo {#run}

Se la soluzione contiene più programmi, fai clic con il pulsante destro su quello da avviare nel riquadro "Progetti" e scegli "Imposta come progetto di avvio". Poi premi F5.

Pulsante nell’IDE: **Avvia debug**

## 5. Oppure apri una cartella {#folder}

File > Apri > Apri cartella apre una cartella senza soluzione, come fanno altri editor. Il riquadro "Progetti" mostra i suoi file, e un programma Node.js o una pagina web in .vscode/launch.json si può avviare. Poi segna questo passaggio come completato.

## 6. Vai avanti {#more}

Il manuale dice di più su soluzioni, cartelle e progetti più vecchi.

[Apri il manuale](../projects.md)

## Altre informazioni {#read-more}

- [Il tuo primo progetto](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
