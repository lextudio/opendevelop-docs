<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Folosiți un pachet NuGet

Găsiți o bibliotecă scrisă de alții, adăugați-o la program și folosiți-o.

Acesta este ghidul pas cu pas **Folosiți un pachet NuGet** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creează un program {#create}

Alegeți „Fișier > Nou > Soluție”. În fereastră, alegeți „Console App”, introduceți un nume și creați soluția.

## 2. Adăugați un pachet {#add}

Căutați Humanizer.Core în fila „Disponibile” și selectați rândul „Humanizer Locale (en)”. Partea dreaptă arată ID-ul Humanizer.Core, cine a scris pachetul și licența lui. Alegeți „Adăugare” pe rând.

Buton în IDE: **Gestionează pachetele**

## 3. Vedeți ce s-a schimbat {#look}

Faceți clic dreapta pe proiect și alegeți „Editați fișierul de proiect”. O linie cu PackageReference indică pachetul și versiunea lui. Toți cei care compilează proiectul primesc același pachet.

Apoi marcați acest pas ca terminat.

## 4. Folosiți pachetul {#use}

Înlocuiți textul din Program.cs (Program.vb) cu aceste linii:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Apoi marcați acest pas ca terminat.

## 5. Rulați programul {#run}

Apăsați F5. Programul afișează "3 hours ago" și "5 cases".

## 6. Țineți pachetul la zi {#update}

„Gestionează pachetele” listează pachetele proiectului în fila „Instalate”, unde puteți elimina unul. Fila „Actualizări” arată versiunile mai noi.

Apoi marcați acest pas ca terminat.

## Mai multe informații {#read-more}

- [NuGet packages](../../../manual/packages.md)
