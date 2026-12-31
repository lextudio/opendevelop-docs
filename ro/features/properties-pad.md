---
title: 'Editoare de proprietăți pentru WPF și Windows Forms pe Windows, macOS și Linux'
description: Setați fonturi, culori, gradiente, dimensiuni și margini în IDE-ul gratuit OpenDevelop fără a tasta valorile manual, pentru ferestre WPF și formulare Windows Forms.
---

# Editoare de proprietăți pentru WPF și Windows Forms

Panoul **Proprietăți** din OpenDevelop arată ce puteți modifica la elementul selectat într-un design. Începând cu 6.0.0, fonturile, culorile și amplasarea au acolo editoare proprii. Arată la fel pentru o fereastră WPF și pentru un formular Windows Forms.

## Ce puteți face {#what-you-can-do}

- **Font:** alegeți familia, dimensiunea și stilurile [într-un singur loc](../manual/designers.md#font-area).
- **Culoare:** alegeți o culoare sau introduceți numerele ei [sub proprietate](../manual/designers.md#brush-area). Designul o arată imediat.
- **Gradient:** dați unui element WPF o pensulă cu mai multe culori și mutați-le pe o bară.
- **Dimensiune și poziție:** introduceți ambele numere [într-o singură linie](../manual/designers.md#layout-area). WPF are butoane pentru aliniere în locul unei poziții.
- **Margine și spațiu interior:** folosiți câte o casetă pentru fiecare latură sau tastați `8,4` într-o casetă pentru a le seta pe toate patru.
- **Evenimente:** introduceți numele unui handler lângă un eveniment, iar designerul [scrie metoda](../manual/designers.md#event-names).

O singură comandă **Anulează** revine asupra unei modificări.

## Ce se întâmplă cu codul {#what-becomes-of-your-code}

Panoul nu are un format propriu. O modificare într-o fereastră WPF este un atribut sau un element din XAML. O modificare într-un formular este o linie în `InitializeComponent`, cum ar fi aceasta, pentru o culoare cu nume:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Bine de știut {#good-to-know}

- Windows Forms nu are gradiente sau imagini în acest editor, deoarece culorile sale sunt culori simple.
- Pentru WPF și Windows Forms de la Microsoft, vizualizarea de design funcționează numai pe Windows. Pe macOS și Linux, proiectul are nevoie de [OpenAvalon](../ui-framework/migrating.md).
- Am încercat aceste editoare pe macOS cu Apple silicon, cu o versiune de test 6.0.0. Manualul spune [ce s-a încercat și ce nu](../manual/designers.md#brush-area).

Vedeți și [designerul WPF](wpf-designer.md) și [designerul Windows Forms](windows-forms-designer.md). În continuare: [instalați OpenDevelop](../manual/installation.md).
