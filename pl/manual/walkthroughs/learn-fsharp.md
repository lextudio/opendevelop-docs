<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Naucz się F#

Wypróbuj od razu jeden wiersz, a potem napisz mały program z unią, dwoma plikami i punktem przerwania.

To jest przewodnik **Naucz się F#** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Otwórz F# Interactive {#interactive}

F# Interactive wykonuje kod zaraz po wpisaniu, bez projektu. Otwiera się w panelu „Terminal”.

Przycisk w środowisku IDE: **F# Interactive**

## 2. Wypróbuj kilka wierszy {#try}

Wpisz te wiersze w F# Interactive i po każdym naciśnij Enter:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Odpowiedzi to 3 i 55. Dwa średniki kończą wpis, a \|> przekazuje wartość do następnej funkcji. Następnie oznacz ten krok jako wykonany.

## 3. Utwórz program F# {#create}

Wybierz Plik > Nowy > Rozwiązanie. W oknie wybierz „Aplikacja konsoli” (Console App), ustaw język F#, podaj nazwę i utwórz rozwiązanie.

## 4. Napisz program {#write}

Otwórz Program.fs z panelu „Projekty” i zastąp jego tekst tymi wierszami:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape to unia: jej wartością jest albo koło, albo prostokąt. match ma wiersz dla każdego przypadku.

## 5. Uruchom program {#run}

Naciśnij F5. Panel „Terminal” pokazuje dwie figury i ich pola, 3.1 i 6.0.

## 6. Pozwól kompilatorowi znaleźć, czego brakuje {#case}

Dodaj ten wiersz pod wierszem z Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop ostrzega teraz przy match: brakuje przypadku Square. Dodaj ten wiersz pod wierszem z \| Circle radius, a ostrzeżenie zniknie:

```fsharp
    | Square side -> side * side
```

Następnie oznacz ten krok jako wykonany.

## 7. Użyj dwóch plików {#files}

Kliknij projekt prawym przyciskiem myszy, wybierz Dodaj > Nowy element i utwórz pusty plik o nazwie Shapes.fs. Przenieś do niego wszystko, co jest nad wierszem z for, a na jego początku wpisz:

```fsharp
module Shapes
```

Pierwszy wiersz pliku Program.fs będzie teraz taki:

```fsharp
open Shapes
```

F# kompiluje pliki w kolejności z panelu „Projekty”, więc Shapes.fs musi być nad Program.fs. „Przenieś w górę” i „Przenieś w dół” w menu kontekstowym pliku zmieniają kolejność. Następnie oznacz ten krok jako wykonany.

## 8. Zatrzymaj się na punkcie przerwania {#breakpoint}

Kliknij margines po lewej stronie wiersza z \| Circle radius, aby ustawić punkt przerwania, i naciśnij F5. Gdy program się zatrzyma, wskaż radius albo spójrz na panel „Zmienne lokalne” (Widok > Debugowanie > Zmienne lokalne). F10 przechodzi do następnego wiersza, F5 kontynuuje.

## 9. Ucz się dalej {#more}

Podręcznik mówi, co działa w projektach F# oraz jak testować i formatować kod.

[Otwórz podręcznik](../../../manual/fsharp.md)

## Więcej informacji {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
