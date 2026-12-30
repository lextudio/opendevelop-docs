<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Scrieți o aplicație web cu Blazor

Construiți o pagină care reacționează la utilizator, în C# și fără JavaScript.

Acesta este ghidul pas cu pas **Scrieți o aplicație web cu Blazor** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați o aplicație Blazor {#create}

Alegeți „Blazor Web App”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Priviți paginile de exemplu {#run}

Apăsați F5. Aplicația se deschide în browser. Butonul de pe pagina Counter rulează metoda C# din Components/Pages/Counter.razor.

Buton în IDE: **Pornește depanarea**

## 3. Adăugați o pagină {#page}

Opriți programul cu Shift+F5. În folderul Components/Pages, creați un fișier gol cu numele Greeting.razor și scrieți în el aceste linii:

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

@bind leagă caseta de text de variabilă în ambele sensuri.

## 4. Adăugați un link către pagină {#link}

Deschideți Components/Layout/NavMenu.razor și adăugați aceste linii deasupra lui \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Apăsați F5, alegeți Greeting și scrieți un nume. Textul de dedesubt se schimbă la fiecare tastă.

Apoi marcați acest pas ca terminat.

## 5. Opriți-vă la un punct de întrerupere {#breakpoint}

În Counter.razor, faceți clic pe marginea din stânga liniei cu currentCount++ pentru a pune un punct de întrerupere. Apăsați F5 și faceți clic pe butonul paginii Counter: programul se oprește la această linie. F5 continuă.

## Mai multe informații {#read-more}

- [Web projects](../../../manual/web-projects.md)
