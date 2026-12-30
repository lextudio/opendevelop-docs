<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Skriv ett webb-API

Besvara förfrågningar från andra program med JSON och felsök en förfrågan.

Det här är genomgången **Skriv ett webb-API** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett webb-API {#create}

Välj "ASP.NET Core Web API", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Lägg till en adress {#write}

Öppna Program.cs från panelen "Projekt" och lägg till den här raden ovanför app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Delen inom klamrar hämtas från adressen, och det du returnerar blir JSON.

## 3. Prova API:et {#run}

Tryck på F5. Panelen "Terminal" visar serverns adress, till exempel `http://localhost:5241`. Öppna den i webbläsaren med /hello/Ada på slutet. Svaret innehåller en hälsning och tiden.

Knapp i IDE:n: **Starta felsökning**

## 4. Felsök en förfrågan {#breakpoint}

Låt programmet köra. Klicka på new i din rad och tryck på F7 för att sätta en brytpunkt där. Läs in adressen i webbläsaren igen: programmet stannar och panelen "Lokala variabler" visar namnet. F5 skickar svaret.

## 5. Beskriv API:et för andra {#openapi}

Öppna /openapi/v1.json i webbläsaren medan programmet körs. Dokumentet listar alla adresser med deras parametrar, och andra verktyg kan läsa det. Filen som slutar på .http innehåller exempel på förfrågningar.

Markera sedan steget som klart.

## Läs mer {#read-more}

- [Web projects](../../../manual/web-projects.md)
