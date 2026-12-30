<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Twój pierwszy program Windows Forms

Zaprojektuj okno, spraw, by przycisk coś robił, i zdebuguj program.

To jest przewodnik **Twój pierwszy program Windows Forms** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Utwórz projekt Windows Forms {#create}

Wybierz aplikację Windows Forms, podaj nazwę i utwórz rozwiązanie. „OpenAvalon Windows Forms App” działa w systemach Windows, macOS i Linux.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Zaprojektuj okno {#design}

Otwórz Form1.cs. Przeciągnij Button z panelu „Przybornik” na formularz i zmień jego Text w panelu „Właściwości”.

## 3. Spraw, by przycisk coś robił {#code}

Kliknij dwukrotnie przycisk w projektancie. Edytor otworzy jego procedurę obsługi Click. Wpisz do niej ten wiersz:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

Naciśnij F5 i kliknij swój przycisk w oknie, które się otworzy.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 4. Zatrzymaj się na punkcie przerwania {#breakpoint}

Kliknij margines po lewej stronie wiersza z MessageBox.Show, aby ustawić punkt przerwania. Naciśnij F5 i ponownie kliknij przycisk: program zatrzyma się w tym wierszu. F5 kontynuuje, F10 przechodzi do następnego wiersza.

## Więcej informacji {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
