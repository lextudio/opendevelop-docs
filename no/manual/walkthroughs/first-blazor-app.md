<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Skriv en webapp med Blazor

Lag en side som reagerer på brukeren, i C# og uten JavaScript.

Dette er gjennomgangen **Skriv en webapp med Blazor** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett en Blazor-app {#create}

Velg "Blazor Web App", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Se på eksempelsidene {#run}

Trykk på F5. Appen åpnes i nettleseren. Knappen på siden Counter kjører C#-metoden i Components/Pages/Counter.razor.

Knapp i IDE-en: **Start feilsøking**

## 3. Legg til en side {#page}

Stopp programmet med Shift+F5. Opprett en tom fil med navnet Greeting.razor i mappen Components/Pages og skriv disse linjene i den:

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

@bind knytter tekstboksen til variabelen i begge retninger.

## 4. Legg til en lenke til siden {#link}

Åpne Components/Layout/NavMenu.razor og legg til disse linjene over \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Trykk på F5, velg Greeting og skriv et navn. Teksten under endres for hvert tastetrykk.

Merk deretter trinnet som fullført.

## 5. Stopp ved et bruddpunkt {#breakpoint}

I Counter.razor klikker du i margen til venstre for linjen med currentCount++ for å sette et bruddpunkt. Trykk på F5 og klikk på knappen på siden Counter: programmet stopper på denne linjen. F5 fortsetter.

## Les mer {#read-more}

- [Web projects](../../../manual/web-projects.md)
