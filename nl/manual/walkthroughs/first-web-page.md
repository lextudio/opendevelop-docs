<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Uw eerste webpagina

Schrijf een kleine webserver en open de pagina in de browser.

Dit is de rondleiding **Uw eerste webpagina** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een webproject maken {#create}

Kies "ASP.NET Core Empty", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. De pagina schrijven {#write}

Open Program.cs vanuit het venster "Projecten". Vervang de regel met app.MapGet door deze:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Het programma uitvoeren {#run}

Druk op F5. De webserver start en uw pagina opent in de browser.

Knop in de IDE: **Foutopsporing starten**

## 4. Een tweede adres toevoegen {#address}

Stop het programma met Shift+F5 en voeg deze regel toe boven app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Druk opnieuw op F5 en zet /time achter het adres in de browser. Telkens als u de pagina laadt, toont die de nieuwe tijd. Markeer deze stap daarna als voltooid.

## Meer lezen {#read-more}

- [Web projects](../../../manual/web-projects.md)
