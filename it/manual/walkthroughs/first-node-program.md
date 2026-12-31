<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Scrivi un programma TypeScript

Crea, esegui e sottoponi a debug un programma per Node.js. Node.js deve essere installato.

Questa è la guida passo passo **Scrivi un programma TypeScript** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un programma {#create}

Scegli File > Nuovo > Soluzione. Nella finestra, scegli "Node Project", imposta il linguaggio su TypeScript, inserisci un nome e crea la soluzione.

## 2. Scrivi il programma {#write}

Apri index.ts nella cartella src e sostituisci il testo con queste righe:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Il completamento dei nomi e i segni di errore vengono dal server di linguaggio TypeScript, che si installa una sola volta. Salva il file, apri il riquadro "Terminale", esegui questa riga e riavvia OpenDevelop:

```bash
npm install -g typescript
```

Senza il server, l'editor colora soltanto il testo. In tal caso salta il passaggio successivo.

## 3. Lascia che il compilatore trovi un errore {#type}

Aggiungi il numero 7 all'elenco words. L'editor segnala un errore dove words viene passato a longest, perché la funzione accetta solo testi. Togli di nuovo il numero.

Poi segna questo passaggio come completato.

## 4. Esegui il programma {#run}

Premi F5. La prima compilazione scarica il compilatore TypeScript con npm, quindi richiede più tempo. Il programma stampa apple nel riquadro "Output".

## 5. Fermati a un punto di interruzione {#breakpoint}

Fai clic nel margine a sinistra della riga con return per impostare un punto di interruzione e premi F5. Il programma si ferma lì, e il riquadro "Variabili locali" (Visualizza > Debug > Variabili locali) mostra list. F5 continua.

## Altre informazioni {#read-more}

- [Progetti e soluzioni](../projects.md#node-projects)
- [Debug](../debugging.md)
