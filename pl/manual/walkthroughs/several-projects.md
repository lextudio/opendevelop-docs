<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Pracuj z kilkoma projektami

Umieść kod w osobnej bibliotece i użyj go w swoim programie.

To jest przewodnik **Pracuj z kilkoma projektami** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz program {#create}

Wybierz „Aplikacja konsoli” (Console App), podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Dodaj bibliotekę klas {#library}

Kliknij rozwiązanie prawym przyciskiem myszy w panelu „Projekty” i wybierz Dodaj > Nowy projekt. Wybierz „Biblioteka klas” (Class Library) i nadaj nazwę Greetings. Jej wersja .NET nie może być nowsza niż wersja programu.

Następnie oznacz ten krok jako wykonany.

## 3. Napisz w niej klasę {#class}

Otwórz plik Class1.cs (Class1.vb) w Greetings i zastąp jego tekst tymi wierszami:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public sprawia, że kod jest widoczny dla innych projektów.

Następnie oznacz ten krok jako wykonany.

## 4. Dodaj odwołanie {#reference}

Kliknij projekt swojego programu prawym przyciskiem myszy i wybierz „Dodaj odwołanie”. Na karcie „Projekty” zaznacz pole wyboru Greetings i wybierz „Dodaj”.

Następnie oznacz ten krok jako wykonany.

## 5. Użyj biblioteki {#use}

Zastąp tekst pliku Program.cs (Program.vb) tymi wierszami:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Następnie oznacz ten krok jako wykonany.

## 6. Uruchom program {#run}

Naciśnij F5. OpenDevelop najpierw buduje Greetings, ponieważ program ma do niej odwołanie, a potem uruchamia program. Aby uruchamiać inny projekt, kliknij go prawym przyciskiem myszy i wybierz „Ustaw jako Początkowy Projekt”.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## Więcej informacji {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projekty i rozwiązania](../projects.md)
