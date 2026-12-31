---
title: 'Eigenschaften-Editoren für WPF und Windows Forms unter Windows, macOS und Linux'
description: Legen Sie in der kostenlosen IDE OpenDevelop Schriftarten, Farben, Farbverläufe, Größen und Ränder fest, ohne Werte von Hand einzutippen, für WPF-Fenster und Windows Forms-Formulare.
---

# Eigenschaften-Editoren für WPF und Windows Forms

Der Bereich **Eigenschaften** von OpenDevelop zeigt, was Sie an dem Element ändern können, das Sie in einem Entwurf ausgewählt haben. Ab 6.0.0 haben Schriftarten, Farben und Layout dort eigene Editoren. Sie sehen für ein WPF-Fenster und für ein Windows Forms-Formular gleich aus.

## Was Sie tun können {#what-you-can-do}

- **Schriftart:** Wählen Sie Familie, Größe und Schriftschnitte [an einer Stelle](../manual/designers.md#font-area).
- **Farbe:** Wählen Sie eine Farbe oder geben Sie ihre Zahlen [unterhalb der Eigenschaft](../manual/designers.md#brush-area) ein. Der Entwurf zeigt sie sofort.
- **Farbverlauf:** Geben Sie einem WPF-Element einen Pinsel mit mehreren Farben und verschieben Sie diese in einer Leiste.
- **Größe und Position:** Geben Sie beide Zahlen [in einer Zeile](../manual/designers.md#layout-area) ein. WPF hat anstelle einer Position Schaltflächen für die Ausrichtung.
- **Rand und Innenabstand:** Verwenden Sie ein Feld je Seite, oder geben Sie `8,4` in ein Feld ein, um alle vier zu setzen.
- **Ereignisse:** Geben Sie neben einem Ereignis den Namen eines Handlers ein, und der Designer [schreibt die Methode](../manual/designers.md#event-names).

Ein **Rückgängig** nimmt eine Änderung zurück.

## Was aus Ihrem Code wird {#what-becomes-of-your-code}

Der Bereich hat kein eigenes Format. Eine Änderung in einem WPF-Fenster ist ein Attribut oder ein Element im XAML. Eine Änderung in einem Formular ist eine Zeile in `InitializeComponent`, wie diese für eine Farbe mit einem Namen:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Gut zu wissen {#good-to-know}

- Windows Forms hat in diesem Editor weder Farbverläufe noch Bilder, weil seine Farben einfache Farben sind.
- Bei Microsofts WPF und Windows Forms funktioniert die Entwurfsansicht nur unter Windows. Unter macOS und Linux braucht das Projekt [OpenAvalon](../ui-framework/migrating.md).
- Ich habe diese Editoren unter macOS mit Apple Silicon mit einer Testversion von 6.0.0 ausprobiert. Das Handbuch sagt, [was ausprobiert wurde und was nicht](../manual/designers.md#brush-area).

Siehe auch den [WPF-Designer](wpf-designer.md) und den [Windows Forms-Designer](windows-forms-designer.md). Weiter: [OpenDevelop installieren](../manual/installation.md).
