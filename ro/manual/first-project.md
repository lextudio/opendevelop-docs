---
description: Creați, compilați și rulați prima dumneavoastră aplicație de consolă C# în OpenDevelop și deschideți un proiect pe care îl aveți deja.
---

# Primul dumneavoastră proiect

Această pagină creează o aplicație de consolă, o compilează și o rulează.

Este vorba despre versiunea pe care o instalați. [Versiunea web](web.md) rulează mai puține tipuri de proiecte și are [pașii ei proprii](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Deschideți un proiect pe care îl aveți deja](walkthroughs/open-existing-project.md), [Învățați C#](walkthroughs/learn-csharp.md), [Primul dumneavoastră program de consolă](walkthroughs/first-console-program.md), [Învățați Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Creați proiectul {#create-the-project}

1. Alegeți **Fișier > Nou > Soluție**. Se deschide fereastra Proiect Nou. Poate dura puțin până când se completează lista de șabloane.
2. Tastați `console` în caseta de căutare, selectați **Console App** și alegeți **Înainte**. Șabloanele provin din SDK-ul .NET, așa că în listă apar și șabloanele pe care le-ați instalat cu `dotnet new install`.
3. Introduceți numele de proiect `HelloWorld` și alegeți o locație. Soluția primește același nume, dacă nu îl schimbați.
4. Lăsați selectată opțiunea **Creează director pentru soluție** și alegeți **Creează**.

OpenDevelop creează un fișier de soluție, `HelloWorld.slnx`, și un folder pentru proiect, apoi deschide soluția. Panoul **Proiecte** arată conținutul ei, iar `Program.cs` se deschide în editor. Dacă nu se deschide, faceți dublu clic pe el în panou; nu am încercat acest pas în versiunea finală.

![Soluția nouă în panoul Proiecte și Program.cs în editor](../../manual/images/first-project.png)

Un șablon poate avea opțiuni proprii, de exemplu framework-ul vizat. Ele se află în al doilea pas al ferestrei, lângă nume. [Tipuri de proiecte și limbaje](templates.md) descrie ambii pași.

## Compilați și rulați {#build-and-run}

1. Alegeți **Compilare > Compilează soluția** sau apăsați Ctrl+Shift+B (Cmd+Shift+B pe macOS). Panoul **Ieșire** arată ce face compilarea. Dacă aceasta găsește greșeli în cod, panoul **Lista erorilor** le listează; faceți dublu clic pe una pentru a merge la ea.
2. Alegeți **Depanare > Rulează fără depanator** sau apăsați Ctrl+F5 (Alt+F5 pe macOS). Programul pornește.
3. Pentru a-l rula în depanator, apăsați în schimb F5. [Depanarea](debugging.md) arată ce puteți face acolo.

## Deschideți un proiect pe care îl aveți deja {#open-a-project-you-already-have}

Alegeți **Fișier > Deschide > Proiect/soluție** și selectați o soluție sau un fișier de proiect. Proiectele trebuie să fie [în stil SDK](projects.md#sdk-style); convertiți-le mai întâi pe cele mai vechi.

Dacă folderul este nou pentru OpenDevelop, IDE-ul întreabă mai întâi dacă aveți încredere în el. Compilarea unui proiect, deschiderea unui designer sau rularea unui analizor poate executa cod din acel folder, așa că alegeți **Acordă încredere folderului** numai dacă știți de unde provine. Altfel, alegeți **Mod restricționat**: puteți citi și edita fișierele, cu colorare de bază, dar nu puteți compila, rula, depana sau testa.

**Instrumente > Încredere în spațiul de lucru** arată folderele în care aveți încredere și vă permite să acordați încredere folderului deschis sau să o retrageți.

O soluție pe care o creați în OpenDevelop este de încredere: am creat un proiect de consolă și l-am compilat imediat.

## Adăugați elemente la soluție {#add-to-the-solution}

- Un fișier sau un folder nou: faceți clic dreapta pe proiect în panoul **Proiecte** și folosiți meniul lui **Adaugă**.
- Alt proiect: faceți clic dreapta pe soluție și alegeți **Adaugă**.
- Un pachet NuGet: alegeți **Proiect > Gestionează pachetele**.

Dacă soluția are mai multe proiecte care pot rula, selectați-l în panoul **Proiecte** pe cel care trebuie să pornească și alegeți **Proiect > Setează ca proiect de pornire**.
