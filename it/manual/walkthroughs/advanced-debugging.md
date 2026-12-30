<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Debug avanzato

Condizioni, logpoint, eccezioni, thread, Hot Reload e altro.

Questa è la guida passo passo **Debug avanzato** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Prepara un programma {#prepare}

Crea un programma console in C# e sostituisci il testo di Program.cs con queste righe:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Fermati solo quando serve {#condition}

Fai clic nel margine a sinistra della riga con total += Square(i) per impostare un punto di interruzione, poi fai clic su di esso con il pulsante destro. Scegli "Condizionale", inserisci i == 50 e premi F5. Il programma si ferma solo al 50º giro.

## 3. Esamina e modifica i valori {#inspect}

Metti il cursore su total e premi Maiusc+F9. "Controllo immediato" ne mostra il valore e valuta anche espressioni come total / i. Nel riquadro "Variabili locali" (Visualizza > Debug > Variabili locali) puoi dare a i un altro valore; il programma prosegue con quello.

## 4. Avanza dove vuoi {#step}

F11 entra in Square, Maiusc+F11 ne esce, F10 passa oltre una chiamata. Fai clic con il pulsante destro su una riga e scegli "Esegui fino al cursore" per arrivarci subito, oppure "Imposta istruzione corrente" per continuare da lì senza eseguire le righe in mezzo.

## 5. Scrivi nell'output invece di fermarti {#log}

Fai clic con il pulsante destro sul punto di interruzione, cancella la condizione, scegli "Log" e inserisci questo testo:

```text
{i}: {total}
```

Premi F5. Il programma non si ferma e il riquadro "Uscita" mostra i valori di ogni giro.

## 6. Fermati alle eccezioni {#exceptions}

Il debugger si ferma a un'eccezione che nessuno gestisce e mostra una scheda con il tipo e il messaggio. Per fermarti anche a quelle gestite, attiva "Fermati sulle Eccezioni gestite" in Strumenti > Opzioni > Debugging. "Scegli eccezioni" permette di selezionare quali.

## 7. Guarda thread e attività {#threads}

Mentre un programma è in pausa, Visualizza > Debug offre dei riquadri apposta: "Stack in parallelo" disegna le chiamate di tutti i thread in un unico schema, "Attività" elenca il lavoro asincrono non terminato e "Threads" permette di passare a un thread o di bloccarlo.

## 8. Cambia il codice durante l'esecuzione {#hot-reload}

Arresta il programma e sostituisci le righe sopra Square con queste:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Premi F5. Poi cambia n \* n in n + n e scegli Debug > Applica modifiche Hot Reload. Il programma in esecuzione stampa il nuovo risultato.

## 9. Debug di un programma già in esecuzione {#attach}

Debug > Collega al processo si connette a un programma .NET in esecuzione, e "Scollega" lo lascia proseguire. Debug > Salva dump con nome conserva in un file lo stato di un programma in pausa, che "Debug di un dump di memoria" apre in seguito.

## 10. Vai avanti {#more}

Il manuale descrive tutte le finestre e i comandi del debugger.

[Apri il manuale](../debugging.md)
