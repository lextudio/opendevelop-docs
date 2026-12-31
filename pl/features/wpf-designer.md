---
title: 'Projektant WPF dla Windows, macOS i Linux'
description: Bezpłatny wizualny projektant WPF z otwartym kodem źródłowym, który działa także w systemach macOS i Linux. Przeciągaj kontrolki, ustawiaj właściwości i zdarzenia i zachowaj czysty XAML.
---

# Projektant WPF dla Windows, macOS i Linux

OpenDevelop ma wizualnego projektanta okien WPF. Obraz i XAML są obok siebie, a zmiana w projektancie jest zmianą w pliku XAML.

![Okno WPF w projektancie z panelem Przybornik obok](../../manual/images/designer-tools.png)

## Co możesz zrobić {#what-you-can-do}

- Przeciągać kontrolki z panelu **Przybornik** do okna.
- Pisać XAML i widzieć, jak projekt wizualny [nadąża za pisaniem](../manual/designers.md#live-design).
- Zaznaczać element na obrazie lub w **Konspekcie** i zmieniać go w panelu **Właściwości**.
- Dodawać procedurę obsługi zdarzenia: projektant zapisuje atrybut w XAML i pustą metodę w kodzie. Działa to w C#, Visual Basic i F#.
- Widzieć zmianę w działającym programie dzięki XAML Hot Reload.

Kroki zawiera sekcja [Projektanci wizualni](../manual/designers.md) w podręczniku.

## Które projekty działają gdzie {#which-projects-work-where}

| Twój projekt używa | Windows | macOS i Linux |
|---|---|---|
| Microsoft WPF | Rysowane przez sam Microsoft WPF | Nie jest rysowane: Microsoft WPF działa tylko w Windows |
| [OpenAvalon](../ui-framework/README.md) | Tak | Tak |

OpenAvalon to platforma z otwartym kodem źródłowym, która uruchamia programy WPF we wszystkich trzech systemach. Dla wielu programów zmianą jest pierwszy wiersz pliku projektu, a pliki XAML i C# pozostają takie same. Strona [Migracja programu WPF](../ui-framework/migrating.md) pokazuje to na przykładzie i wymienia, co wymaga więcej pracy.

![To samo okno w widoku projektu w systemie macOS po zmianie](../../ui-framework/images/wpf-after.png)

## Pytania {#questions}

### Czy projektant jest bezpłatny? {#is-the-designer-free}

Tak. OpenDevelop ma licencję MIT, także do prac komercyjnych.

### Czy mogę zaprojektować okno WPF na komputerze Mac? {#can-i-design-a-wpf-window-on-a-mac}

Tak, jeśli projekt używa OpenAvalon. Strona [Twój pierwszy program OpenAvalon](../ui-framework/first-program.md) zaczyna od zera.

Dalej: [zainstaluj OpenDevelop](../manual/installation.md).
