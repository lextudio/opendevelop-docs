<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Primul dumneavoastră program de consolă

Scrieți un joc în care se ghicește un număr, jucați-l și priviți în interiorul lui.

Acesta este ghidul pas cu pas **Primul dumneavoastră program de consolă** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creați un program de consolă {#create}

Alegeți „Console App”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Scrieți jocul {#write}

Deschideți Program.cs din panoul „Proiecte” și înlocuiți textul cu aceste linii:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Un număr de la 1 la 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Prea mic" : guess > secret ? "Prea mare" : "Corect!");
}
```

## 3. Rulați programul {#run}

Apăsați F5. Programul cere un număr în panoul „Terminal”. Faceți clic acolo, scrieți un număr și apăsați Enter, până când este cel corect.

Buton în IDE: **Pornește depanarea**

## 4. Opriți-vă la un punct de întrerupere {#breakpoint}

Faceți clic pe marginea din stânga liniei cu int.TryParse pentru a pune un punct de întrerupere și apăsați F5. Programul se oprește la această linie. Indicați secret și veți ști numărul înainte de a ghici. F5 continuă, F10 trece la linia următoare.

## Mai multe informații {#read-more}

- [Primul dumneavoastră proiect](../first-project.md)
- [Depanarea](../debugging.md)
