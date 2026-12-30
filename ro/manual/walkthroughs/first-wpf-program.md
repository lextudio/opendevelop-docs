<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Primul dumneavoastră program WPF

Proiectați o fereastră, faceți un buton să acționeze și depanați programul.

Acesta este ghidul pas cu pas **Primul dumneavoastră program WPF** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creați un proiect WPF {#create}

Alegeți o aplicație WPF, introduceți un nume și creați soluția. „OpenAvalon WPF Application” rulează pe Windows, macOS și Linux.

Buton în IDE: **Soluție nouă**

## 2. Proiectați fereastra {#design}

Deschideți MainWindow.xaml. Trageți un Button din panoul „Casetă de instrumente” pe fereastră și schimbați Content în panoul „Proprietăți”.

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

## 4. Rulați programul {#run}

Apăsați F5 și faceți clic pe buton în fereastra care se deschide.

Buton în IDE: **Pornește depanarea**

## 5. Opriți-vă la un punct de întrerupere {#breakpoint}

Faceți clic pe marginea din stânga liniei cu MessageBox.Show pentru a pune un punct de întrerupere. Apăsați F5 și faceți din nou clic pe buton: programul se oprește la această linie. F5 continuă, F10 trece la linia următoare.

## Mai multe informații {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
