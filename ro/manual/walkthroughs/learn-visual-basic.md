<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Învățați Visual Basic

Scrieți un program mic, urmăriți-l la lucru și dați-i următorului o fereastră.

Acesta este ghidul pas cu pas **Învățați Visual Basic** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creați un program de consolă {#create}

Alegeți „Console App”, setați limbajul la VB, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Scrieți primele linii {#write}

Deschideți Program.vb din panoul „Proiecte” și înlocuiți textul cu aceste linii:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Rulați programul {#run}

Apăsați F5. Programul vă cere numele în panoul „Terminal”. Faceți clic acolo, scrieți numele și apăsați Enter.

Buton în IDE: **Pornește depanarea**

## 4. Repetați ceva {#loop}

Adăugați o buclă deasupra lui End Sub și apăsați din nou F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Schimbați 3 cu alt număr și vedeți ce se întâmplă. Apoi marcați acest pas ca terminat.

## 5. Urmăriți programul la lucru {#breakpoint}

Faceți clic pe marginea din stânga liniei din buclă pentru a pune un punct de întrerupere și apăsați F5. Programul se oprește acolo. Indicați i sau name pentru a vedea valoarea și apăsați F5 pentru a continua.

## 6. Creați un program cu o fereastră {#window}

Opriți programul cu Shift+F5. Apoi creați altă soluție: alegeți „OpenAvalon Windows Forms App” și limbajul VB. Programul rulează pe Windows, macOS și Linux.

Buton în IDE: **Soluție nouă**

## 7. Faceți un buton să acționeze {#button}

Deschideți Form1.vb și trageți un Button din panoul „Casetă de instrumente” pe formular. Faceți dublu clic pe el: editorul deschide metoda care răspunde la clic. Scrieți această linie deasupra lui End Sub, apăsați F5 și faceți clic pe buton:

```vb
        MessageBox.Show("Hello!")
```

## 8. Învățați mai departe {#more}

Manualul spune mai multe despre Visual Basic cu WPF și Windows Forms.

[Deschide manualul](../../../manual/vb-fsharp-desktop.md)

## Mai multe informații {#read-more}

- [Primul dumneavoastră proiect](../first-project.md)
