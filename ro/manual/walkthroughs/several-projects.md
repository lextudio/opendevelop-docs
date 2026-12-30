<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Lucrați cu mai multe proiecte

Puneți cod într-o bibliotecă separată și folosiți-l din programul dumneavoastră.

Acesta este ghidul pas cu pas **Lucrați cu mai multe proiecte** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creează un program {#create}

Alegeți „Console App”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Adăugați o bibliotecă de clase {#library}

Faceți clic dreapta pe soluție în panoul „Proiecte” și alegeți „Adăugare > Proiect nou”. Alegeți „Class Library” și dați-i numele Greetings. Versiunea ei de .NET nu trebuie să fie mai nouă decât cea a programului.

Apoi marcați acest pas ca terminat.

## 3. Scrieți o clasă în bibliotecă {#class}

Deschideți fișierul Class1.cs (Class1.vb) din Greetings și înlocuiți textul cu aceste linii:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public face clasa vizibilă pentru alte proiecte.

Apoi marcați acest pas ca terminat.

## 4. Adăugați o referință {#reference}

Faceți clic dreapta pe proiectul programului și alegeți „Adaugă referință”. În fila „Proiecte”, bifați caseta de lângă Greetings și alegeți „Adăugare”.

Apoi marcați acest pas ca terminat.

## 5. Folosiți biblioteca {#use}

Înlocuiți textul din Program.cs (Program.vb) cu aceste linii:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Apoi marcați acest pas ca terminat.

## 6. Rulați programul {#run}

Apăsați F5. OpenDevelop compilează întâi Greetings, pentru că programul are o referință la el, apoi pornește programul. Pentru a porni alt proiect, faceți clic dreapta pe el și alegeți „Stabilire ca proiect de pornire”.

Buton în IDE: **Pornește depanarea**

## Mai multe informații {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Proiecte și soluții](../projects.md)
