---
title: 'Designer Windows Forms pentru Windows, macOS și Linux'
description: Un designer vizual Windows Forms gratuit și open source, care rulează și pe macOS și Linux. Trageți controale pe un formular și păstrați codul în fișierul Designer.cs.
---

# Designer Windows Forms pentru Windows, macOS și Linux

OpenDevelop are un designer vizual pentru Windows Forms. Citește și scrie fișierul `.Designer.cs` al formularului, deci nu există un format propriu.

![Un formular în designer, cu un buton nou selectat și proprietățile lui](../../manual/images/designer-properties.png)

## Ce puteți face {#what-you-can-do}

- Trageți controale din panoul **Casetă de instrumente** pe un formular.
- Modificați-le în panoul **Proprietăți**; fiecare modificare devine o linie de cod în `InitializeComponent`.
- Adăugați handlere de evenimente din lista de evenimente.
- Setați fontul, dimensiunea și stilurile lui într-un singur loc.
- Alegeți o imagine din resursele proiectului. Formularul o arată fără compilare.
- Mutați și lipiți controale între containere și formulare.
- Setați textul pe care un `ToolTip` sau un `ErrorProvider` îl dă unui control.

[Designere vizuale](../manual/designers.md#windows-forms) din manual conține pașii și spune ce s-a încercat pe fiecare sistem.

## Pe macOS și Linux {#on-macos-and-linux}

Windows Forms de la Microsoft rulează numai pe Windows. Pe macOS și Linux, designerul are nevoie de un proiect care folosește OpenAvalon, un framework open source care rulează Windows Forms acolo. Pentru multe programe, aceasta înseamnă o singură linie în fișierul de proiect. Consultați [Migrarea unui program Windows Forms](../ui-framework/migrating.md#windows-forms), care listează și ce necesită mai multă muncă.

![Formularul programului exemplu în vizualizarea de design pe macOS](../../ui-framework/images/winforms-after.png)

## Bine de știut {#good-to-know}

O modificare atinge numai propriile instrucțiuni, în ordinea în care le scrie Visual Studio. Faceți commit la lucrul dumneavoastră înainte de a-l încerca pe un formular existent.

În continuare: [instalați OpenDevelop](../manual/installation.md).
