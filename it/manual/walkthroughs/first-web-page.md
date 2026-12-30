<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# La tua prima pagina web

Scrivi un piccolo server web e apri la sua pagina nel browser.

Questa è la guida passo passo **La tua prima pagina web** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un progetto web {#create}

Scegli "ASP.NET Core Empty", inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Scrivi la pagina {#write}

Apri Program.cs dal riquadro "Progetti". Sostituisci la riga con app.MapGet con questa:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Esegui il programma {#run}

Premi F5. Il server web si avvia e la tua pagina si apre nel browser.

Pulsante nell’IDE: **Avvia debug**

## 4. Aggiungi un secondo indirizzo {#address}

Ferma il programma con Maiusc+F5 e aggiungi questa riga sopra app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Premi di nuovo F5 e aggiungi /time all'indirizzo nel browser. Ogni volta che carichi la pagina, mostra la nuova ora. Poi segna questo passaggio come completato.

## Altre informazioni {#read-more}

- [Web projects](../../../manual/web-projects.md)
