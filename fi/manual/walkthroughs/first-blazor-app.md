<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Kirjoita verkkosovellus Blazorilla

Tee sivu, joka reagoi käyttäjään, C#:lla ja ilman JavaScriptiä.

Tämä on IDE:n opastus **Kirjoita verkkosovellus Blazorilla**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo Blazor-sovellus {#create}

Valitse "Blazor Web App", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Katso esimerkkisivuja {#run}

Paina F5. Sovellus avautuu selaimeen. Counter-sivun painike suorittaa C#-metodin, joka on tiedostossa Components/Pages/Counter.razor.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 3. Lisää sivu {#page}

Pysäytä ohjelma painamalla Vaihto+F5. Luo Components/Pages-kansioon tyhjä tiedosto nimeltä Greeting.razor ja kirjoita siihen nämä rivit:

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

@bind yhdistää tekstiruudun muuttujaan molempiin suuntiin.

## 4. Lisää linkki sivulle {#link}

Avaa Components/Layout/NavMenu.razor ja lisää nämä rivit \</nav>-rivin yläpuolelle:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Paina F5, valitse Greeting ja kirjoita nimi. Alla oleva teksti muuttuu jokaisella näppäimellä.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta Counter.razor-tiedostossa keskeytyskohta napsauttamalla marginaalia currentCount++-rivin vasemmalla puolella. Paina F5 ja napsauta Counter-sivun painiketta: ohjelma pysähtyy tälle riville. F5 jatkaa.

## Lue lisää {#read-more}

- [Web projects](../../../manual/web-projects.md)
