---
title: 'Projektant Windows Forms dla Windows, macOS i Linux'
description: Bezpłatny wizualny projektant Windows Forms z otwartym kodem źródłowym, który działa także w systemach macOS i Linux. Przeciągaj kontrolki na formularz i zachowuj kod w pliku Designer.cs.
---

# Projektant Windows Forms dla Windows, macOS i Linux

OpenDevelop ma wizualnego projektanta dla Windows Forms. Odczytuje i zapisuje plik `.Designer.cs` formularza, więc nie ma własnego formatu.

![Formularz w projektancie z zaznaczonym nowym przyciskiem i jego właściwościami](../../manual/images/designer-properties.png)

## Co możesz zrobić {#what-you-can-do}

- Przeciągać kontrolki z panelu **Przybornik** na formularz.
- Zmieniać je w panelu **Właściwości**; każda zmiana staje się wierszem kodu w `InitializeComponent`.
- Dodawać procedury obsługi zdarzeń z listy zdarzeń.
- Ustawiać czcionkę, jej rozmiar i style w jednym miejscu.
- Wybierać obraz z zasobów projektu. Formularz pokazuje go bez budowania.
- Przenosić i wklejać kontrolki między kontenerami i formularzami.
- Ustawiać tekst, który `ToolTip` lub `ErrorProvider` przekazuje kontrolce.

Kroki oraz informacje o tym, co i w którym systemie wypróbowano, zawiera sekcja [Projektanci wizualni](../manual/designers.md#windows-forms) w podręczniku.

## W systemach macOS i Linux {#on-macos-and-linux}

Windows Forms firmy Microsoft działa tylko w Windows. W systemach macOS i Linux projektant potrzebuje projektu, który używa OpenAvalon, platformy z otwartym kodem źródłowym, która uruchamia tam Windows Forms. Dla wielu programów to jeden wiersz w pliku projektu. Zobacz [Migracja programu Windows Forms](../ui-framework/migrating.md#windows-forms), gdzie wymieniono także to, co wymaga więcej pracy.

![Formularz przykładowego programu w widoku projektu w systemie macOS](../../ui-framework/images/winforms-after.png)

## Warto wiedzieć {#good-to-know}

Zmiana dotyka tylko własnych instrukcji, w kolejności, w jakiej zapisuje je Visual Studio. Zanim wypróbujesz to na istniejącym formularzu, zatwierdź swoją pracę commitem.

Dalej: [zainstaluj OpenDevelop](../manual/installation.md).
