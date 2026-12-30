<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Învățați C#

Scrieți un program mic, rulați-l și urmăriți-l pas cu pas.

Acesta este ghidul pas cu pas **Învățați C#** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creați un program de consolă {#create}

Alegeți „Console App”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Scrieți primele linii {#write}

Deschideți Program.cs din panoul „Proiecte” și înlocuiți textul cu aceste linii:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Rulați programul {#run}

Apăsați F5. Programul vă cere numele în panoul „Terminal”. Faceți clic acolo, scrieți numele și apăsați Enter.

Buton în IDE: **Pornește depanarea**

## 4. Repetați ceva {#loop}

Adăugați o buclă la sfârșit și apăsați din nou F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Schimbați 3 cu alt număr și vedeți ce se întâmplă. Apoi marcați acest pas ca terminat.

## 5. Urmăriți programul la lucru {#breakpoint}

Faceți clic pe marginea din stânga liniei din buclă pentru a pune un punct de întrerupere și apăsați F5. Programul se oprește acolo. Indicați i sau name pentru a vedea valoarea și apăsați F5 pentru a continua.

## 6. Învățați mai departe {#more}

Turul C# de la Microsoft explică limbajul pas cu pas. Puteți încerca exemplele în acest proiect.

[Deschide turul C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Mai multe informații {#read-more}

- [Primul dumneavoastră proiect](../first-project.md)
- [Depanarea](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
