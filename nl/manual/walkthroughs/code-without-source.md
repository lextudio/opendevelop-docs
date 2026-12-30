<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# In code kijken zonder de broncode

Lees hoe een bibliotheek werkt en stap er met de debugger in.

Dit is de rondleiding **In code kijken zonder de broncode** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een programma maken {#create}

Maak een consoleprogramma en vervang de tekst van Program.cs (Program.vb) door deze regels:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. De code van een bibliotheek openen {#open}

Houd Ctrl ingedrukt en klik op Join. OpenDevelop zet de gecompileerde bibliotheek van .NET weer om in C# en opent de methode. Het tabblad heeft een slotje: u kunt deze code lezen, maar niet wijzigen. De bibliotheek is groot, dus de eerste keer duurt het even.

Markeer deze stap daarna als voltooid.

## 3. Erin rondkijken {#browse}

Het venster "Projecten" toont de bibliotheek als een alleen-lezen project, met de naamruimten en typen. "Ga naar definitie" en "Verwijzingen zoeken" werken er net als in uw eigen code. Klik met de rechtermuisknop op een methode en kies "IL weergeven" om te zien wat de computer uitvoert.

Markeer deze stap daarna als voltooid.

## 4. Stappen in bibliotheken toestaan {#justmycode}

Open "Extra > Opties > Foutopsporing" en schakel "'Alleen mijn code' gebruiken bij het stappen" uit. Deze optie houdt de debugger in uw eigen code, dus schakel haar naderhand weer in.

Markeer deze stap daarna als voltooid.

## 5. In de bibliotheek stappen {#step}

Klik in de marge links van de regel met Join om een onderbrekingspunt in te stellen en druk op F5. Als het programma stopt, gaat u met F11 de bibliotheek in en met Shift+F11 er weer uit. De eerste stap in een bibliotheek kan een minuut of langer duren.

## 6. Elk .NET-bestand openen {#assembly}

Kies een .dll, een .exe of een NuGet-pakket. Een oplossing is niet nodig. "Opslaan als C#-project" in het contextmenu schrijft alle code ervan naar een map.

Knop in de IDE: **Een assembly openen**

## Meer lezen {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Foutopsporing](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
