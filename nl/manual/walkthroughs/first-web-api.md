<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een web-API schrijven

Beantwoord verzoeken van andere programma's met JSON en spoor fouten op in een verzoek.

Dit is de rondleiding **Een web-API schrijven** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een web-API maken {#create}

Kies "ASP.NET Core Web API", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. Een adres toevoegen {#write}

Open Program.cs vanuit het venster "Projecten" en voeg deze regel toe boven app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Het deel tussen accolades komt uit het adres en wat u teruggeeft, wordt JSON.

## 3. De API proberen {#run}

Druk op F5. Het venster "Terminal" toont het adres van de server, bijvoorbeeld `http://localhost:5241`. Open dit adres in de browser met /hello/Ada erachter. Het antwoord bevat een begroeting en de tijd.

Knop in de IDE: **Foutopsporing starten**

## 4. Een verzoek debuggen {#breakpoint}

Laat het programma draaien. Klik in uw regel op new en druk op F7 om daar een onderbrekingspunt in te stellen. Laad het adres opnieuw in de browser: het programma stopt en het venster "Lokale variabelen" toont de naam. F5 verstuurt het antwoord.

## 5. De API voor anderen beschrijven {#openapi}

Open /openapi/v1.json in de browser terwijl het programma wordt uitgevoerd. Dit document vermeldt alle adressen met hun parameters en andere hulpprogramma's kunnen het lezen. Het bestand dat op .http eindigt, bevat voorbeeldverzoeken.

Markeer deze stap daarna als voltooid.

## Meer lezen {#read-more}

- [Web projects](../../../manual/web-projects.md)
