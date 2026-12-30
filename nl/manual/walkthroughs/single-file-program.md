<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# C# in één bestand

Schrijf, start en debug een programma zonder project.

Dit is de rondleiding **C# in één bestand** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Maak het bestand {#create}

Kies "C# File-Based App" en sla het bestand op als hello.cs in een lege map.

Knop in de IDE: **Nieuw bestand**

## 2. Schrijf het programma {#write}

Vervang de tekst van het bestand door deze regels en sla het op:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Voer het uit {#run}

Klik met de rechtermuisknop in de editor en kies "Op bestanden gebaseerde app uitvoeren", of gebruik deze knop. De uitvoer staat in het venster "Terminal".

Knop in de IDE: **Op bestanden gebaseerde app uitvoeren**

## 4. Stoppen bij een onderbrekingspunt {#breakpoint}

Klik in de marge links van de regel met Console.WriteLine om een onderbrekingspunt in te stellen en start de debugger met deze knop. Als het programma stopt, bekijk dan i en name in het venster "Lokale variabelen" (Weergave > Foutopsporing > Lokale variabelen). F10 gaat naar de volgende regel, F5 gaat door.

Knop in de IDE: **Fouten opsporen in op bestanden gebaseerde app**

## 5. Geef een argument mee {#arguments}

Kies Foutopsporing > Startinstellingen van op bestanden gebaseerde app. Stel in het bestand dat wordt geopend de argumenten in, sla het op en voer het programma opnieuw uit:

```json
"commandLineArgs": "Ada"
```

## 6. Gebruik een NuGet-pakket {#package}

Zet deze twee regels bovenaan hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Voeg deze regel aan het einde toe en voer het programma opnieuw uit:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Maak er een project van {#convert}

Als het programma te groot wordt voor één bestand, schrijft deze knop een project in een map ernaast. Uw bestand blijft zoals het is.

Knop in de IDE: **Op bestanden gebaseerde app naar project converteren**

## Meer lezen {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projecten en oplossingen](../projects.md#file-based-apps)
