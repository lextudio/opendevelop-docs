<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Scrivi un'API web

Rispondi con JSON alle richieste di altri programmi ed esegui il debug di una richiesta.

Questa è la guida passo passo **Scrivi un'API web** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un'API web {#create}

Scegli "API Web ASP.NET Core" (ASP.NET Core Web API), inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Aggiungi un indirizzo {#write}

Apri Program.cs dal riquadro "Progetti" e aggiungi questa riga sopra app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

La parte tra parentesi graffe viene presa dall'indirizzo, e ciò che restituisci diventa JSON.

## 3. Provala {#run}

Premi F5. Il riquadro "Terminale" mostra l'indirizzo del server, per esempio `http://localhost:5241`. Aprilo nel browser con /hello/Ada alla fine. La risposta contiene un saluto e l'ora.

Pulsante nell’IDE: **Avvia debug**

## 4. Esegui il debug di una richiesta {#breakpoint}

Lascia il programma in esecuzione. Fai clic su new nella tua riga e premi F7 per impostarvi un punto di interruzione. Ricarica l'indirizzo nel browser: il programma si ferma e il riquadro "Variabili locali" mostra il nome. F5 invia la risposta.

## 5. Descrivi l'API agli altri {#openapi}

Mentre il programma è in esecuzione, apri /openapi/v1.json nel browser. Questo documento elenca tutti gli indirizzi con i loro parametri, e altri strumenti possono leggerlo. Il file che termina con .http contiene richieste di esempio.

Poi segna questo passaggio come completato.

## Altre informazioni {#read-more}

- [Web projects](../../../manual/web-projects.md)
