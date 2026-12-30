<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een webapp schrijven met Blazor

Maak een pagina die op de gebruiker reageert, in C# en zonder JavaScript.

Dit is de rondleiding **Een webapp schrijven met Blazor** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een Blazor-app maken {#create}

Kies "Blazor Web App", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. De voorbeeldpagina's bekijken {#run}

Druk op F5. De app wordt in de browser geopend. De knop op de pagina Counter voert de C#-methode in Components/Pages/Counter.razor uit.

Knop in de IDE: **Foutopsporing starten**

## 3. Een pagina toevoegen {#page}

Stop het programma met Shift+F5. Maak in de map Components/Pages een leeg bestand met de naam Greeting.razor en schrijf er deze regels in:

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

@bind verbindt het tekstvak in beide richtingen met de variabele.

## 4. Een koppeling naar de pagina toevoegen {#link}

Open Components/Layout/NavMenu.razor en voeg deze regels toe boven \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Druk op F5, kies Greeting en typ een naam. De tekst eronder verandert bij elke toetsaanslag.

Markeer deze stap daarna als voltooid.

## 5. Stoppen bij een onderbrekingspunt {#breakpoint}

Klik in Counter.razor in de marge links van de regel met currentCount++ om een onderbrekingspunt in te stellen. Druk op F5 en klik op de knop van de pagina Counter: het programma stopt op deze regel. F5 gaat door.

## Meer lezen {#read-more}

- [Web projects](../../../manual/web-projects.md)
