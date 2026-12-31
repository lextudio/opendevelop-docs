---
title: 'Decompilator și depanator .NET gratuit pentru Windows, macOS și Linux'
description: Deschideți un DLL sau un pachet NuGet ca proiect C# doar în citire, orientați-vă printre tipurile lui și depanați codul decompilat cu puncte de întrerupere. Gratuit și open source.
---

# Decompilați și depanați o bibliotecă .NET

Deschideți o bibliotecă compilată în OpenDevelop și devine un proiect C# doar în citire, alături de ale dumneavoastră. O citiți cu același editor, căutați în ea cu aceleași comenzi și vă opriți în ea cu același depanator. Decompilatorul este motorul [ILSpy](https://github.com/icsharpcode/ILSpy).

![Programul este oprit la un punct de întrerupere în codul decompilat al Newtonsoft.Json, cu tipurile în stânga și variabilele dedesubt](../../features/images/decompiled-debugging.jpg)

Această pagină se referă la 6.0.0 și versiunile ulterioare.

## Deschideți un DLL ca proiect {#open}

Alegeți **Fișier > Deschide > Ansamblu** și selectați un `.dll`, un `.exe` sau un pachet NuGet. Nu aveți nevoie de soluție și nu trebuie să exportați sau să configurați nimic. Ansamblul apare în panoul **Proiecte**.

Acolo vedeți spațiile de nume, tipurile și membrii lui, cu tipurile de bază și tipurile derivate ale fiecărui tip. Faceți dublu clic pe unul pentru a-i deschide codul.

[Citirea unui ansamblu fără codul sursă](../manual/assemblies.md) conține pașii.

## Depanați cod pentru care nu aveți sursa {#debug}

Când programul se oprește, deschideți un cadru al unei biblioteci în fereastra **Stivă de apeluri**. OpenDevelop decompilează biblioteca și arată instrucțiunea care rulează. De acolo, funcționează ca în propriul cod:

- Puneți puncte de întrerupere în fișierul decompilat. Vor fi atinse din nou data viitoare când porniți programul.
- Rulați instrucțiunile pas cu pas.
- Examinați variabilele locale.

Dacă depanatorul găsește simbolurile și sursele originale ale bibliotecii, le arată pe acelea. [Depanați cod care nu are sursă](../manual/debugging.md#decompiled-code) spune cum și ce faceți când nu se deschide niciun cod.

## Folosiți restul IDE-ului {#in-the-ide}

- **Mergi la definiție** pe un tip dintr-o bibliotecă îi deschide codul.
- **Găsește referințele** trece din codul dumneavoastră într-un ansamblu deschis și înapoi.
- **Analizează** arată unde este folosit un tip sau un membru.
- **Afișează IL** deschide IL-ul, și cu instrucțiunile C# între instrucțiunile IL.
- **Salvează ca proiect C#** scrie codul într-un folder.

Căutarea, tabelele de metadate, resursele și compararea a două ansambluri din decompilator sunt și ele acolo. Dacă cunoașteți ILSpy, consultați [OpenDevelop ca înlocuitor pentru ILSpy](../manual/ilspy.md).

## Bine de știut {#good-to-know}

- Codul este obținut din fișierul compilat. Poate arăta diferit de sursa originală, iar un proiect salvat poate să nu se compileze fără modificări.
- O bibliotecă mare durează când o depanați prima dată. Biblioteca de bază a .NET a durat 20 până la 25 de secunde pe calculatorul meu.
- Programele pentru .NET Framework pot fi citite, dar nu depanate.

Am încercat acest lucru pe macOS și Linux, în mare parte prin automatizarea IDE-ului, iar dezvoltatorii au încercat depanarea pe Windows. Paginile din manual spun ce nu a fost încercat.

În continuare: [instalați OpenDevelop](../manual/installation.md).
