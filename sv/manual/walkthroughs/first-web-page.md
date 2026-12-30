<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Din första webbsida

Skriv en liten webbserver och öppna dess sida i webbläsaren.

Det här är genomgången **Din första webbsida** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett webbprojekt {#create}

Välj "ASP.NET Core Empty", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Skriv sidan {#write}

Öppna Program.cs från panelen "Projekt". Ersätt raden med app.MapGet med den här:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Kör programmet {#run}

Tryck på F5. Webbservern startar och din sida öppnas i webbläsaren.

Knapp i IDE:n: **Starta felsökning**

## 4. Lägg till en andra adress {#address}

Stoppa programmet med Skift+F5 och lägg till den här raden ovanför app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Tryck på F5 igen och lägg till /time i adressen i webbläsaren. Varje gång du läser in sidan visar den den nya tiden. Markera sedan steget som klart.

## Läs mer {#read-more}

- [Web projects](../../../manual/web-projects.md)
