<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Scrivi un'app web con Blazor

Crea una pagina che reagisce all'utente, in C# e senza JavaScript.

Questa è la guida passo passo **Scrivi un'app web con Blazor** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un'app Blazor {#create}

Scegli "App Web Blazor" (Blazor Web App), inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Guarda le pagine di esempio {#run}

Premi F5. L'app si apre nel browser. Il pulsante della pagina Counter esegue il metodo C# in Components/Pages/Counter.razor.

Pulsante nell’IDE: **Avvia debug**

## 3. Aggiungi una pagina {#page}

Ferma il programma con Maiusc+F5. Nella cartella Components/Pages, crea un file vuoto chiamato Greeting.razor e scrivici queste righe:

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind collega la casella di testo alla variabile in entrambe le direzioni.

## 4. Aggiungi un collegamento alla pagina {#link}

Apri Components/Layout/NavMenu.razor e aggiungi queste righe sopra \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Premi F5, scegli Greeting e scrivi un nome. Il testo sotto cambia a ogni tasto.

Poi segna questo passaggio come completato.

## 5. Fermati a un punto di interruzione {#breakpoint}

In Counter.razor, fai clic nel margine a sinistra della riga con currentCount++ per impostare un punto di interruzione. Premi F5 e fai clic sul pulsante della pagina Counter: il programma si ferma a questa riga. F5 continua.

## Altre informazioni {#read-more}

- [Web projects](../../../manual/web-projects.md)
