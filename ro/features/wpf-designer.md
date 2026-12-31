---
title: 'Designer WPF pentru Windows, macOS și Linux'
description: Un designer vizual WPF gratuit și open source, care rulează și pe macOS și Linux. Trageți controale, setați proprietăți și evenimente și păstrați un XAML curat.
---

# Designer WPF pentru Windows, macOS și Linux

OpenDevelop are un designer vizual pentru ferestre WPF. Imaginea și XAML-ul sunt alături, iar o modificare în designer este o modificare în fișierul XAML.

![O fereastră WPF în designer, cu panoul Casetă de instrumente alături](../../manual/images/designer-tools.png)

## Ce puteți face {#what-you-can-do}

- Trageți controale din panoul **Casetă de instrumente** pe fereastră.
- Tastați XAML și vedeți cum designul [ține pasul în timp ce tastați](../manual/designers.md#live-design).
- Selectați un element în imagine sau în **Schiță** și modificați-l în panoul **Proprietăți**.
- Adăugați un handler de evenimente: designerul scrie atributul în XAML și metoda goală în cod. Funcționează în C#, Visual Basic și F#.
- Vedeți o modificare într-un program care rulează cu XAML Hot Reload.

[Designere vizuale](../manual/designers.md) din manual conține pașii.

## Ce proiecte funcționează și unde {#which-projects-work-where}

| Proiectul folosește | Windows | macOS și Linux |
|---|---|---|
| Microsoft WPF | Desenat de Microsoft WPF însuși | Nu este desenat: Microsoft WPF rulează numai pe Windows |
| [OpenAvalon](../ui-framework/README.md) | Da | Da |

OpenAvalon este un framework open source care rulează programe WPF pe toate cele trei sisteme. Pentru multe programe, modificarea este prima linie a fișierului de proiect, iar fișierele XAML și C# rămân aceleași. [Migrarea unui program WPF](../ui-framework/migrating.md) o arată cu un exemplu și listează ce necesită mai multă muncă.

![Aceeași fereastră în vizualizarea de design pe macOS după modificare](../../ui-framework/images/wpf-after.png)

## Întrebări {#questions}

### Este designerul gratuit? {#is-the-designer-free}

Da. OpenDevelop are licența MIT, și pentru activități comerciale.

### Pot proiecta o fereastră WPF pe un Mac? {#can-i-design-a-wpf-window-on-a-mac}

Da, dacă proiectul folosește OpenAvalon. [Primul dumneavoastră program OpenAvalon](../ui-framework/first-program.md) pornește de la zero.

În continuare: [instalați OpenDevelop](../manual/installation.md).
