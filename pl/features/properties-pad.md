---
title: 'Edytory właściwości dla WPF i Windows Forms w systemach Windows, macOS i Linux'
description: Ustawiaj czcionki, kolory, gradienty, rozmiary i marginesy w bezpłatnym środowisku IDE OpenDevelop bez ręcznego wpisywania wartości, dla okien WPF i formularzy Windows Forms.
---

# Edytory właściwości dla WPF i Windows Forms

Panel **Właściwości** w OpenDevelop pokazuje, co możesz zmienić w elemencie zaznaczonym w projekcie wizualnym. Od wersji 6.0.0 czcionki, kolory i układ mają tam własne edytory. Wyglądają tak samo dla okna WPF i dla formularza Windows Forms.

## Co możesz zrobić {#what-you-can-do}

- **Czcionka:** wybierz rodzinę, rozmiar i style [w jednym miejscu](../manual/designers.md#font-area).
- **Kolor:** wybierz kolor lub wpisz jego liczby [pod właściwością](../manual/designers.md#brush-area). Projekt od razu to pokazuje.
- **Gradient:** nadaj elementowi WPF pędzel z kilkoma kolorami i przesuwaj je na pasku.
- **Rozmiar i położenie:** wpisz obie liczby [w jednym wierszu](../manual/designers.md#layout-area). W WPF zamiast położenia są przyciski wyrównania.
- **Margines i dopełnienie:** użyj osobnego pola dla każdej strony albo wpisz `8,4` w jednym polu, aby ustawić wszystkie cztery.
- **Zdarzenia:** wpisz nazwę procedury obsługi obok zdarzenia, a projektant [napisze metodę](../manual/designers.md#event-names).

Jedno **Cofnij** cofa jedną zmianę.

## Co dzieje się z Twoim kodem {#what-becomes-of-your-code}

Panel nie ma własnego formatu. Zmiana w oknie WPF to atrybut lub element w XAML. Zmiana w formularzu to wiersz w `InitializeComponent`, na przykład taki dla koloru z nazwą:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Warto wiedzieć {#good-to-know}

- Windows Forms nie ma w tym edytorze gradientów ani obrazów, ponieważ jego kolory są zwykłymi kolorami.
- W przypadku WPF i Windows Forms firmy Microsoft widok projektu działa tylko w Windows. W systemach macOS i Linux projekt wymaga [OpenAvalon](../ui-framework/migrating.md).
- Wypróbowałem te edytory w systemie macOS z procesorem Apple silicon z testową wersją 6.0.0. Podręcznik mówi, [co wypróbowano, a czego nie](../manual/designers.md#brush-area).

Zobacz też [projektanta WPF](wpf-designer.md) i [projektanta Windows Forms](windows-forms-designer.md). Dalej: [zainstaluj OpenDevelop](../manual/installation.md).
