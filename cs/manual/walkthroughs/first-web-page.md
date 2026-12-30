<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Vaše první webová stránka

Napište malý webový server a otevřete jeho stránku v prohlížeči.

Toto je průvodce **Vaše první webová stránka** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte webový projekt {#create}

Vyberte „ASP.NET Core Empty“, zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Napište stránku {#write}

Otevřete Program.cs z panelu „Projekty“. Řádek s app.MapGet nahraďte tímto:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Spusťte program {#run}

Stiskněte F5. Webový server se spustí a vaše stránka se otevře v prohlížeči.

Tlačítko v IDE: **Spustit ladění**

## 4. Přidejte druhou adresu {#address}

Zastavte program klávesami Shift+F5 a přidejte tento řádek nad app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Znovu stiskněte F5 a v prohlížeči přidejte k adrese /time. Při každém načtení stránka ukáže nový čas. Potom tento krok označte jako hotový.

## Další informace {#read-more}

- [Web projects](../../../manual/web-projects.md)
