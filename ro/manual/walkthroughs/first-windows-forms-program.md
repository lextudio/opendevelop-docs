<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Primul dumneavoastră program Windows Forms

Proiectați o fereastră, faceți un buton să acționeze și depanați programul.

Acesta este ghidul pas cu pas **Primul dumneavoastră program Windows Forms** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creați un proiect Windows Forms {#create}

Alegeți o aplicație Windows Forms, introduceți un nume și creați soluția. „OpenAvalon Windows Forms App” rulează pe Windows, macOS și Linux.

Buton în IDE: **Soluție nouă**

## 2. Proiectați fereastra {#design}

Deschideți Form1.cs. Trageți un Button din panoul „Casetă de instrumente” pe formular și schimbați Text în panoul „Proprietăți”.

## 3. Faceți butonul să acționeze {#code}

Faceți dublu clic pe buton în designer. Editorul deschide rutina Click. Scrieți în ea această linie:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

Apăsați F5 și faceți clic pe buton în fereastra care se deschide.

Buton în IDE: **Pornește depanarea**

## 4. Opriți-vă la un punct de întrerupere {#breakpoint}

Faceți clic pe marginea din stânga liniei cu MessageBox.Show pentru a pune un punct de întrerupere. Apăsați F5 și faceți din nou clic pe buton: programul se oprește la această linie. F5 continuă, F10 trece la linia următoare.

## Mai multe informații {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
