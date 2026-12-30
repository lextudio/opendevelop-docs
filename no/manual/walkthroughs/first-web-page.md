<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Din første nettside

Skriv en liten webserver og åpne siden dens i nettleseren.

Dette er gjennomgangen **Din første nettside** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et webprosjekt {#create}

Velg "ASP.NET Core Empty", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Skriv siden {#write}

Åpne Program.cs fra panelet "Prosjekter". Erstatt linjen med app.MapGet med denne:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Kjør programmet {#run}

Trykk på F5. Webserveren starter, og siden din åpnes i nettleseren.

Knapp i IDE-en: **Start feilsøking**

## 4. Legg til en adresse til {#address}

Stopp programmet med Shift+F5, og legg til denne linjen over app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Trykk på F5 igjen, og legg til /time i adressen i nettleseren. Hver gang du laster siden, viser den det nye klokkeslettet. Merk deretter trinnet som fullført.

## Les mer {#read-more}

- [Web projects](../../../manual/web-projects.md)
