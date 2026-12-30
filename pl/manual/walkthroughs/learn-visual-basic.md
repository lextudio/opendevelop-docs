<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Naucz się Visual Basic

Napisz mały program, obserwuj jego pracę, a następnemu daj okno.

To jest przewodnik **Naucz się Visual Basic** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Utwórz program konsolowy {#create}

Wybierz „Aplikacja konsoli” (Console App), ustaw język VB, podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Napisz pierwsze wiersze {#write}

Otwórz Program.vb z panelu „Projekty” i zastąp jego tekst tymi wierszami:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Uruchom program {#run}

Naciśnij F5. Program zapyta o imię w panelu „Terminal”. Kliknij tam, wpisz imię i naciśnij Enter.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 4. Powtórz coś {#loop}

Dodaj pętlę nad End Sub i ponownie naciśnij F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Zmień 3 na inną liczbę i zobacz, co się stanie. Następnie oznacz ten krok jako wykonany.

## 5. Obserwuj pracę programu {#breakpoint}

Kliknij margines po lewej stronie wiersza w pętli, aby ustawić punkt przerwania, i naciśnij F5. Program zatrzyma się w tym miejscu. Wskaż i lub name, aby zobaczyć wartość, i naciśnij F5, aby kontynuować.

## 6. Utwórz program z oknem {#window}

Zatrzymaj program klawiszami Shift+F5. Potem utwórz kolejne rozwiązanie: wybierz „OpenAvalon Windows Forms App” i język VB. Program działa w systemach Windows, macOS i Linux.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 7. Spraw, by przycisk coś robił {#button}

Otwórz Form1.vb i przeciągnij Button z panelu „Przybornik” na formularz. Kliknij go dwukrotnie: edytor otworzy metodę obsługującą kliknięcie. Wpisz ten wiersz nad End Sub, naciśnij F5 i kliknij swój przycisk:

```vb
        MessageBox.Show("Hello!")
```

## 8. Ucz się dalej {#more}

Podręcznik mówi więcej o Visual Basic z WPF i Windows Forms.

[Otwórz podręcznik](../../../manual/vb-fsharp-desktop.md)

## Więcej informacji {#read-more}

- [Twój pierwszy projekt](../first-project.md)
