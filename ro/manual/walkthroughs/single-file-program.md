<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# C# într-un singur fișier

Scrieți, rulați și depanați un program fără proiect.

Acesta este ghidul pas cu pas **C# într-un singur fișier** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați fișierul {#create}

Alegeți „C# File-Based App” și salvați fișierul ca hello.cs într-un folder gol.

Buton în IDE: **Fișier nou**

## 2. Scrieți programul {#write}

Înlocuiți textul fișierului cu aceste linii și salvați-l:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Rulați-l {#run}

Faceți clic dreapta în editor și alegeți „Rulează aplicația bazată pe fișier” sau folosiți acest buton. Rezultatul apare în panoul „Terminal”.

Buton în IDE: **Rulează aplicația bazată pe fișier**

## 4. Opriți la un punct de întrerupere {#breakpoint}

Faceți clic pe marginea din stânga liniei cu Console.WriteLine pentru a pune un punct de întrerupere, apoi porniți depanatorul cu acest buton. Când programul se oprește, uitați-vă la i și name în panoul „Variabile locale” (Vizualizare > Depanare > Variabile locale). F10 trece la linia următoare, F5 continuă.

Buton în IDE: **Depanează aplicația bazată pe fișier**

## 5. Dați-i un argument {#arguments}

Alegeți Depanare > Setări de lansare ale aplicației bazate pe fișier. În fișierul care se deschide, stabiliți argumentele, salvați-l și rulați din nou programul:

```json
"commandLineArgs": "Ada"
```

## 6. Folosiți un pachet NuGet {#package}

Puneți aceste două linii la începutul fișierului hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Adăugați această linie la sfârșit și rulați din nou programul:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Transformați-l într-un proiect {#convert}

Când programul nu mai încape într-un singur fișier, acest buton scrie un proiect într-un folder alăturat. Fișierul dumneavoastră rămâne neschimbat.

Buton în IDE: **Convertește aplicația bazată pe fișier în proiect**

## Mai multe informații {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Proiecte și soluții](../projects.md#file-based-apps)
