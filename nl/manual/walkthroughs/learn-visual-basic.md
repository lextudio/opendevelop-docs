<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Visual Basic leren

Schrijf een klein programma, zie het aan het werk en geef het volgende een venster.

Dit is de rondleiding **Visual Basic leren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een consoleprogramma maken {#create}

Kies "Console App", stel de taal in op VB, voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. Uw eerste regels schrijven {#write}

Open Program.vb vanuit het venster "Projecten" en vervang de tekst door deze regels:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Het programma uitvoeren {#run}

Druk op F5. Het programma vraagt uw naam in het venster "Terminal". Klik daar, typ uw naam en druk op Enter.

Knop in de IDE: **Foutopsporing starten**

## 4. Iets herhalen {#loop}

Voeg boven End Sub een lus toe en druk opnieuw op F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Verander de 3 in een ander getal en kijk wat er gebeurt. Markeer deze stap daarna als voltooid.

## 5. Het programma aan het werk zien {#breakpoint}

Klik in de marge links van de regel in de lus om een onderbrekingspunt in te stellen en druk op F5. Het programma stopt daar. Wijs i of name aan om de waarde te zien en druk op F5 om door te gaan.

## 6. Een programma met een venster maken {#window}

Stop het programma met Shift+F5. Maak daarna nog een oplossing: kies "OpenAvalon Windows Forms App" en de taal VB. Het programma werkt op Windows, macOS en Linux.

Knop in de IDE: **Nieuwe oplossing**

## 7. Een knop iets laten doen {#button}

Open Form1.vb en sleep een Button uit het venster "Werkset" naar het formulier. Dubbelklik erop: de editor opent de methode voor de klik. Schrijf deze regel boven End Sub, druk op F5 en klik op uw knop:

```vb
        MessageBox.Show("Hello!")
```

## 8. Verder leren {#more}

De handleiding vertelt meer over Visual Basic met WPF en Windows Forms.

[Handleiding openen](../../../manual/vb-fsharp-desktop.md)

## Meer lezen {#read-more}

- [Uw eerste project](../first-project.md)
