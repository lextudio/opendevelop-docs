<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Napište webové API

Odpovídejte na požadavky jiných programů ve formátu JSON a laďte požadavek.

Toto je průvodce **Napište webové API** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte webové API {#create}

Vyberte „Webové rozhraní API pro ASP.NET Core“ (ASP.NET Core Web API), zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Přidejte adresu {#write}

Otevřete Program.cs z panelu „Projekty“ a přidejte tento řádek nad app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Část ve složených závorkách se převezme z adresy a to, co vrátíte, se převede na JSON.

## 3. Vyzkoušejte ho {#run}

Stiskněte F5. Panel „Terminál“ ukáže adresu serveru, například `http://localhost:5241`. Otevřete ji v prohlížeči s /hello/Ada na konci. Odpověď obsahuje pozdrav a čas.

Tlačítko v IDE: **Spustit ladění**

## 4. Laďte požadavek {#breakpoint}

Nechte program běžet. Ve svém řádku klikněte na new a stisknutím F7 tam nastavte zarážku. V prohlížeči adresu znovu načtěte: program se zastaví a panel „Lokální proměnné“ ukáže jméno. F5 odešle odpověď.

## 5. Popište API ostatním {#openapi}

Když program běží, otevřete v prohlížeči /openapi/v1.json. Tento dokument uvádí všechny adresy s jejich parametry a mohou ho číst i jiné nástroje. Soubor s příponou .http obsahuje ukázkové požadavky.

Potom tento krok označte jako hotový.

## Další informace {#read-more}

- [Web projects](../../../manual/web-projects.md)
