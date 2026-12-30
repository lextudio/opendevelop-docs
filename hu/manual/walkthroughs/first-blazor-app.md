<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Webalkalmazás írása Blazorral

Készítsen olyan oldalt, amely reagál a felhasználóra, C# nyelven és JavaScript nélkül.

Ez az IDE **Webalkalmazás írása Blazorral** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Blazor-alkalmazás létrehozása {#create}

Válassza a „Blazor Web App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. A mintaoldalak megtekintése {#run}

Nyomja le az F5 billentyűt. Az alkalmazás megnyílik a böngészőben. A Counter oldal gombja a Components/Pages/Counter.razor fájlban lévő C#-metódust futtatja.

Gomb az IDE-ben: **Hibakeresés indítása**

## 3. Oldal hozzáadása {#page}

Állítsa le a programot a Shift+F5 billentyűkkel. A Components/Pages mappában hozzon létre egy üres fájlt Greeting.razor néven, és írja bele ezeket a sorokat:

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

A @bind mindkét irányban összeköti a szövegmezőt a változóval.

## 4. Hivatkozás az oldalra {#link}

Nyissa meg a Components/Layout/NavMenu.razor fájlt, és írja be ezeket a sorokat a \</nav> fölé:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Nyomja le az F5 billentyűt, válassza a Greeting pontot, és írjon be egy nevet. Az alatta lévő szöveg minden billentyűre változik.

Ezután jelölje késznek ezt a lépést.

## 5. Álljon meg egy töréspontnál {#breakpoint}

A Counter.razor fájlban kattintson a margóra a currentCount++ sorától balra, hogy töréspontot állítson be. Nyomja le az F5 billentyűt, és kattintson a Counter oldal gombjára: a program ennél a sornál megáll. Az F5 folytatja.

## További információ {#read-more}

- [Web projects](../../../manual/web-projects.md)
