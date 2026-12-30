<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Skriv et web-API

Svar på forespørsler fra andre programmer med JSON, og feilsøk en forespørsel.

Dette er gjennomgangen **Skriv et web-API** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et web-API {#create}

Velg "ASP.NET Core Web API", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Legg til en adresse {#write}

Åpne Program.cs fra panelet "Prosjekter" og legg til denne linjen over app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Delen i klammeparenteser hentes fra adressen, og det du returnerer, blir til JSON.

## 3. Prøv API-et {#run}

Trykk på F5. Panelet "Terminal" viser adressen til serveren, for eksempel `http://localhost:5241`. Åpne den i nettleseren med /hello/Ada til slutt. Svaret inneholder en hilsen og klokkeslettet.

Knapp i IDE-en: **Start feilsøking**

## 4. Feilsøk en forespørsel {#breakpoint}

La programmet kjøre. Klikk på new i linjen din, og trykk på F7 for å sette et bruddpunkt der. Last inn adressen i nettleseren igjen: programmet stopper, og panelet "Lokale variabler" viser navnet. F5 sender svaret.

## 5. Beskriv API-et for andre {#openapi}

Åpne /openapi/v1.json i nettleseren mens programmet kjører. Dette dokumentet viser alle adresser med parameterne deres, og andre verktøy kan lese det. Filen som slutter på .http, inneholder eksempler på forespørsler.

Merk deretter trinnet som fullført.

## Les mer {#read-more}

- [Web projects](../../../manual/web-projects.md)
