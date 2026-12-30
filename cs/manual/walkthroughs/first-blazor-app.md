<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Napište webovou aplikaci s Blazorem

Vytvořte stránku, která reaguje na uživatele, v C# a bez JavaScriptu.

Toto je průvodce **Napište webovou aplikaci s Blazorem** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte aplikaci Blazor {#create}

Vyberte „Webová aplikace Blazor“ (Blazor Web App), zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Podívejte se na ukázkové stránky {#run}

Stiskněte F5. Aplikace se otevře v prohlížeči. Tlačítko na stránce Counter spouští metodu C# v Components/Pages/Counter.razor.

Tlačítko v IDE: **Spustit ladění**

## 3. Přidejte stránku {#page}

Zastavte program klávesami Shift+F5. Ve složce Components/Pages vytvořte prázdný soubor s názvem Greeting.razor a napište do něj tyto řádky:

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

@bind propojuje textové pole s proměnnou v obou směrech.

## 4. Přidejte na ni odkaz {#link}

Otevřete Components/Layout/NavMenu.razor a přidejte tyto řádky nad \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Stiskněte F5, vyberte Greeting a napište jméno. Text pod polem se mění s každou klávesou.

Potom tento krok označte jako hotový.

## 5. Zastavte se na zarážce {#breakpoint}

V Counter.razor nastavte zarážku kliknutím na okraj vlevo od řádku s currentCount++. Stiskněte F5 a klikněte na tlačítko stránky Counter: program se na tomto řádku zastaví. F5 pokračuje.

## Další informace {#read-more}

- [Web projects](../../../manual/web-projects.md)
