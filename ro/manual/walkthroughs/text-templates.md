<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Generați cod cu un șablon

Lăsați un șablon T4 să scrie codul pe care ar fi obositor să îl scrieți de mână.

Acesta este ghidul pas cu pas **Generați cod cu un șablon** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creează un program {#create}

Alegeți „Fișier > Nou > Soluție”. În fereastră, alegeți „Console App”, introduceți un nume și creați soluția.

## 2. Scrieți șablonul {#template}

Faceți clic dreapta pe proiect în panoul „Proiecte” și alegeți „Adăugare > Element nou”. Alegeți „Text Template (.tt)”, dați-i numele Planets.tt și înlocuiți textul fișierului cu aceste linii:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Textul dintre \<# și #> este cod C# care se execută. Tot restul ajunge în rezultat.

Salvați fișierul, apoi marcați acest pas ca terminat.

## 3. Rulați șablonul {#process}

Comanda rulează toate șabloanele soluției și scrie Planets.cs lângă Planets.tt. Salvarea șablonului face același lucru.

Buton în IDE: **Procesează șabloanele T4**

## 4. Folosiți codul generat {#use}

Înlocuiți textul din Program.cs cu această linie și apăsați F5. Programul afișează Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Adăugați o planetă în șablon și salvați-l, iar clasa o va avea și ea. Nu modificați niciodată Planets.cs de mână.

## Mai multe informații {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
