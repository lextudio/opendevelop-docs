<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Napisz aplikację internetową w Blazor

Zbuduj stronę, która reaguje na działania użytkownika, w C# i bez JavaScriptu.

To jest przewodnik **Napisz aplikację internetową w Blazor** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz aplikację Blazor {#create}

Wybierz „Aplikacja internetowa Blazor” (Blazor Web App), podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Obejrzyj przykładowe strony {#run}

Naciśnij F5. Aplikacja otworzy się w przeglądarce. Przycisk na stronie Counter uruchamia metodę C# z pliku Components/Pages/Counter.razor.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 3. Dodaj stronę {#page}

Zatrzymaj program klawiszami Shift+F5. W folderze Components/Pages utwórz pusty plik o nazwie Greeting.razor i wpisz do niego te wiersze:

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

@bind łączy pole tekstowe ze zmienną w obu kierunkach.

## 4. Dodaj do niej link {#link}

Otwórz Components/Layout/NavMenu.razor i dodaj te wiersze nad \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Naciśnij F5, wybierz Greeting i wpisz imię. Tekst poniżej zmienia się po każdym naciśnięciu klawisza.

Następnie oznacz ten krok jako wykonany.

## 5. Zatrzymaj się na punkcie przerwania {#breakpoint}

W Counter.razor kliknij margines po lewej stronie wiersza z currentCount++, aby ustawić punkt przerwania. Naciśnij F5 i kliknij przycisk na stronie Counter: program zatrzyma się w tym wierszu. F5 kontynuuje.

## Więcej informacji {#read-more}

- [Web projects](../../../manual/web-projects.md)
