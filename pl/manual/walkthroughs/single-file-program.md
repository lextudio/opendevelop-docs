<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# C# w jednym pliku

Napisz, uruchom i debuguj program bez projektu.

To jest przewodnik **C# w jednym pliku** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz plik {#create}

Wybierz „C# File-Based App” i zapisz plik jako hello.cs w pustym folderze.

Przycisk w środowisku IDE: **Nowy plik**

## 2. Napisz program {#write}

Zastąp tekst pliku tymi wierszami i zapisz go:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Uruchom go {#run}

Kliknij prawym przyciskiem myszy w edytorze i wybierz „Uruchom aplikację opartą na pliku” albo użyj tego przycisku. Wynik pojawi się w panelu „Terminal”.

Przycisk w środowisku IDE: **Uruchom aplikację opartą na pliku**

## 4. Zatrzymaj się na punkcie przerwania {#breakpoint}

Kliknij margines po lewej stronie wiersza z Console.WriteLine, aby ustawić punkt przerwania, a potem uruchom debuger tym przyciskiem. Gdy program się zatrzyma, spójrz na i oraz name w panelu „Zmienne lokalne” (Widok > Debugowanie > Zmienne lokalne). F10 przechodzi do następnego wiersza, F5 kontynuuje.

Przycisk w środowisku IDE: **Debuguj aplikację opartą na pliku**

## 5. Przekaż mu argument {#arguments}

Wybierz Debugowanie > Ustawienia uruchamiania aplikacji opartej na pliku. W pliku, który się otworzy, ustaw argumenty, zapisz go i ponownie uruchom program:

```json
"commandLineArgs": "Ada"
```

## 6. Użyj pakietu NuGet {#package}

Umieść te dwa wiersze na początku hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Dodaj ten wiersz na końcu i ponownie uruchom program:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Zamień go w projekt {#convert}

Gdy program przestanie mieścić się w jednym pliku, ten przycisk zapisze projekt w folderze obok. Twój plik pozostanie bez zmian.

Przycisk w środowisku IDE: **Konwertuj aplikację opartą na pliku na projekt**

## Więcej informacji {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projekty i rozwiązania](../projects.md#file-based-apps)
