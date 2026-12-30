<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Geavanceerde foutopsporing

Voorwaarden, logpunten, uitzonderingen, threads, Hot Reload en meer.

Dit is de rondleiding **Geavanceerde foutopsporing** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Bereid een programma voor {#prepare}

Maak een C#-consoleprogramma en vervang de tekst van Program.cs door deze regels:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Alleen stoppen als het ertoe doet {#condition}

Klik in de marge links van de regel met total += Square(i) om een onderbrekingspunt in te stellen en klik er dan met de rechtermuisknop op. Kies "Voorwaardelijk", voer i == 50 in en druk op F5. Het programma stopt alleen in de 50e ronde.

## 3. Waarden bekijken en wijzigen {#inspect}

Zet de cursor op total en druk op Shift+F9. "Snel controleren" toont de waarde en berekent ook expressies zoals total / i. In het venster "Lokale variabelen" (Weergave > Foutopsporing > Lokale variabelen) kunt u i een andere waarde geven; het programma gaat daarmee verder.

## 4. Stap waar u heen wilt {#step}

F11 gaat Square in, Shift+F11 komt er weer uit, F10 stapt over een aanroep heen. Klik met de rechtermuisknop op een regel en kies "Uitvoeren tot de cursor" om er meteen heen te gaan, of "Stel momentele instructie in" om vanaf daar verder te gaan zonder de tussenliggende regels uit te voeren.

## 5. Naar de uitvoer schrijven in plaats van stoppen {#log}

Klik met de rechtermuisknop op het onderbrekingspunt, wis de voorwaarde, kies "Logboek" en voer deze tekst in:

```text
{i}: {total}
```

Druk op F5. Het programma stopt niet en het venster "Uitvoer" toont de waarden van elke ronde.

## 6. Stoppen bij uitzonderingen {#exceptions}

De debugger stopt bij een uitzondering die niemand afhandelt en toont een kaart met het type en het bericht. Wilt u ook bij afgehandelde uitzonderingen stoppen, zet dan "Wachten na afhandeling van uitzonderingen" aan in Extra > Opties > Foutopsporing. Met "Uitzonderingen kiezen" selecteert u welke.

## 7. Threads en taken bekijken {#threads}

Terwijl een programma is onderbroken, biedt Weergave > Foutopsporing hiervoor vensters: "Parallelle stacks" tekent de aanroepen van alle threads in één beeld, "Taken" toont het asynchrone werk dat nog niet klaar is en met "Threads" kunt u naar een thread overschakelen of deze blokkeren.

## 8. Code wijzigen terwijl die draait {#hot-reload}

Stop het programma en vervang de regels boven Square door deze:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Druk op F5. Wijzig daarna n \* n in n + n en kies Foutopsporing > Hot Reload-wijzigingen toepassen. Het draaiende programma toont het nieuwe resultaat.

## 9. Een programma debuggen dat al draait {#attach}

Foutopsporing > Koppelen aan proces maakt verbinding met een draaiend .NET-programma en "Ontkoppel" laat het verder lopen. Foutopsporing > Dump opslaan als bewaart de toestand van een onderbroken programma in een bestand, dat u later opent met "Geheugendump debuggen".

## 10. Verder {#more}

Het handboek beschrijft alle vensters en opdrachten van de debugger.

[Handboek openen](../debugging.md)
