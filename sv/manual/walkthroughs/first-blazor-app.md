<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Skriv en webbapp med Blazor

Bygg en sida som reagerar på användaren, i C# och utan JavaScript.

Det här är genomgången **Skriv en webbapp med Blazor** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa en Blazor-app {#create}

Välj "Blazor Web App", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Titta på exempelsidorna {#run}

Tryck på F5. Appen öppnas i webbläsaren. Knappen på sidan Counter kör C#-metoden i Components/Pages/Counter.razor.

Knapp i IDE:n: **Starta felsökning**

## 3. Lägg till en sida {#page}

Stoppa programmet med Skift+F5. Skapa en tom fil med namnet Greeting.razor i mappen Components/Pages och skriv de här raderna i den:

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

@bind kopplar textrutan till variabeln i båda riktningarna.

## 4. Lägg till en länk till sidan {#link}

Öppna Components/Layout/NavMenu.razor och lägg till de här raderna ovanför \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Tryck på F5, välj Greeting och skriv ett namn. Texten under ändras vid varje tangenttryckning.

Markera sedan steget som klart.

## 5. Stanna vid en brytpunkt {#breakpoint}

Klicka i Counter.razor i marginalen till vänster om raden med currentCount++ för att sätta en brytpunkt. Tryck på F5 och klicka på knappen på sidan Counter: programmet stannar på den raden. F5 fortsätter.

## Läs mer {#read-more}

- [Web projects](../../../manual/web-projects.md)
